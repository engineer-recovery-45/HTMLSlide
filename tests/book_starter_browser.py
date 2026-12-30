"""書籍型見本の読順・表示・印刷・編集室を実ブラウザーで確認する。"""
import io
import json
import os
import re
import unicodedata
from pathlib import Path
from tempfile import TemporaryDirectory

from playwright.sync_api import expect, sync_playwright
from pypdf import PdfReader

ROOT = Path(__file__).resolve().parents[1]
BOOK = ROOT / "examples" / "book-starter.html"
RAW = BOOK.read_text(encoding="utf-8")
CAPTURE = Path(os.environ["VERIFY_CAPTURE_DIR"]) if os.getenv("VERIFY_CAPTURE_DIR") else None
OLD = Path(os.environ["VERIFY_OLD_BOOK"]).resolve() if os.getenv("VERIFY_OLD_BOOK") else None
IDS = ["cover", "waves", "race", "record", "practice", "methods", "sources"]
count = 0


def check(label, ok):
    global count
    assert ok, label
    count += 1
    print("OK", label, flush=True)


def compact(text):
    return re.sub(r"\s+", "", unicodedata.normalize("NFKC", text).replace("⻑", "長"))


def metrics(page, old=False):
    return page.evaluate("""(old) => {
      const root = document.querySelector('main');
      const cover = root.querySelector('section');
      const rect = e => Math.round(e.getBoundingClientRect().bottom + scrollY);
      return {
        pages: root.querySelectorAll('section[data-slide-id]').length,
        figures: root.querySelectorAll('figure').length,
        first: {
          heading: rect(cover.querySelector('h1')),
          answer_or_lead: rect(cover.querySelector(old ? '.lead' : '.answer')),
          first_figure: rect(cover.querySelector('figure')),
          cue_or_caution: rect(cover.querySelector(old ? '.cover-map' : '.caution'))
        },
        visible_cover_chars: cover.innerText.replace(/\\s/gu,'').length,
        visible_body_chars: root.innerText.replace(/\\s/gu,'').length,
        first_real_case_page: [...root.querySelectorAll('section[data-slide-id]')].findIndex(s => s.id === (old ? 'worked-example' : 'record'))+1,
        viewport: {width:innerWidth,height:innerHeight}
      };
    }""", old)


