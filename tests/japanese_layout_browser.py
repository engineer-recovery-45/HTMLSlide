"""実描画の日本語折り返しとキーワード紙面の検査。

これは対象語句の行分割、組版設定、表示・編集の退行試験。自動で文節を判定したり
日本語の自然さ・読者の理解度を点数化したりしない。
CHROMIUM_BIN、VERIFY_CAPTURE_DIR、VERIFY_OLD_BOOK は任意。
"""
from io import BytesIO
import json
import os
from pathlib import Path
import re
from tempfile import TemporaryDirectory
import unicodedata

from PIL import Image, ImageOps
from playwright.sync_api import sync_playwright, expect
from pypdf import PdfReader

ROOT = Path(__file__).resolve().parents[1]
BOOK = ROOT / "examples/book-starter.html"
KEY = ROOT / "examples/keyword-starter.html"
OLD = os.getenv("VERIFY_OLD_BOOK")
CAP = Path(os.getenv("VERIFY_CAPTURE_DIR", "")) if os.getenv("VERIFY_CAPTURE_DIR") else None
count = 0

# 編集可能欄は単一のテキスト行。文字のDOM座標から実際の行を復元する。
# コードポイントの書記素分割を一般化するものではない（見本の通常の日本語・数字用）。
LINES = """(e)=> {
 const n=e.firstChild, range=document.createRange(), rows=[];
 if(!n||n.nodeType!==Node.TEXT_NODE||e.childNodes.length!==1)return [];
 for(let i=0;i<n.length;i++){
   range.setStart(n,i);range.setEnd(n,i+1);
   const r=range.getBoundingClientRect();
   if(!rows.length||Math.abs(r.top-rows.at(-1).y)>2)rows.push({y:r.top,text:""});
   rows.at(-1).text+=n.textContent[i];
 }
 return rows.map(r=>r.text);
}"""
START_BAD = set("、。！？!?」』）】〉》〕］｝")
END_BAD = set("「『（【〈《〔［｛")

BOOK_TERMS = {
    "cover-title": ["緊急地震速報"],
    "map-title": ["発表", "受信"],
    "threshold-title": ["発表基準", "通知先"],
    "record-lead": ["10.0秒", "16.0秒", "6.0秒"],
    "california-title": ["0.7秒"],
    "california-lead": ["15.1秒", "15.8秒", "0.7秒"],
    "transfer-title": ["米国", "15.8秒"],
    "transfer-lead": ["6.0秒", "15.8秒"],
}
KEY_TERMS = {
    "key-title": ["緊急地震速報"],
    "key-bad2": ["6.0秒"],
    "key-good2": ["6.0秒"],
}
KNOWN_OLD_WRAP = {
    "cover-title": ["どうして"], "map-title": ["家庭"],
    "threshold-title": ["知らせる"], "record-lead": ["10.0秒"],
    "transfer-title": ["米国", "15.8秒"],
}


def check(name, ok):
    global count
    assert ok, name
    count += 1
    print("OK", name, flush=True)


def field(page, edit):
    return page.locator(f'[data-edit-id="{edit}"]')


def split_terms(page, pairs):
    """指定した語が存在し、どの出現も一行で読めるか。"""
    bad = []
    for key, terms in pairs.items():
        rows = field(page, key).evaluate(LINES)
        positions = {i: row for row, line in enumerate(rows)
                     for i in range(sum(len(x) for x in rows[:row]),
                                    sum(len(x) for x in rows[:row+1]))}
        joined = "".join(rows)
        for term in terms:
            offsets = list(re.finditer(re.escape(term), joined))
            if not offsets or any(positions.get(x.start()) != positions.get(x.end()-1) for x in offsets):
                bad.append((key, term, rows))
    return bad


def policy_errors(page):
    # 各欄の設定と描画行を1回で読む。禁則判定は指定した代表的な約物に限る。
    candidates = page.locator("main [data-edit-id]").evaluate_all(
        "(xs)=>{const lines=" + LINES + ";return xs.map(e=>{const s=getComputedStyle(e);"
        "return {key:e.dataset.editId,children:e.children.length,word:s.wordBreak,"
        "line:s.lineBreak,white:s.whiteSpace,rows:lines(e)};})}"
    )
    found = []
    for item in candidates:
        key = item["key"]
        if (item["children"] or item["word"] in ("break-all", "keep-all")
                or item["line"] == "anywhere" or item["white"] in ("nowrap","pre")):
            found.append((key, item))
        for row in item["rows"]:
            row = row.strip()
            if row and (row[0] in START_BAD or row[-1] in END_BAD):
                found.append((key, "句読点・括弧の禁則候補", row))
    return found

def compact(s):
    return re.sub(r"\s+", "", unicodedata.normalize("NFKC", s or ""))


