"""HTMLSlide の file:// 入口を検証する。外部ページや本番データは使わない。"""
import os
from pathlib import Path
from tempfile import TemporaryDirectory

from playwright.sync_api import expect, sync_playwright

ROOT = Path(__file__).resolve().parents[1]
checks = []


def check(label, truth):
    if not truth:
        raise AssertionError(label)
    checks.append(label)
    print("OK", label, flush=True)


def upload(page, selector, data, name="fixture.html"):
    page.locator(selector).set_input_files(
        {"name": name, "mimeType": "text/html", "buffer": data}
    )


with TemporaryDirectory() as temp, sync_playwright() as p:
    options = {"headless": True}
    if os.getenv("CHROMIUM_BIN"):
        options["executable_path"] = os.environ["CHROMIUM_BIN"]
    browser = p.chromium.launch(**options)
    print("Chromium", browser.version)
    ctx = browser.new_context(accept_downloads=True, viewport={"width": 1280, "height": 900})
    page = ctx.new_page()
    remote, blocked, responses, errors = [], [], [], []
    page.on("request", lambda r: remote.append(r.url) if r.url.startswith(("https:", "http:")) else None)
    page.on("requestfailed", lambda r: blocked.append(r.url) if r.failure == "csp" else None)
    page.on("response", lambda r: responses.append(r.url) if r.url.startswith(("https:", "http:")) else None)
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.on("dialog", lambda d: d.accept())
    page.goto((ROOT / "editor.html").as_uri())
    panel = page.frame_locator("#canvas")
    slot = panel.locator('[data-edit-id="opening-title"]')
    expect(slot).to_have_attribute("contenteditable", "plaintext-only")
    check("初期表示・見たまま編集欄", slot.inner_text() == "集合は午前です")
    page.locator("#slide").select_option("evidence")
    expect(panel.locator('section[data-slide-id="opening"]')).to_have_count(0)
    expect(panel.locator('section[data-slide-id="evidence"]')).to_be_visible()
    check("スライド選択", True)
    page.locator("#slide").select_option("")
    expect(slot).to_have_attribute("contenteditable", "plaintext-only")

    src = page.locator("#source")
    base = src.input_value()
    page.locator("#compare").click()
    check("編集前は差分なし", "差分なし" in page.locator("#diff-status").inner_text())
    slot.fill("日本語 & <編集>")
    check("差分なしの後に編集すると判定と古い件数が消える",
          "もう一度比較" in page.locator("#diff-status").inner_text() and
          "差分なし" not in page.locator("#diff-status").inner_text() and
          page.locator("#slides-diff li").count()==0)
    changed = src.input_value()
    check("文字修正をソースへ反映・他の行不変", changed == base.replace("集合は午前です", "日本語 &amp; &lt;編集&gt;"))
    page.locator("#format").select_option("strong")
    page.locator("#apply-format").click()
    expect(panel.locator('[data-edit-id="opening-title"] strong')).to_have_text("日本語 & <編集>")
    check("太字の見たまま表示とソース", "<strong>日本語 &amp; &lt;編集&gt;</strong>" in src.input_value())
    page.locator("#compare").click()
    check("行の差分", "削除 1行、追加 1行" in page.locator("#diff-status").inner_text())
    check("スライドIDの更新", "更新：opening" in page.locator("#slides-diff").inner_text())

    page.get_by_role("button", name="opening：このページを表示").click()
    expect(panel.locator("section")).to_have_count(1)
    check("差分から変更ページへ・原稿と比較結果は維持",
          page.locator("#slide").input_value()=="opening" and
          "日本語 &amp; &lt;編集&gt;" in src.input_value() and
          page.locator("#slide").evaluate("e=>e===document.activeElement") and
          "更新：opening" in page.locator("#slides-diff").inner_text())
    revised = src.input_value()
    edition = revised.replace('data-slide-id="opening"','data-slide-id="renamed"')
    src.fill(edition)
    check("ソース直編集で古い行差分とページ移動を一緒に消す",
          not page.locator("#diff span, #slides-diff li").count())
    page.locator("#compare").click()
    page.get_by_role("button", name="renamed：このページを表示").press("Enter")
    expect(panel.locator('section[data-slide-id="renamed"]')).to_be_visible()
    check("ソースで追加したページへキーで移動・削除ページは移動不可",
          page.locator("#slide").input_value()=="renamed" and
          not page.get_by_role("button", name="opening：このページを表示").count())
    src.fill(revised)
    page.locator("#preview").click()
    upload(page, "#reference", base.replace("直したページを開く", "別の参考").encode(), "baseline.htm")
    expect(page.locator("#diff-status")).to_contain_text("baseline.htm")
    check("別ファイル比較", "更新：evidence" in page.locator("#slides-diff").inner_text())
    src.fill(src.input_value()+"\n")
    check("外部比較後の編集は比較元名と再比較の案内だけを残す",
          "baseline.htm" in page.locator("#diff-status").inner_text() and
          "もう一度比較" in page.locator("#diff-status").inner_text() and
          not page.locator("#diff span, #slides-diff li").count())
    src.fill(revised)
    source_before_reset = src.input_value()
    page.locator("#reset-ref").click()
    check("比較元の切替は編集原稿を巻き戻さない",src.input_value()==source_before_reset)
    check("読込時比較へ復帰", "読込時の版" in page.locator("#diff-status").inner_text())

    with page.expect_download() as d:
        page.locator("#save").click()
    f = Path(temp) / d.value.suggested_filename
    d.value.save_as(f)
    check("ダウンロード", f.read_bytes() == src.input_value().encode())
    upload(page, "#open", f.read_bytes(), f.name)
    expect(slot).to_have_attribute("contenteditable", "plaintext-only")
    check("再読込後の文字・太字", slot.locator("strong").inner_text() == "日本語 & <編集>")
    page.locator("summary").click()
    page.locator("#snippet").fill('<h2>本文に埋める静的な表</h2><table><tr><td>17</td></tr></table><script>parent.unwanted=1</script><img src="https://blocked.invalid/embed"><form action="https://blocked.invalid/form"></form>')
    src.evaluate("(e) => { const i=e.value.indexOf('</main>'); e.setSelectionRange(i,i); }")
    page.locator("#embed").click()
    expect(page.locator("#status")).to_contain_text("静的なHTML")
    nested = panel.frame_locator("iframe")
    expect(nested.locator("td")).to_have_text("17")
    raw = src.input_value()
    check("埋め込みの隔離とスクリプト・URLの除去", 'sandbox=""' in raw and "blocked.invalid" not in raw and "parent.unwanted" not in raw)
    check("埋め込みの再読込", nested.locator("h2").inner_text() == "本文に埋める静的な表")
    src.evaluate("(e) => { const i=e.value.indexOf('charset='); e.setSelectionRange(i,i); }")
    page.locator("#embed").click()
    check("タグ途中への挿入を拒否して原本不変", src.input_value() == raw and "要素の間" in page.locator("#status").inner_text())

    suspicious = (
        '<!doctype html><meta http-equiv=refresh content="0;url=https://blocked.invalid/refresh">'
        '<style>@import url("https://blocked.invalid/css");p{background-image:url(https://blocked.invalid/bg)}</style>'
        '<section data-slide-id="s"><h1>隔離の見本</h1><p>安全な見出し</p></section>'
        '<script>parent.unwanted=1</script><img src="https://blocked.invalid/image" onerror="parent.unwanted=2">'
        '<a href="https://blocked.invalid/nav" ping="https://blocked.invalid/ping">リンク見本</a>'
        '<iframe src="https://blocked.invalid/frame"></iframe>'
    )
    upload(page, "#open", suspicious.encode(), "suspicious.html")
    expect(panel.locator("h1")).to_have_text("隔離の見本")
    panel.get_by_text("リンク見本").click()
    check("外部URLの遷移・スクリプト・通信なし", not responses and set(remote) == set(blocked) == {"https://blocked.invalid/css", "https://blocked.invalid/bg"} and page.evaluate("window.unwanted===undefined"))
    check("読み込んだソースを無断変更しない", src.input_value() == suspicious)
    current = src.input_value()
    upload(page, "#open", b"\xff\xfe\x00", "bad.html")
    expect(page.locator("#status")).to_contain_text("開けませんでした")
    check("非UTF-8を拒否・編集状態維持", current == src.input_value())

    untouched = "\ufeff<!doctype html>\r\n<h1>原本</h1>\r\n".encode()
    upload(page, "#open", untouched, "untouched.htm")
    expect(panel.locator("h1")).to_have_text("原本")
    with page.expect_download() as d:
        page.locator("#save").click()
    d.value.save_as(Path(temp) / "untouched-output.html")
    check("無編集でUTF-8 BOM・CRLFを維持", (Path(temp) / "untouched-output.html").read_bytes() == untouched)

    upload(page, "#open", (ROOT / "examples" / "starter.html").read_bytes(), "starter.html")
    expect(slot).to_have_attribute("contenteditable", "plaintext-only")
    page.set_viewport_size({"width": 390, "height": 844})
    expect(page.locator("#canvas")).to_be_visible()
    check("390pxでページ横はみ出しなし", page.evaluate("document.documentElement.scrollWidth <= innerWidth"))
    slot.fill("小画面でも編集")
    check("狭い画面で見たまま編集", "小画面でも編集" in src.input_value())
    # 既定の短いIDでは現れない。長いファイル名と有効な64文字のIDを実際の差分に出す。
    long_id="a"*64
    src.fill(src.input_value().replace('data-slide-id="opening"',f'data-slide-id="{long_id}"'))
    upload(page,"#reference",base.encode(),"b"*110+".html")
    expect(page.get_by_role("button",name=long_id+"：このページを表示")).to_be_visible()
    for width,scale in ((1280,100),(390,100),(320,100),(320,200)):
        page.set_viewport_size({"width":width,"height":800})
        page.evaluate("(n)=>document.documentElement.style.fontSize=n+'%'",scale)
        check(f"差分の長いIDと比較元名：{width}px文字{scale}%で横切れなし",
              page.evaluate("document.documentElement.scrollWidth <= innerWidth"))
    page.get_by_role("button",name=long_id+"：このページを表示").click()
    check("320px文字200%で長い移動先の通知も横切れなし",
          page.locator("#slide").input_value()==long_id and
          page.evaluate("document.documentElement.scrollWidth <= innerWidth"))
    check("ブラウザーの未処理例外なし", not errors)
    check("全操作で外部応答なし・外部CSSと画像参照の試行はCSP拒否", not responses and set(remote) == set(blocked))
    print(f"{len(checks)}項目合格")
    browser.close()
