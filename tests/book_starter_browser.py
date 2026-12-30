"""書籍型見本の通常閲覧と編集室入口を検証する。外部ページは開かない。"""
import os
import io
import re
import unicodedata
from pypdf import PdfReader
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
    count = len(ids)
    check("14ページ・一意な安定ID", count == 14 and len({x[0] for x in ids}) == count and all(x[0] == x[1] for x in ids))
    check("PCで全ページが縦長（A4相当の最小比率）", pages.evaluate_all("(xs)=>xs.every(x=>x.getBoundingClientRect().height/x.getBoundingClientRect().width>=1.38)"))
    check("図解9点・同等説明", page.locator("main figure").count() == 9 and page.locator("main figure figcaption").count() == 9 and page.locator("main figure figcaption").evaluate_all("(xs)=>xs.every(x=>x.innerText.trim().length>10)"))
    check("SVGの名前・図注と本文", page.get_by_role("img",name="元のHTMLから新しいHTMLへ").count()==1 and page.locator("#cover-svg-desc").count()==1 and page.locator("#cover-diagram .diagram-labels").inner_text().count("元のファイル")==1)
    check("判断と比較の図", page.locator("#decision-diagram .decision-branches>div").count()==2 and page.locator("#diff-diagram table th[scope=row]").count()==3 and page.locator("#journey-diagram .flow li").count()==5)
    check("ページ番号と二桁ページ", pages.locator(".running span:last-child").all_inner_texts()==[f"{i+1} / {count}" for i in range(count)])
    pattern = re.compile(r'<(?:h[1-6]|p|li) data-edit-id="[A-Za-z][A-Za-z0-9_-]{0,63}">[^<\r\n]*</(?:h[1-6]|p|li)>')
    check("一行で編集可能な物理行",sum(bool(pattern.fullmatch(line.strip())) for line in RAW.decode("utf-8").splitlines())==page.locator("[data-edit-id]").count())
    links = page.locator('a[href^="#"]').evaluate_all('(xs) => xs.map(x=>x.hash.slice(1))')
    check("目次と前後移動先が実在", all(x in {v[0] for v in ids} for x in links))
    check("語句一覧・出典・禁止語なし", "語句一覧" in page.locator("#glossary").inner_text()
          and "[1]" in page.locator("#sources").inner_text()
          and all(x not in " ".join(pages.all_inner_texts()) for x in ("初学者", "中学生")))
    toc = page.locator("#contents .toc a")
    for i, target in enumerate(("#chapter-one", "#chapter-two", "#practice", "#answers", "#summary", "#glossary", "#sources")):
        page.goto(BOOK.as_uri() + "#contents")
        toc.nth(i).click()
        check("目次リンク " + target, page.url.endswith(target))
    # 答えは練習ページとは別に置き、読む順と解答への移動を試す。本文は目視で根拠と照合する。
    check("例題から別条件の問と解答へ", ids[3][0] == "worked-example" and ids[9][0] == "practice" and ids[10][0] == "answers"
          and page.locator("#practice .question h3").count() == 2
          and page.locator("#answers .question h3").count() == 2
          and not page.locator("#practice [data-edit-id^=answer-]").count())
    page.goto(BOOK.as_uri() + "#practice")
    page.locator("#practice .pager a").last.click()
    check("練習から解答を読める", page.url.endswith("#answers") and page.locator("#answers .question p").count() == 4)
    page.locator("#answers .pager a").first.click()
    check("解答から練習に戻れる", page.url.endswith("#practice"))
    check("教育設計の根拠は巻末にある", page.locator('#sources a[href="https://ies.ed.gov/ncee/wwc/PracticeGuide/1"]').count() == 1)
    for width, height in ((1280, 900), (390, 844), (320, 740)):
        page.set_viewport_size({"width": width, "height": height})
        page.goto(BOOK.as_uri() + "#cover")
        check(f"{width}px横はみ出しなし", page.evaluate("document.documentElement.scrollWidth <= innerWidth"))
        if width < 500:
            check(f"{width}px比率解除・可変高さ", pages.nth(1).evaluate("(e)=>getComputedStyle(e).minHeight==='0px'"))
            check(f"{width}px図の縦配置", page.locator("#decision-diagram .decision-branches").evaluate("(e)=>getComputedStyle(e).gridTemplateColumns.split(' ').length===1"))
        if os.getenv("VERIFY_CAPTURE_DIR"):
            capture=Path(os.environ["VERIFY_CAPTURE_DIR"]); capture.mkdir(parents=True,exist_ok=True)
            for i in range(count): pages.nth(i).screenshot(path=str(capture/f"book-{width}-{i+1:02}.png"),animations="disabled")
        for i in range(count-1):
            pages.nth(i).locator(".pager a").last.click()
            expect(page).to_have_url(BOOK.as_uri() + "#" + ids[i+1][0])
        for i in range(count-1, 0, -1):
            pages.nth(i).locator(".pager a").first.click()
            expect(page).to_have_url(BOOK.as_uri() + "#" + ids[i-1][0])
        check(f"{width}px全ページ往復", True)
        check(f"{width}px各ページ内の表示枠", pages.evaluate_all(
            "(xs) => xs.every(s => s.scrollWidth <= s.clientWidth + 2 && "
            "[...s.querySelectorAll('*')].every(e => !e.clientWidth || getComputedStyle(e).display === 'inline' || e.scrollWidth <= e.clientWidth + 2))"))
    page.set_viewport_size({"width": 320, "height": 740})
    page.evaluate("document.documentElement.style.fontSize='200%'")
    check("320pxと200%ルート文字拡大の横幅", page.evaluate("document.documentElement.scrollWidth <= innerWidth") and pages.evaluate_all("(xs)=>xs.every(s=>s.scrollWidth<=s.clientWidth+2)"))
    page.evaluate("document.documentElement.style.fontSize=''")
    page.set_viewport_size({"width": 1280, "height": 900})
    page.goto(BOOK.as_uri())
    for i in range(1, count):
        page.keyboard.press("ArrowRight")
        check(f"右キーで{i+1}ページ目の先頭", abs(pages.nth(i).bounding_box()["y"]) <= 25)
    page.keyboard.press("ArrowRight")
    check("右キーは最終ページで止まる", abs(pages.nth(count-1).bounding_box()["y"]) <= 25)
    for i in range(count-2, -1, -1):
        page.keyboard.press("ArrowLeft")
        check(f"左キーで{i+1}ページ目の先頭", abs(pages.nth(i).bounding_box()["y"]) <= 25)
    page.keyboard.press("ArrowLeft")
    check("左キーは表紙で止まる", abs(pages.nth(0).bounding_box()["y"]) <= 25)
    page.emulate_media(media="print")
    check("印刷用ナビ非表示・全ページ表示", page.locator(".pager").evaluate_all('(xs)=>xs.every(x=>getComputedStyle(x).display==="none")')
          and pages.evaluate_all('(xs)=>xs.every(x=>getComputedStyle(x).display!=="none")'))
    headings=pages.evaluate_all("(xs)=>xs.map(s=>s.querySelector('h1,h2,h3').innerText)")
    captions=page.locator("figure figcaption").all_inner_texts()
    pdf = page.pdf(prefer_css_page_size=True, print_background=True)
    check("印刷PDF生成", pdf.startswith(b"%PDF") and len(pdf) > 1000)
    reader=PdfReader(io.BytesIO(pdf))
    check("A4縦・全14ページ",len(reader.pages)==count and all(abs(float(pg.mediabox.width)-595.28)<3 and abs(float(pg.mediabox.height)-841.89)<3 for pg in reader.pages))
    def compact(txt): return re.sub(r"\s+","",unicodedata.normalize("NFKC",txt))
    text=[compact(pg.extract_text()) for pg in reader.pages]
    check("実PDFのページ番号と見出し",all(f"{i+1}/{count}" in tx and compact(headings[i]) in tx for i,tx in enumerate(text)))
    check("実PDFの図注9件",all(compact(caption) in "".join(text) for caption in captions))
    for sid, n in (("practice", 9), ("answers", 10)):
        # 練習と解答の本文が別々の物理ページに収まり、欠落していないこと。
        ps = page.locator(f"#{sid} .question h3, #{sid} .question p").all_inner_texts()
        check("実PDFの全問・解答文 " + sid, bool(ps) and all(compact(x) in text[n] for x in ps))
    if os.getenv("VERIFY_CAPTURE_DIR"): (Path(os.environ["VERIFY_CAPTURE_DIR"])/"book-print.pdf").write_bytes(pdf)
    page.emulate_media(media="screen")
    offline = browser.new_context(java_script_enabled=False, viewport={"width": 390, "height": 844})
    op = offline.new_page()
    op.goto(BOOK.as_uri() + "#contents")
    op.locator("#contents .toc a").first.click()
    expect(op).to_have_url(BOOK.as_uri() + "#chapter-one")
    check("JavaScriptなしでも目次と本文・図解", op.locator("#chapter-one").is_visible() and op.locator("#procedure").is_visible() and op.locator("#cover-diagram svg").is_visible())
    op.goto(BOOK.as_uri() + "#practice")
    op.locator("#practice .pager a").last.click()
    expect(op).to_have_url(BOOK.as_uri() + "#answers")
    check("JavaScriptなしで練習・解答本文が読める", op.locator("#practice .question p").count() == 2 and op.locator("#answers .question p").count() == 4)
    offline.close()
    edits = page.locator("[data-edit-id]").count()
    page.goto((ROOT / "editor.html").as_uri())
    page.locator("#open").set_input_files(str(BOOK))
    pane = page.frame_locator("#canvas")
    slot = pane.locator('[data-edit-id="worked-after"]')
    expect(slot).to_have_attribute("contenteditable", "plaintext-only")
    check("編集室で全指定欄が有効", pane.locator('[contenteditable="plaintext-only"]').count() == edits)
    check("編集室でSVGと図の説明も静的に保持",pane.locator("#cover-diagram svg path").count()>=4 and pane.locator("#decision-diagram .decision-branches>div").count()==2 and pane.locator("figure figcaption").count()==9)
    check("編集室でも練習・解答を静的表示", pane.locator("#practice .question").count() == 2 and pane.locator("#answers .question").count() == 2
          and pane.locator('#practice [data-edit-id="practice-q1"]').get_attribute("contenteditable") == "plaintext-only")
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