def shape(page):
    return page.locator("figure svg").evaluate_all("""xs=>xs.map(s=>[...s.querySelectorAll('text,path,rect,line,circle,polygon')].map(x=>[x.tagName,x.textContent,[...x.attributes].map(a=>[a.name,a.value])]))""")


def fit(page):
    return page.evaluate("""()=>document.documentElement.scrollWidth<=innerWidth+2&&
      [...document.querySelectorAll('main>section')].every(s=>s.scrollWidth<=s.clientWidth+2)""")


def screenshot(page, name):
    if CAP:
        CAP.mkdir(exist_ok=True, parents=True)
        page.screenshot(path=str(CAP / name), full_page=True, animations="disabled")


def main():
    with TemporaryDirectory() as t, sync_playwright() as pw:
        opt = {"executable_path": os.environ["CHROMIUM_BIN"]} if os.getenv("CHROMIUM_BIN") else {}
        browser = pw.chromium.launch(headless=True, **opt)
        print("Chromium:", browser.version)
        ctx = browser.new_context(viewport={"width":390,"height":844}, accept_downloads=True)
        page = ctx.new_page()
        external, errors = [], []
        page.on("request", lambda r: external.append(r.url) if r.url.startswith(("http:","https:")) else None)
        page.on("pageerror", lambda e: errors.append(str(e)))
        page.goto(BOOK.as_uri())
        phrase = page.evaluate("CSS.supports('word-break','auto-phrase')")
        print("auto-phrase:", phrase)
        observations = {"phrase_supported": phrase}
        if OLD:
            for width in (390,320):
                page.set_viewport_size({"width":width,"height":844})
                page.goto(Path(OLD).resolve().as_uri())
                observations[f"old-{width}"] = split_terms(page, KNOWN_OLD_WRAP)
                print("旧見本で分割された手掛かり:",width,json.dumps(observations[f"old-{width}"], ensure_ascii=False))
        for path, mode, terms in ((BOOK,"book",BOOK_TERMS),(KEY,"keyword",KEY_TERMS)):
            for width, scale in ((1280,100),(390,100),(320,100),(320,200)):
                tag=f"{mode}-{width}-{scale}"
                page.set_viewport_size({"width":width,"height":844})
                page.goto(path.as_uri())
                page.evaluate(f"document.documentElement.style.fontSize='{scale}%'")
                check(tag+"横切れなし",fit(page))
                faults=policy_errors(page)
                if faults: print("組版で確認する箇所",json.dumps(faults,ensure_ascii=False))
                check(tag+"手動改行・危険な強制折返しと基本禁則なし",not faults)
                if scale==100:
                    bad=split_terms(page,terms)
                    observations[tag]=bad
                    print("既知語句の分割候補",tag,json.dumps(bad,ensure_ascii=False))
                    if phrase:
                        check(tag+"既知の短い語句が一行",not bad)
                if mode=="keyword":
                    pair=page.locator(".compare .paired-cell").evaluate_all("(es)=>es.map(e=>{let r=e.getBoundingClientRect();return [r.top,r.bottom,r.left]})")
                    steps=page.locator(".action-list li").evaluate_all("(es)=>es.map(e=>{let r=e.getBoundingClientRect();return [r.top,r.bottom,r.left]})")
                    check(tag+"誤解と確認が二組、実行項目が三つ",len(pair)==4 and len(steps)==3)
                    if width==1280:
                        check("PCの比較は左右一対、行動は横3項目",abs(pair[0][0]-pair[1][0])<2 and abs(pair[2][0]-pair[3][0])<2 and pair[0][2]<pair[1][2] and abs(steps[0][0]-steps[2][0])<2)
                    else:
                        check(tag+"対照と手順はDOM順に縦積み",all(pair[i][1]<=pair[i+1][0]+2 for i in range(3)) and all(steps[i][1]<=steps[i+1][0]+2 for i in range(2)))
                    check(tag+"図の語句は枠内",page.locator("figure svg").evaluate("""s=>{const b=s.getBoundingClientRect();return [...s.querySelectorAll('text')].every(t=>{const r=t.getBoundingClientRect();return r.left>=b.left-2&&r.right<=b.right+2&&r.top>=b.top-2&&r.bottom<=b.bottom+2})}"""))
                    check(tag+"図のラベル同士が重ならない", page.locator("figure svg").evaluate("""s=>{const rs=[...s.querySelectorAll('text')].map(t=>t.getBoundingClientRect());return rs.every((a,i)=>rs.slice(i+1).every(b=>Math.min(a.right,b.right)-Math.max(a.left,b.left)<=3||Math.min(a.bottom,b.bottom)-Math.max(a.top,b.top)<=3))}"""))
                    check(tag+"定義・図・比較・行動・出典の順",page.locator("main section").evaluate("""s=>{let es=[s.querySelector('.title-block'),s.querySelector('figure'),s.querySelector('.compare'),s.querySelector('.actions'),s.querySelector('.sources')];return es.every(Boolean)&&es.every((e,i)=>!i||es[i-1].getBoundingClientRect().bottom<=e.getBoundingClientRect().top+2)}"""))
                    screenshot(page,f"{tag}.png")
                # 未対応ブラウザー相当の折り返しでも、幅と内容は保持する。
                if width==320:
                    before=page.locator("main").inner_text()
                    style=page.add_style_tag(content="h1,h2,h3,p,li{word-break:normal!important}")
                    check(tag+"通常折返しの代替でも欠落・横切れなし",fit(page) and before==page.locator("main").inner_text())
                    style.evaluate("e=>e.remove()")
        page.set_viewport_size({"width":390,"height":844})
        page.goto(KEY.as_uri())
        # 故意の退行が見つかるか。デザインのスコアは付けない。
        target=field(page,"key-definition")
        for key,value in (("wordBreak","break-all"),("lineBreak","anywhere"),("whiteSpace","nowrap")):
            target.evaluate("(e,[k,v])=>e.style[k]=v",[key,value])
            check("改変検出 "+key,any(x[0]=="key-definition" for x in policy_errors(page)))
            target.evaluate("(e,k)=>e.style[k]=''",key)
        target.evaluate("e=>e.insertBefore(document.createElement('br'),e.firstChild)")
        check("改変検出 固定br",any(x[0]=="key-definition" for x in policy_errors(page)))
        page.goto(KEY.as_uri())
        page.emulate_media(forced_colors="active")
        screenshot(page,"keyword-forced.png")
        check("強制色でも比較と結論が可視",field(page,"key-summary").is_visible() and field(page,"key-good2").is_visible())
        page.emulate_media(forced_colors="none")
        if CAP:
            ImageOps.grayscale(Image.open(CAP/"keyword-1280-100.png")).save(CAP/"keyword-gray.png")
        page.set_viewport_size({"width":1280,"height":900})
        page.goto(KEY.as_uri())
        pdf=page.pdf(prefer_css_page_size=True,print_background=True)
        reader=PdfReader(BytesIO(pdf))
        if CAP:(CAP/"keyword-print.pdf").write_bytes(pdf)
        check("キーワード紙面A4縦1頁",len(reader.pages)==1 and abs(float(reader.pages[0].mediabox.width)-595.28)<3 and abs(float(reader.pages[0].mediabox.height)-841.89)<3)
        printed=compact(reader.pages[0].extract_text())
        for edit in ("key-title","key-definition","key-summary","key-bad1","key-good1","key-bad2","key-good2","key-act1","key-act2","key-act3","key-safety"):
            check("印刷に内容が残る "+edit,compact(field(page,edit).inner_text()) in printed)
        original=shape(page)
        page.goto((ROOT/"editor.html").as_uri())
        raw=KEY.read_text(encoding="utf-8")
        page.locator("#open").set_input_files(str(KEY))
        pane=page.frame_locator("#canvas")
        slot=pane.locator('[data-edit-id="key-definition"]')
        expect(slot).to_have_attribute("contenteditable","plaintext-only")
        check("静的編集室で関係図保全",original==shape(pane))
        old=slot.inner_text()
        slot.fill(old+"（確認用）")
        revised=page.locator("#source").input_value()
        check("編集対象一行だけ変更",revised.count("\n")==raw.count("\n") and sum(a!=b for a,b in zip(raw.splitlines(),revised.splitlines()))==1)
        page.locator("#compare").click()
        check("編集の差分表示","削除 1行、追加 1行" in page.locator("#diff-status").inner_text())
        with page.expect_download() as d:
            page.locator("#save").click()
        destination=Path(t)/"keyword-edited.html"
        d.value.save_as(destination)
        check("原本不変で別名保存",destination.read_text(encoding="utf-8")==revised and KEY.read_text()==raw)
        page.locator("#open").set_input_files(str(destination))
        expect(slot).to_have_text(old+"（確認用）")
        check("別名保存の再読込",True)
        off=browser.new_context(java_script_enabled=False,has_touch=True,viewport={"width":320,"height":740})
        offpage=off.new_page();offpage.goto(KEY.as_uri())
        check("JSなしでも定義・図・行動・出典が読める",all(offpage.locator(sel).is_visible() for sel in (".definition","figure svg",".compare",".actions",".sources")))
        off.close()
        check("外部通信・JS例外なし",not external and not errors)
        if CAP:(CAP/"wrap-observations.json").write_text(json.dumps(observations,ensure_ascii=False,indent=2))
        print(count,"項目合格")
        browser.close()


if __name__=="__main__":
    main()
