"""保存形式を含めた上限と、拒否・再編集・保存後の再読込を実ブラウザーで照合。"""
import os
from pathlib import Path
from tempfile import TemporaryDirectory
from playwright.sync_api import sync_playwright, expect

ROOT = Path(__file__).resolve().parents[1]
MAX = 1_048_576
BOM = b"\xef\xbb\xbf"

def fixture(size, bom, eol, mixed=False):
    # 巨大な可視本文のレイアウトではなく、実ファイルのUTF-8バイト数を変える。
    pre = (BOM if bom else b"") + b'<section data-slide-id="a">' + eol
    pre += b'<h1 data-edit-id="x">Z</h1>' + (b"\n" if mixed else eol) + b"</section>" + eol + b"<!--"
    tail = b"-->"
    n = size - len(pre) - len(tail)
    unit = b"x" * 2000 + eol
    return pre + unit * (n // len(unit)) + b"x" * (n % len(unit)) + tail

def check(title, condition):
    assert condition, title
    passed.append(title)
    print("OK", title, flush=True)

passed = []
with TemporaryDirectory() as tmp, sync_playwright() as pw:
    opt = {"executable_path":os.environ["CHROMIUM_BIN"]} if os.getenv("CHROMIUM_BIN") else {}
    b = pw.chromium.launch(**opt)
    p = b.new_page(accept_downloads=True)
    p.on("dialog", lambda d:d.accept())
    p.goto((ROOT/"editor.html").as_uri())
    def elem(i): return p.locator("#"+i)
    serial = 0
    def load(raw):
        global serial
        serial += 1
        name = f"fixture-{serial}"
        elem("open").set_input_files({"name":name+".html","mimeType":"text/html","buffer":raw})
        expect(elem("name")).to_have_value(name+"-edited.html")
        expect(elem("status")).to_contain_text("HTMLを開きました")
        expect(field).to_have_attribute("contenteditable","plaintext-only")
    def get_saved():
        with p.expect_download() as item: elem("save").click()
        item.value.save_as(Path(tmp)/"out.html")
        return (Path(tmp)/"out.html").read_bytes()
    def set_src(s):
        elem("source").evaluate("(el,s)=>{el.value=s;el.dispatchEvent(new Event('input',{bubbles:true}));}",s)
    field = p.frame_locator("#canvas").locator('[data-edit-id="x"]')
    for bom, sep in ((False,b"\n"),(True,b"\n"),(False,b"\r\n"),(True,b"\r\n")):
        tag = f"BOM={bom}, "+("CRLF" if sep==b"\r\n" else "LF")
        raw = fixture(MAX-1,bom,sep)
        load(raw)
        check(tag+" -1: 無編集の別名保存が原本と一致", get_saved()==raw)
        field.fill("ZA")
        exact = raw.replace(b">Z<",b">ZA<")
        check(tag+" 上限ちょうど: 見たまま編集と保存実体が一致",get_saved()==exact and len(exact)==MAX)
        field.fill("ZAB")
        expect(elem("status")).to_contain_text("反映していません")
        check(tag+" 上限+1: 画面と原稿を直前の成功状態に保つ",
              field.inner_text()=="ZA" and ">ZA<" in elem("source").input_value() and get_saved()==exact)
        base = elem("source").input_value()
        set_src(base.replace(">ZA<",">ZAB<"))
        check(tag+" ソース直編集は超過原稿を残し、保存不可を表示",
              elem("save").is_disabled() and elem("size-error").is_visible()
              and elem("source").get_attribute("aria-invalid")=="true" and ">ZAB<" in elem("source").input_value())
        elem("preview").click()
        check(tag+" 超過時は新しい画面として表示しない","1 MiB" in elem("status").inner_text() and field.inner_text()=="ZA")
        elem("compare").click()
        check(tag+" 超過時は比較できないと表示", "比較できません" in elem("diff-status").inner_text())
        set_src(base)
        elem("preview").click()
        elem("compare").click()
        p.get_by_role("button",name="a：このページを表示").click()
        check(tag+" 上限へ戻すと保存・比較が回復",
              elem("save").is_enabled() and elem("size-error").is_hidden() and get_saved()==exact)
        load(exact)
        check(tag+" 出力の再読込: 同じ表示、原本は変えない",field.inner_text()=="ZA" and raw==fixture(MAX-1,bom,sep))
        elem("open").set_input_files({"name":"one-over.html","mimeType":"text/html","buffer":exact+b"A"})
        expect(elem("status")).to_contain_text("開けませんでした")
        check(tag+" 1バイト過大な入力は現原稿を置換しない",field.inner_text()=="ZA" and get_saved()==exact)
    # 混在改行は未編集なら全バイトそのまま。実際の改訂時だけ従来どおりLFにそろえる。
    raw = fixture(MAX,True,b"\r\n",True)
    load(raw)
    check("混在改行: 無編集は変換しない",get_saved()==raw)
    field.fill("日")
    check("混在改行: 変更後の日本語1文字は3バイトで保存",
          get_saved()==raw.replace(b"\r\n",b"\n").replace(b">Z<",">日<".encode()))
    raw = fixture(MAX-1,True,b"\r\n")
    load(raw)
    field.fill("日")
    check("全角1文字への変更(+2バイト)を拒否: ソースも表示もZ",
          field.inner_text()=="Z" and get_saved()==raw)
    field.evaluate("""e=>{e.dispatchEvent(new CompositionEvent('compositionstart',{bubbles:true}));e.textContent='日本';
                  e.dispatchEvent(new InputEvent('input',{bubbles:true,isComposing:true}));}""")
    check("IME相当イベント: 変換中はソースへ反映せず、編集中の表示を戻さない",
          field.inner_text()=="日本" and ">Z<" in elem("source").input_value())
    field.evaluate("""e=>{e.dispatchEvent(new CompositionEvent('compositionend',{data:'日本',bubbles:true}));
                  e.dispatchEvent(new InputEvent('input',{bubbles:true}));}""")
    check("IME相当イベント: 確定で超過を拒否し、後続inputも成功と誤表示しない",
          field.inner_text()=="Z" and "反映していません" in elem("status").inner_text() and get_saved()==raw)
    field.click()
    elem("format").select_option("strong")
    elem("apply-format").click()
    check("書式タグを含む保存サイズが超過: 適用せず",field.inner_text()=="Z" and field.locator("strong").count()==0 and get_saved()==raw)
    # 埋め込みで増えるバイト数は表示文字から推測せず、実際の出力で測る。
    def insert_note():
        elem("source").evaluate("(e)=>{let i=e.value.indexOf('</section>');e.setSelectionRange(i,i)}")
        elem("embed").click()
    short = fixture(600,True,b"\r\n")
    load(short)
    p.locator("summary").click()
    elem("snippet").fill("<p>確認する条件</p>")
    insert_note()
    delta=len(get_saved())-len(short)
    for offset in (0,1):
        raw=fixture(MAX-delta+offset,True,b"\r\n")
        load(raw)
        before=elem("source").input_value()
        insert_note()
        if offset:
            check("埋め込み +1: タグとBOM・改行を含む容量で拒否し元原稿のまま",
                  "挿入しませんでした" in elem("status").inner_text() and elem("source").input_value()==before and get_saved()==raw)
        else:
            check("埋め込み 上限ちょうど: 静的な補足を保存して再読込できる",
                  "静的なHTML" in elem("status").inner_text() and len(get_saved())==MAX)
            exact=get_saved()
            load(exact)
            expect(p.frame_locator("#canvas").frame_locator("iframe").locator("p")).to_have_text("確認する条件")
    # 短いファイルで看板の文言だけでなく、基本見本を別名保存してもう一度読む。
    raw=(ROOT/"examples/starter.html").read_bytes()
    elem("open").set_input_files({"name":"starter.html","mimeType":"text/html","buffer":raw})
    x=p.frame_locator("#canvas").locator('[data-edit-id="opening-title"]')
    expect(x).to_have_attribute("contenteditable","plaintext-only")
    x.fill("集合は午後です")
    elem("compare").click()
    p.get_by_role("button",name="opening：このページを表示").click()
    saved=get_saved()
    elem("open").set_input_files({"name":"starter-edited.html","mimeType":"text/html","buffer":saved})
    expect(x).to_have_text("集合は午後です")
    check("見本の3経路: 編集・変更箇所確認・保存物で最終判断",
          saved==raw.replace("集合は午前です".encode(),"集合は午後です".encode()) and raw==(ROOT/"examples/starter.html").read_bytes())
    elem("slide").select_option("evidence")
    figure=p.frame_locator("#canvas").locator("figure")
    expect(figure.locator("svg text")).to_have_text(["元のファイル","午前","別名で保存したファイル","午後"])
    check("再読込した静的編集室: 元・別名の図の文字とファイル形状、図注の条件を保持",
          figure.locator("svg path").count()==3 and "別名保存した方" in figure.locator("figcaption").inner_text())
    b.close()
print(f"{len(passed)}項目合格")

