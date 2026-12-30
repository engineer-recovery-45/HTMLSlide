"""書籍型見本の通常閲覧と編集室入口を検証する。外部ページは開かない。"""
import os
from pathlib import Path
from tempfile import TemporaryDirectory

from playwright.sync_api import expect, sync_playwright

ROOT = Path(__file__).resolve().parents[1]
BOOK = ROOT / "examples" / "book-starter.html"
RAW = BOOK.read_bytes()
checks = []


def check(label, result):
    if not result:
        raise AssertionError(label)
    checks.append(label)
    print("OK", label, flush=True)


with TemporaryDirectory() as temp, sync_playwright() as p:
    options = {"headless": True}
    if os.getenv("CHROMIUM_BIN"):
        options["executable_path"] = os.environ["CHROMIUM_BIN"]
    browser = p.chromium.launch(**options)
    print("Chromium", browser.version, flush=True)
    ctx = browser.new_context(accept_downloads=True, viewport={"width": 1280, "height": 900})
    page = ctx.new_page()
    errors, remote = [], []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.on("request", lambda r: remote.append(r.url) if r.url.startswith(("https:", "http:")) else None)
    page.goto(BOOK.as_uri())
    pages = page.locator("main > section[data-slide-id]")
    ids = pages.evaluate_all("(xs) => xs.map(x => [x.id, x.dataset.slideId])")
    check("9ページ・一意な安定ID", len(ids) == 9 and len({x[0] for x in ids}) == 9 and all(x[0] == x[1] for x in ids))
    links = page.locator('a[href^="#"]').evaluate_all('(xs) => xs.map(x=>x.hash.slice(1))')
    check("目次と前後移動先が実在", all(x in {v[0] for v in ids} for x in links))
    check("語句一覧・出典・禁止語なし", "語句一覧" in page.locator("#glossary").inner_text()
          and "[1]" in page.locator("#sources").inner_text()
          and all(x not in " ".join(pages.all_inner_texts()) for x in ("初学者", "中学生")))
    toc = page.locator("#contents .toc a")
    for i, target in enumerate(("#chapter-one", "#chapter-two", "#summary", "#glossary", "#sources")):
        page.goto(BOOK.as_uri() + "#contents")
        toc.nth(i).click()
        check("目次リンク " + target, page.url.endswith(target))
    for width, height in ((1280, 900), (390, 844), (320, 740)):
        page.set_viewport_size({"width": width, "height": height})
        page.goto(BOOK.as_uri() + "#cover")
        check(f"{width}px横はみ出しなし", page.evaluate("document.documentElement.scrollWidth <= innerWidth"))
        for i in range(8):
            pages.nth(i).locator(".pager a").last.click()
            expect(page).to_have_url(BOOK.as_uri() + "#" + ids[i+1][0])
        for i in range(8, 0, -1):
            pages.nth(i).locator(".pager a").first.click()
            expect(page).to_have_url(BOOK.as_uri() + "#" + ids[i-1][0])
        check(f"{width}px全ページ往復", True)
        check(f"{width}px各ページ内の表示枠", pages.evaluate_all(
            "(xs) => xs.every(s => s.scrollWidth <= s.clientWidth + 2 && "
            "[...s.querySelectorAll('*')].every(e => !e.clientWidth || getComputedStyle(e).display === 'inline' || e.scrollWidth <= e.clientWidth + 2))"))
    page.set_viewport_size({"width": 320, "height": 740})
    page.evaluate("document.documentElement.style.fontSize='200%'")
    check("320pxと200%ルート文字拡大の横幅", page.evaluate("document.documentElement.scrollWidth <= innerWidth"))
    page.evaluate("document.documentElement.style.fontSize=''")
    page.set_viewport_size({"width": 1280, "height": 900})
    page.goto(BOOK.as_uri())
    for i in range(1, 9):
        page.keyboard.press("ArrowRight")
        check(f"右キーで{i+1}ページ目の先頭", abs(pages.nth(i).bounding_box()["y"]) <= 25)
    page.keyboard.press("ArrowRight")
    check("右キーは最終ページで止まる", abs(pages.nth(8).bounding_box()["y"]) <= 25)
    for i in range(7, -1, -1):
        page.keyboard.press("ArrowLeft")
        check(f"左キーで{i+1}ページ目の先頭", abs(pages.nth(i).bounding_box()["y"]) <= 25)
    page.keyboard.press("ArrowLeft")
    check("左キーは表紙で止まる", abs(pages.nth(0).bounding_box()["y"]) <= 25)
    page.emulate_media(media="print")
    check("印刷用ナビ非表示・全ページ表示", page.locator(".pager").evaluate_all('(xs)=>xs.every(x=>getComputedStyle(x).display==="none")')
          and pages.evaluate_all('(xs)=>xs.every(x=>getComputedStyle(x).display!=="none")'))
    pdf = page.pdf(prefer_css_page_size=True, print_background=True)
    check("印刷PDF生成", pdf.startswith(b"%PDF") and len(pdf) > 1000)
    page.emulate_media(media="screen")
    offline = browser.new_context(java_script_enabled=False, viewport={"width": 390, "height": 844})
    op = offline.new_page()
    op.goto(BOOK.as_uri() + "#contents")
    op.locator("#contents .toc a").first.click()
    expect(op).to_have_url(BOOK.as_uri() + "#chapter-one")
    check("JavaScriptなしでも目次と本文", op.locator("#chapter-one").is_visible() and op.locator("#procedure").is_visible())
    offline.close()
    edits = page.locator("[data-edit-id]").count()
    page.goto((ROOT / "editor.html").as_uri())
    page.locator("#open").set_input_files(str(BOOK))
    pane = page.frame_locator("#canvas")
    slot = pane.locator('[data-edit-id="worked-after"]')
    expect(slot).to_have_attribute("contenteditable", "plaintext-only")
    check("編集室で全指定欄が有効", pane.locator('[contenteditable="plaintext-only"]').count() == edits)
    slot.fill("集合は午後4時です。")
    updated = page.locator("#source").input_value()
    check("1行だけを変更", updated == RAW.decode("utf-8").replace("集合は午後3時です。", "集合は午後4時です。"))
    page.locator("#compare").click()
    check("行差分・スライドID差分", "削除 1行、追加 1行" in page.locator("#diff-status").inner_text()
          and "更新：worked-example" in page.locator("#slides-diff").inner_text())
    with page.expect_download() as d:
        page.locator("#save").click()
    result = Path(temp) / "book-edited.html"
    d.value.save_as(result)
    check("保存内容一致・原本維持", result.read_bytes() == updated.encode("utf-8") and BOOK.read_bytes() == RAW)
    page.locator("#open").set_input_files(str(result))
    expect(slot).to_have_text("集合は午後4時です。")
    check("保存物を再読込", True)
    check("外部通信・未処理例外なし", not remote and not errors)
    print(f"{len(checks)}項目合格")
    browser.close()