with TemporaryDirectory() as work, sync_playwright() as p:
    args = {"headless": True}
    if os.getenv("CHROMIUM_BIN"):
        args["executable_path"] = os.environ["CHROMIUM_BIN"]
    browser = p.chromium.launch(**args)
    print("Chromium", browser.version, flush=True)
    ctx = browser.new_context(accept_downloads=True, viewport={"width":1280,"height":900})
    page = ctx.new_page()
    errors, remote = [], []
    page.on("pageerror", lambda err: errors.append(str(err)))
    page.on("request", lambda req: remote.append(req.url) if req.url.startswith(("https:", "http:")) else None)
    page.goto(BOOK.as_uri())
    sheets = page.locator("main > section[data-slide-id]")
    check("全7ページの安定ID・一致", sheets.evaluate_all("(xs)=>xs.map(e=>e.id===e.dataset.slideId?e.id:null)") == IDS)
    check("PCで縦長1列", sheets.evaluate_all("(xs)=>xs.every(x=>x.getBoundingClientRect().height/x.getBoundingClientRect().width>=1.38)"))
    check("全ページ番号", sheets.locator(".running span:last-child").all_inner_texts() == [f"{i} / 7" for i in range(1,8)])
    check("図6点・図注・近接した根拠", page.locator("main figure").count()==6 and
          page.locator("main figure").evaluate_all("(xs)=>xs.every(f=>f.querySelector('figcaption a[href^=\"#src-\"]'))"))
    check("図のラベルを別の凡例に置かない", page.locator("#cover-diagram .route b").all_inner_texts()==["速報の情報","地面の強い揺れ"]
          and page.locator("#cover-diagram .route span").all_inner_texts()==["先に届く","あとから届く"])
    check("発表の実測と受信の余裕を混同しない",
          page.locator("#record-diagram time").all_inner_texts() == ["16時10分10.0秒","16時10分16.0秒"]
          and "受信した人の余裕時間ではない" in page.locator("#practice h3").inner_text()
          and "受信時刻" not in page.locator("#record-diagram").inner_text())
    check("発展がPLUM法と条件・限界を示す", "PLUM法" in page.locator("#methods").inner_text()
          and "時間は短く" in page.locator("#methods").inner_text())
    check("語句一覧と出典・禁止語なし", page.locator("#sources h3").all_inner_texts()==["語句一覧","出典"]
          and page.locator("#sources a[href^=https]").count()==3
          and not any(s in " ".join(sheets.all_inner_texts()) for s in ("初学者","中学生")))
    fields = page.locator("[data-edit-id]")
    pattern = re.compile(r'<(h[1-6]|p|li) data-edit-id="[A-Za-z][A-Za-z0-9_-]{0,63}">[^<\r\n]+</\1>')
    check("編集対象の一意なIDと一行仕様",
          sum(bool(pattern.fullmatch(line.strip())) for line in RAW.splitlines())==fields.count()
          and len(set(fields.evaluate_all("(xs)=>xs.map(e=>e.dataset.editId)")))==fields.count())
    check("全内部リンクが実在", page.locator('a[href^="#"]').evaluate_all("(xs)=>xs.every(a=>document.getElementById(a.hash.slice(1)))"))
    for i, sid in enumerate(IDS[1:]):
        page.goto(BOOK.as_uri()+"#contents")
        page.locator(".toc a").nth(i).click()
        check("目次 "+sid, page.url.endswith("#"+sid))
    if CAPTURE:
        CAPTURE.mkdir(parents=True,exist_ok=True)
    for width, height in ((1280,900),(390,844),(320,740)):
        page.set_viewport_size({"width":width,"height":height})
        page.goto(BOOK.as_uri())
        check(f"{width}px横溢れと各紙面の切れなし",page.evaluate("document.documentElement.scrollWidth<=innerWidth") and
              sheets.evaluate_all("(xs)=>xs.every(e=>e.scrollWidth<=e.clientWidth+2)"))
        check(f"{width}pxまで最初の画面に問い・答え・図全体",
              page.evaluate("""() => ['#cover h1','#cover .answer','#cover-diagram'].every(s=>document.querySelector(s).getBoundingClientRect().bottom<=innerHeight)"""))
        check(f"{width}px主要文字の最小サイズ16px", page.locator(".answer p, .route b, .route span, .compare span, .along li").evaluate_all(
              "(xs)=>xs.every(e=>parseFloat(getComputedStyle(e).fontSize)>=16)"))
        if width<500:
            check(f"{width}px紙面縦比率を解除",sheets.nth(1).evaluate("(e)=>getComputedStyle(e).minHeight==='0px'"))
        if CAPTURE:
            for i in range(len(IDS)):
                sheets.nth(i).screenshot(path=str(CAPTURE/f"new-{width}-{i+1:02}.png"),animations="disabled")
        for i in range(len(IDS)-1):
            sheets.nth(i).locator(".pager a").last.click()
            expect(page).to_have_url(BOOK.as_uri()+"#"+IDS[i+1])
        for i in range(len(IDS)-1,0,-1):
            sheets.nth(i).locator(".pager a").first.click()
            expect(page).to_have_url(BOOK.as_uri()+"#"+IDS[i-1])
        check(f"{width}px全ページの前後移動",True)
    page.evaluate("document.documentElement.style.fontSize='200%'")
    check("320px・文字200%で切れなし",page.evaluate("document.documentElement.scrollWidth<=innerWidth") and
          sheets.evaluate_all("(xs)=>xs.every(e=>e.scrollWidth<=e.clientWidth+2)"))
    check("文字200%でラベルは詰めず、必要に応じて次の行へ",
          page.locator(".route b, .route span").evaluate_all(
              "(xs)=>xs.every(e=>e.getBoundingClientRect().height<=parseFloat(getComputedStyle(e).lineHeight)*2+2)"))
    if CAPTURE:
        for i in range(len(IDS)):
            sheets.nth(i).screenshot(path=str(CAPTURE/f"new-320-200pct-{i+1:02}.png"),animations="disabled")
    page.evaluate("document.documentElement.style.fontSize=''")
    page.goto(BOOK.as_uri())
    if CAPTURE:
        page.screenshot(path=str(CAPTURE/"new-first-320.png"))
    new_metrics=metrics(page)
    if OLD:
        page.goto(OLD.as_uri())
        print("比較",json.dumps({"old":metrics(page,True),"new":new_metrics},ensure_ascii=False))
        if CAPTURE:
            page.screenshot(path=str(CAPTURE/"old-first-320.png"))
        page.goto(BOOK.as_uri())
    page.set_viewport_size({"width":1280,"height":900})
    for i in range(1,len(IDS)):
        page.keyboard.press("ArrowRight")
        check("右キー "+IDS[i],abs(sheets.nth(i).bounding_box()["y"])<24)
    for i in range(len(IDS)-2,-1,-1):
        page.keyboard.press("ArrowLeft")
        check("左キー "+IDS[i],abs(sheets.nth(i).bounding_box()["y"])<24)
    disclosure=page.locator("#record-note summary")
    detail=page.locator("#record-note p")
    check("補足を開かずに実例の値と解釈が見える", not detail.is_visible()
          and page.locator("#record-diagram time").last.is_visible() and page.locator('[data-edit-id="record-reason"]').is_visible())
    page.goto(BOOK.as_uri()+"#record")
    for _ in range(page.locator("summary,a").count()):
        page.keyboard.press("Tab")
        if disclosure.evaluate("(e)=>document.activeElement===e"):
            break
    check("Tabで補足の明確なフォーカス",disclosure.evaluate("(e)=>e.matches(':focus-visible')&&parseInt(getComputedStyle(e).outlineWidth)>=3"))
    disclosure.press("Enter")
    before=page.evaluate("scrollY")
    disclosure.press("ArrowRight")
    check("開閉操作中の矢印キーでページを飛ばさない", detail.is_visible() and abs(page.evaluate("scrollY")-before)<3)
    disclosure.press("Space")
    check("Spaceで閉じてフォーカス保持",not detail.is_visible() and disclosure.evaluate("(e)=>document.activeElement===e"))
    page.emulate_media(forced_colors="active",reduced_motion="reduce")
    check("強制色・低モーションでも本文と注意枠",page.locator(".caution").first.is_visible() and
          page.locator(".caution").first.evaluate("(e)=>parseFloat(getComputedStyle(e).borderInlineStartWidth)>0")
          and page.evaluate("matchMedia('(prefers-reduced-motion:reduce)').matches"))
    page.emulate_media(forced_colors="none",reduced_motion="no-preference",media="print")
    pdf=page.pdf(prefer_css_page_size=True,print_background=True)
    reader=PdfReader(io.BytesIO(pdf))
    if CAPTURE:
        (CAPTURE/"new-print.pdf").write_bytes(pdf)
    check("実PDF A4縦7枚、ページ番号・見出し・図注",len(reader.pages)==7 and
          all(abs(float(x.mediabox.width)-595.28)<3 and abs(float(x.mediabox.height)-841.89)<3 for x in reader.pages) and
          all(f"{i}/7" in compact(x.extract_text()) and
              compact(sheets.nth(i-1).locator("h1,h2").first.inner_text()) in compact(x.extract_text()) for i,x in enumerate(reader.pages,1)) and
          all(compact(t) in compact("".join(p.extract_text() for p in reader.pages)) for t in page.locator("figcaption").all_inner_texts()))
    check("実PDFで実例・問・解答と出典を読める",
          "16時10分16.0秒" in compact(reader.pages[3].extract_text()) and
          "答え:6秒は、受信した人の余裕時間ではない" in compact(reader.pages[4].extract_text()) and
          "緊急地震速報のしくみ" in compact(reader.pages[6].extract_text()))
    offline=browser.new_context(java_script_enabled=False,has_touch=True,is_mobile=True,viewport={"width":320,"height":740})
    off=offline.new_page()
    off.goto(BOOK.as_uri())
    off.locator('.toc a[href="#record"]').tap()
    check("JSなしのタッチ相当で実例へ直接移動",off.url.endswith("#record"))
    off.locator("#record-note summary").tap()
    check("JSなしのタッチ相当で任意補足を開閉",off.locator("#record-note p").is_visible())
    off.locator("#record-note summary").tap()
    check("補足を閉じても本文と図は残る",not off.locator("#record-note p").is_visible() and off.locator("#record-diagram").is_visible())
    offline.close()
    page.emulate_media(media="screen")
    page.goto((ROOT/"editor.html").as_uri())
    page.locator("#open").set_input_files(str(BOOK))
    pane=page.frame_locator("#canvas")
    slot=pane.locator('[data-edit-id="record-reason"]')
    expect(slot).to_have_attribute("contenteditable","plaintext-only")
    old=slot.inner_text()
    check("編集室でSVG、本文、全図注が見える",pane.locator("#cover-diagram svg path").count()==2 and pane.locator("figcaption").count()==6)
    check("編集室で図の時刻と閉じた補足の双方を保持",pane.locator("#record-diagram time").count()==2 and not pane.locator("#record-note p").is_visible())
    pane.locator("#record-note summary").click()
    check("編集室でも同じ補足を開ける",pane.locator("#record-note p").is_visible())
    updated="地震波を検知してから最初の警報までの時間です。"
    slot.fill(updated)
    revised=page.locator("#source").input_value()
    check("編集で物理1行だけが変わる",revised==RAW.replace(old,updated))
    page.locator("#compare").click()
    check("行差分と安定ページID差分","削除 1行、追加 1行" in page.locator("#diff-status").inner_text() and
          "更新：record" in page.locator("#slides-diff").inner_text())
    with page.expect_download() as d:
        page.locator("#save").click()
    saved=Path(work)/"book-edited.html"
    d.value.save_as(saved)
    check("別名保存が一致し原本不変",saved.read_text(encoding="utf-8")==revised and BOOK.read_text(encoding="utf-8")==RAW)
    page.locator("#open").set_input_files(str(saved))
    expect(slot).to_have_text(updated)
    check("再読込で変更が見える",True)
    check("外部通信・未処理例外なし",not remote and not errors)
    print(f"{count}項目合格",flush=True)
    browser.close()
