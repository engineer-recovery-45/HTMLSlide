"""7技法の見本をfile://と編集室の実ブラウザー入口で確認する。"""
import os
import io
from pypdf import PdfReader
from pathlib import Path
from tempfile import TemporaryDirectory

from playwright.sync_api import expect, sync_playwright

ROOT = Path(__file__).resolve().parents[1]
MOTION = ROOT / "examples" / "motion-starter.html"
RAW = MOTION.read_bytes()
checks = []


def check(label, truth):
    if not truth:
        raise AssertionError(label)
    checks.append(label)
    print("OK", label, flush=True)


def value(page, name):
    return page.locator('[data-edit-id="' + name + '"]')


with TemporaryDirectory() as temp, sync_playwright() as p:
    tmp = Path(temp)
    options = {"headless": True}
    if os.getenv("CHROMIUM_BIN"):
        options["executable_path"] = os.environ["CHROMIUM_BIN"]
    browser = p.chromium.launch(**options)
    print("Chromium", browser.version, flush=True)
    ctx = browser.new_context(accept_downloads=True, viewport={"width": 1280, "height": 900}, reduced_motion="no-preference")
    # OSクリップボードに書き込まず、API成功・拒否時のUIを両方検証する。
    ctx.add_init_script("""Object.defineProperty(navigator,'clipboard',{configurable:true,value:{
      writeText:async text=>{window.testCopied=text;if(window.testReject)throw Error('denied')}
    }});""")
    page = ctx.new_page()
    remote, errors = [], []
    page.on("request", lambda r: remote.append(r.url) if r.url.startswith(("http:", "https:")) else None)
    page.on("pageerror", lambda error: errors.append(str(error)))
    page.goto(MOTION.as_uri())
    slides = page.locator("main > section[data-slide-id]")
    check("6枚・静的な本文と目次", slides.count() == 6 and page.locator("#cover ol a").count() == 5)
    check("初期値の表示・非操作時の演出なし", value(page, "metric-before").inner_text() == "−$1,250.50" and value(page, "metric-after").inner_text() == "+$2,450.60" and page.locator("#roll-preview").is_hidden() and page.locator("#text-preview").is_hidden())
    check("内容の禁止語なし", not any(x in page.locator("main").inner_text() for x in ("初学者", "中学生")))
    check("限定されたtransitionプロパティ", page.locator("#roll").evaluate("(e)=>getComputedStyle(e).transitionProperty") == "transform, background-color")
    page.locator("#roll").click()
    expect(page.locator("#number-status")).to_have_text("変更後 +$2,450.60")
    check("数字だけが移動、符号、通貨、区切り、小数点は静的", page.locator("#roll-preview .digit-stack").count() > 0 and page.locator("#roll-preview .literal").all_inner_texts() == ["+", "$", ",", "."])
    check("数字の装飾は読み上げ重複なし", page.locator("#roll-preview").get_attribute("aria-hidden") == "true" and page.locator("#roll-preview a,#roll-preview button").count() == 0)
    expect(page.locator("#roll-preview")).to_have_text("+$2,450.60")
    check("数字の最終結果・元の値不変", value(page, "metric-before").inner_text() == "−$1,250.50" and value(page, "metric-after").inner_text() == "+$2,450.60")
    # 再実行や設定変更の最中でも旧い値を残さない。
    page.locator("#roll").click()
    page.locator("#roll").click()
    page.emulate_media(reduced_motion="reduce")
    expect(page.locator("html")).to_have_attribute("data-reduce", "true")
    expect(page.locator("#roll-preview")).to_have_text("+$2,450.60")
    check("OS設定変更で動作中の演出を終了", page.evaluate("document.getAnimations().length") == 0)
    page.locator("#roll").click()
    check("低モーションでも確定値・桁の動きなし", page.locator("#roll-preview").inner_text() == "+$2,450.60" and page.locator("#roll-preview .digit-stack").count() == 0)
    page.locator("#motion-toggle").click()
    page.locator("#motion-toggle").click()
    check("手動設定でOSのreduceを上書きしない", page.locator("html").get_attribute("data-reduce") == "true")
    page.emulate_media(reduced_motion="no-preference")
    expect(page.locator("html")).to_have_attribute("data-reduce", "false")
    page.locator("#motion-toggle").click()
    expect(page.locator("html")).to_have_attribute("data-reduce", "true")
    check("手動の低モーショントグル", page.locator("#motion-toggle").get_attribute("aria-pressed") == "true")
    page.locator("#motion-toggle").click()
    expect(page.locator("html")).to_have_attribute("data-reduce", "false")
    # マウスの直後にprogrammatic focusを使ってもfocus-visibleにならないため、実Tabで移動する。
    for _ in range(15):
        page.keyboard.press("Tab")
        if page.locator("#layout-toggle").evaluate("(e)=>document.activeElement===e"):
            break
    check("キーボードのフォーカス輪郭", page.locator("#layout-toggle").evaluate("(e)=>getComputedStyle(e).outlineStyle!=='none'"))
    page.keyboard.press("Space")
    expect(page.locator("#layout-toggle")).to_have_attribute("aria-pressed", "true")
    check("実際の配置アニメーション起動", page.evaluate("document.getAnimations().some(a=>a.effect.target.parentElement?.id==='compare-grid')"))
    check("キーボードで配置変更・フォーカス維持", page.locator("#layout-toggle").evaluate("(e)=>document.activeElement===e") and page.locator("#compare-grid").get_attribute("class") == "grid stacked")
    page.locator("#layout-toggle").click()
    expect(page.locator("#layout-toggle")).to_have_attribute("aria-pressed", "false")
    page.wait_for_timeout(450)
    check("連続配置変更でも順序・最終位置", page.locator("#compare-grid > div h3").all_inner_texts() == ["案A（架空）", "案B（架空）"] and page.locator("#compare-grid > div").evaluate_all("(xs)=>xs.every(x=>getComputedStyle(x).transform==='none')"))
    page.locator("#copy").focus()
    page.keyboard.press("Enter")
    expect(page.locator("#copy-status")).to_have_text("コピーしました")
    check("成功時のみコピー完了通知・元の文一致・フォーカス維持", page.evaluate("window.testCopied") == "手元の資料を読む。" and page.locator("#copy").evaluate("(e)=>document.activeElement===e"))
    page.evaluate("window.testReject=true")
    page.locator("#copy").click()
    expect(page.locator("#copy-status")).to_contain_text("コピーできませんでした")
    check("拒否時に手動コピーを案内", True)
    page.locator("#text-play").click()
    expect(page.locator("#text-preview")).to_have_text("が・学ぶ・👩‍💻")
    check("書記素で分割・元の文章そのまま", page.locator("#text-preview span").all_inner_texts() == ["が", "・", "学", "ぶ", "・", "👩‍💻"] and value(page, "text-example").inner_text() == "が・学ぶ・👩‍💻")
    check("文字装飾は読み上げ・フォーカス重複なし", page.locator("#text-preview").get_attribute("aria-hidden") == "true" and page.locator("#text-preview a,#text-preview button").count() == 0)
    page.evaluate("Object.defineProperty(Intl,'Segmenter',{configurable:true,value:undefined})")
    page.locator("#text-play").click()
    check("Segmenter非対応でも全文表示", page.locator("#text-preview span").count() == 0 and page.locator("#text-preview").inner_text() == "が・学ぶ・👩‍💻")
    # ブラウザーで読み込む独立した架空のテストファイル。
    variant = tmp / "percentage.html"
    variant.write_text(RAW.decode().replace("−$1,250.50", "-09.5%").replace("+$2,450.60", "+10.2%"), encoding="utf-8")
    page.goto(variant.as_uri())
    page.locator("#roll").click()
    expect(page.locator("#roll-preview")).to_have_text("+10.2%")
    check("負号・小数点・パーセントも正確", value(page, "metric-before").inner_text() == "-09.5%" and value(page, "metric-after").inner_text() == "+10.2%")
    longer = tmp / "longer.html"
    longer.write_text(RAW.decode().replace("−$1,250.50", "-9.5%").replace("+$2,450.60", "+10.2%"), encoding="utf-8")
    page.goto(longer.as_uri())
    page.locator("#roll").click()
    check("桁数の違いは無理に補間しない", page.locator("#roll-preview .digit-stack").count() == 0 and page.locator("#roll-preview").inner_text() == "+10.2%")
    zero = tmp / "zero.html"
    zero.write_text(RAW.decode().replace("−$1,250.50", "-1.0%").replace("+$2,450.60", "+0.0%"), encoding="utf-8")
    page.goto(zero.as_uri())
    page.locator("#roll").click()
    expect(page.locator("#roll-preview")).to_have_text("+0.0%")
    check("正当なゼロ値を保持",value(page,"metric-after").inner_text()=="+0.0%")
    missing = tmp / "missing.html"
    missing.write_text(RAW.decode().replace("+$2,450.60", "未確認"), encoding="utf-8")
    page.goto(missing.as_uri())
    page.locator("#roll").click()
    check("未確認を0に置き換えない", page.locator("#roll-preview").inner_text() == "未確認")
    no_filter = tmp / "unsupported.html"
    no_filter.write_text(RAW.decode().replace("@supports (backdrop-filter: blur(12px))", "@supports (unknown-test-property: nope)"), encoding="utf-8")
    page.goto(no_filter.as_uri())
    check("非対応相当のガラス代替色と内容", page.locator(".glass").evaluate("(e)=>getComputedStyle(e).backgroundColor") == "rgb(242, 245, 240)" and value(page, "glass-body").is_visible() and page.locator(".glass").evaluate("(e)=>getComputedStyle(e).backdropFilter") == "none")
    page.goto(MOTION.as_uri())
    for width in (1280, 390, 320):
        page.set_viewport_size({"width": width, "height": 840})
        check(f"{width}pxページ全体の横はみ出しなし", page.evaluate("document.documentElement.scrollWidth<=innerWidth"))
        for _ in range(2):
            page.locator("#layout-toggle").click()
            assert page.evaluate("document.documentElement.scrollWidth<=innerWidth"), width
            page.wait_for_timeout(450)
            assert page.evaluate("document.documentElement.scrollWidth<=innerWidth"), width
        check(f"{width}px配置切替の途中と完了時の横幅",True)
        for i in range(5):
            slides.nth(i).locator("nav a").last.click()
            expect(page).to_have_url(MOTION.as_uri()+"#"+slides.nth(i+1).get_attribute("id"))
        for i in range(5,0,-1):
            slides.nth(i).locator("nav a").first.click()
            expect(page).to_have_url(MOTION.as_uri()+"#"+slides.nth(i-1).get_attribute("id"))
        check(f"{width}px前後リンク全往復", True)
    page.evaluate("document.documentElement.style.fontSize='200%'")
    check("320px・文字200%拡大で横はみ出しなし", page.evaluate("document.documentElement.scrollWidth<=innerWidth"))
    page.evaluate("document.documentElement.style.fontSize=''")
    page.set_viewport_size({"width": 1280, "height": 900})
    page.goto(MOTION.as_uri())
    for i in range(1,6):
        page.keyboard.press("ArrowRight")
        check(f"右キーで{i+1}ページ目", abs(slides.nth(i).bounding_box()["y"])<=24)
    for i in range(4,-1,-1):
        page.keyboard.press("ArrowLeft")
        check(f"左キーで{i+1}ページ目", abs(slides.nth(i).bounding_box()["y"])<=24)
    page.locator("#roll").click()
    check("PCで6ページが縦長",page.locator("main>section").evaluate_all("(xs)=>xs.every(x=>x.getBoundingClientRect().height/x.getBoundingClientRect().width>=1.38)"))
    if os.getenv("VERIFY_CAPTURE_DIR"):
        capture=Path(os.environ["VERIFY_CAPTURE_DIR"]);capture.mkdir(parents=True,exist_ok=True)
        for i in range(6):page.locator("main>section").nth(i).screenshot(path=str(capture/f"motion-1280-{i+1:02}.png"),animations="disabled")
    page.emulate_media(media="print")
    check("印刷時は操作と装飾非表示・確定値可視", page.locator("#number-controls").is_hidden() and page.locator("#roll-preview").is_hidden() and value(page, "metric-after").is_visible())
    pdf=page.pdf(prefer_css_page_size=True,print_background=True)
    check("印刷PDF生成",pdf.startswith(b"%PDF"))
    reader=PdfReader(io.BytesIO(pdf))
    check("A4縦6ページ",len(reader.pages)==6 and all(abs(float(pg.mediabox.width)-595.28)<3 and abs(float(pg.mediabox.height)-841.89)<3 for pg in reader.pages))
    if os.getenv("VERIFY_CAPTURE_DIR"):
        capture=Path(os.environ["VERIFY_CAPTURE_DIR"]);capture.mkdir(parents=True,exist_ok=True);(capture/"motion-print.pdf").write_bytes(pdf)
    page.emulate_media(media="screen")
    touch = browser.new_context(viewport={"width":390,"height":844},is_mobile=True,has_touch=True,reduced_motion="reduce")
    tp=touch.new_page()
    tp.goto(MOTION.as_uri())
    check("タッチ相当ではhoverなし",tp.evaluate("matchMedia('(hover: none)').matches"))
    tp.locator("#roll").tap()
    check("タッチで静的な結果表示",tp.locator("#roll-preview").inner_text()=="+$2,450.60")
    touch.close()
    off=browser.new_context(java_script_enabled=False,viewport={"width":390,"height":844})
    op=off.new_page()
    op.goto(MOTION.as_uri())
    check("JSなしで本文・値・出典が見える",value(op,"metric-after").is_visible() and value(op,"text-example").is_visible() and op.locator("#sources").is_visible() and op.locator("#roll").is_hidden())
    off.close()
    page.goto((ROOT/"editor.html").as_uri())
    page.locator("#open").set_input_files(str(MOTION))
    pane=page.frame_locator("#canvas")
    slot=pane.locator('[data-edit-id="metric-after"]')
    expect(slot).to_have_attribute("contenteditable","plaintext-only")
    check("編集室で元の平文を編集できる", slot.inner_text()=="+$2,450.60")
    slot.fill("+$3,450.70")
    edited=page.locator("#source").input_value()
    check("編集室で該当1行のみ変更", edited==RAW.decode().replace("+$2,450.60","+$3,450.70"))
    page.locator("#compare").click()
    check("差分に変更スライド", "更新：numbers" in page.locator("#slides-diff").inner_text())
    with page.expect_download() as d:page.locator("#save").click()
    saved=tmp/"edited.html"
    d.value.save_as(saved)
    check("別名保存と元ファイル保持", saved.read_bytes()==edited.encode() and MOTION.read_bytes()==RAW)
    page.locator("#open").set_input_files(str(saved))
    expect(slot).to_have_text("+$3,450.70")
    page.goto(saved.as_uri())
    page.locator("#roll").click()
    expect(page.locator("#roll-preview")).to_have_text("+$3,450.70")
    check("保存した変更値を通常ブラウザーの演出に反映",True)
    check("外部通信・未処理例外なし", not remote and not errors)
    print(f"{len(checks)}項目合格")
    browser.close()
