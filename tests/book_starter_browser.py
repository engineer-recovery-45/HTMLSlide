"""縦長書籍型HTMLを実ブラウザーで検査する。意味・根拠・読みやすさは撮影結果と別途照合する。

既定は見本の回帰試験。VERIFY_BOOK に教材を指定すると共通検査を再利用できる。
VERIFY_CAPTURE_DIR は各紙面のPNG、PDF、観測値JSONの保存先。
VERIFY_OLD_BOOK は旧版の観測値・初期画面比較用（合格判定には加えない）。
"""
import base64
import io
import json
import os
import re
import unicodedata
from pathlib import Path
from tempfile import TemporaryDirectory

from playwright.sync_api import expect, sync_playwright
from pypdf import PdfReader


from svg_contrast import svg_label_contrast


ROOT = Path(__file__).resolve().parents[1]
BOOK = Path(os.getenv("VERIFY_BOOK", str(ROOT / "examples/book-starter.html"))).resolve()
RAW = BOOK.read_text(encoding="utf-8")
CAPTURE = Path(os.environ["VERIFY_CAPTURE_DIR"]).resolve() if os.getenv("VERIFY_CAPTURE_DIR") else None
OLD = Path(os.environ["VERIFY_OLD_BOOK"]).resolve() if os.getenv("VERIFY_OLD_BOOK") else None
SAMPLE = not os.getenv("VERIFY_BOOK")
CHECK_FIGURE_INK = SAMPLE or BOOK == ROOT / "examples/combined-starter.html"
count = 0


def check(label, ok):
    global count
    assert ok, label
    count += 1
    print("OK", label, flush=True)


def compact(value):
    return re.sub(r"\s+", "", unicodedata.normalize("NFKC", value or "").replace("⻑", "長"))


def capture(page, filename):
    if CAPTURE:
        page.screenshot(path=str(CAPTURE / filename), animations="disabled")


def capture_section(cdp, sheet, destination):
    clip = sheet.evaluate("""e=>{const r=e.getBoundingClientRect();
        return {x:Math.floor(r.left+scrollX),y:Math.floor(r.top+scrollY),
          width:Math.ceil(r.width),height:Math.ceil(r.height),scale:1}}""")
    shot=cdp.send("Page.captureScreenshot",{"format":"png","clip":clip,"captureBeyondViewport":True,"fromSurface":True})
    destination.write_bytes(base64.b64decode(shot["data"]))


def metrics(page):
    """図数・頁数・初期位置はいずれも構造の観測値。理解度を推定しない。"""
    return page.evaluate(r"""() => {
      const root = document.querySelector('main');
      const cover = root.querySelector('section');
      const rect = e => e ? Math.round(e.getBoundingClientRect().bottom + scrollY) : null;
      const svgs = [...root.querySelectorAll('figure svg')];
      return {
        pages: root.querySelectorAll('section[data-slide-id]').length,
        figures: root.querySelectorAll('figure').length,
        svgs: svgs.length,
        svg_with_labels: svgs.filter(s=>s.querySelector('text')).length,
        svg_pages: [...root.querySelectorAll('section')].filter(s=>s.querySelector('figure svg')).length,
        first: {
          heading: rect(cover.querySelector('h1')),
          answer_or_lead: rect(cover.querySelector('.lead,.answer')),
          first_svg: rect(cover.querySelector('figure svg')),
          first_figure: rect(cover.querySelector('figure')),
          cue_or_caution: rect(cover.querySelector('.caution'))
        },
        visible_body_chars: root.innerText.replace(/\s/gu,'').length,
        viewport: {width:innerWidth,height:innerHeight}
      };
    }""")


def visual_metrics(page):
    """SVG内の実文字と紙面サイズを測る。見た目は全頁撮影で確認。"""
    return page.evaluate("""() => {
      const sections = [...document.querySelectorAll('main > section[data-slide-id]')];
      const overflows = sections.filter(s=>s.scrollWidth>s.clientWidth+2);
      const outside = [], overlaps = [], sizes = [];
      for(const svg of document.querySelectorAll('main figure svg')){
        const r=svg.getBoundingClientRect(), texts=[...svg.querySelectorAll('text')];
        for(const t of texts){
          const a=t.getBoundingClientRect(), font=parseFloat(getComputedStyle(t).fontSize),
                m=t.getScreenCTM(), px=m?font*Math.hypot(m.a,m.b):null;
          if(!a.width||!a.height || !r.width || getComputedStyle(t).visibility==='hidden')continue;
          if(px!==null)sizes.push({text:t.textContent.trim(),px:Math.round(px*10)/10});
          if(a.left<r.left-2 || a.top<r.top-2 || a.right>r.right+2 || a.bottom>r.bottom+2)
            outside.push({id:svg.closest('section').id,text:t.textContent.trim()});
        }
        for(let i=0;i<texts.length;i++){
          const a=texts[i].getBoundingClientRect();
          if(!a.width||!a.height)continue;
          for(let j=i+1;j<texts.length;j++){
            const b=texts[j].getBoundingClientRect();
            if(!b.width||!b.height)continue;
            if(Math.min(a.right,b.right)-Math.max(a.left,b.left)>4 &&
               Math.min(a.bottom,b.bottom)-Math.max(a.top,b.top)>4)
              overlaps.push({id:svg.closest('section').id,a:texts[i].textContent.trim(),b:texts[j].textContent.trim()});
          }
        }
      }
      sizes.sort((a,b)=>a.px-b.px);
      return {doc_overflow:document.documentElement.scrollWidth>innerWidth+2,
        section_overflow:overflows.map(s=>s.id),svg_text_outside:outside,
        svg_text_bbox_overlaps:overlaps,svg_font_min:sizes[0]||null,
        svg_labels_below_12px:sizes.filter(s=>s.px<12).length};
    }""")


with TemporaryDirectory() as work, sync_playwright() as p:
    options = {"headless": True}
    if os.getenv("CHROMIUM_BIN"):
        options["executable_path"] = os.environ["CHROMIUM_BIN"]
    browser = p.chromium.launch(**options)
    print("Chromium", browser.version, flush=True)
    if CAPTURE:
        CAPTURE.mkdir(parents=True, exist_ok=True)
    ctx = browser.new_context(accept_downloads=True, viewport={"width":1280, "height":900})
    page = ctx.new_page()
    cdp = ctx.new_cdp_session(page)
    errors, remote = [], []
    page.on("pageerror", lambda err: errors.append(str(err)))
    page.on("request", lambda req: remote.append(req.url) if req.url.startswith(("https:", "http:")) else None)
    page.goto(BOOK.as_uri())
    page.locator("main").wait_for()
    sheets = page.locator("main > section[data-slide-id]")
    ids = sheets.evaluate_all("(xs)=>xs.map(e=>e.id===e.dataset.slideId?e.id:null)")
    n = len(ids)
    check("安定ページIDの一意性と順序", n>0 and None not in ids and len(set(ids))==n)
    check("全ページに見出し", sheets.evaluate_all("(xs)=>xs.every(x=>x.querySelector('h1,h2'))"))
    check("PCで縦長1列", sheets.evaluate_all("(xs)=>xs.every(x=>x.getBoundingClientRect().height/x.getBoundingClientRect().width>1)"))
    if SAMPLE:
        check("見本：独立した25ページと必要な節", n==25 and
              all(x in ids for x in ("cover","waves","worked-time","record","practice","transfer-time","methods","terms","sources","sources-world")))
        check("見本：全ページ番号", [compact(s) for s in sheets.locator(".running span:last-child").all_inner_texts()]==[f"{i}/{n}" for i in range(1,n+1)])
    check("全図に図注", page.locator("main figure").evaluate_all("(xs)=>xs.every(f=>f.querySelector('figcaption'))"))
    if SAMPLE:
        check("見本：読書案内以外の全図に出典へのリンク", page.locator("main figure").evaluate_all("(xs)=>xs.every(f=>f.closest('section').id==='map'||f.querySelector('figcaption a[href^=\"#src-\"]'))"))
    check("説明図に識別名・説明・実文字", page.locator("main figure svg").evaluate_all(
      "(xs)=>xs.length>0&&xs.every(s=>s.getAttribute('role')==='img'&&s.querySelector('title')&&s.querySelector('desc')&&s.querySelector('text'))"))
    if SAMPLE:
        check("見本：実文字を持つSVG22点", page.locator("main figure svg").count()==22)
        check("見本：6秒を扱う実記録と問い", "6" in page.locator("#record").inner_text() and
              "受信" in page.locator("#practice").inner_text())
        # 出典6（気象庁）の二つの表から独立に転記した対応。値だけ一致しても別の行なら不合格。
        record = page.locator("#fig-record svg")
        rows = record.locator("text").evaluate_all("""xs => {
          const rows = new Map();
          for (const t of xs){const y = t.getAttribute('y');
            if(!rows.has(y)) rows.set(y,[]); rows.get(y).push(t.textContent);}
          return [...rows.values()].filter(r=>r.length===2);
        }""")
        check("図10：各時刻が原表の地震・速報の種類と同じ行にある",
              rows == [["9.5秒","M5.9の地震が発生"],["10.0秒","地震波を検知"],
                       ["16.0秒","最初の警報を提供"],["22.5秒","M7.6の地震が発生"]])
        note = page.locator("#record .end").inner_text()
        check("図10：地図の計算基準と発生時刻の暫定値・抜粋を示す",
              "基準" in note and "9.5秒に発生したM5.9" in note and
              "暫定値" in page.locator("#fig-record figcaption").inner_text() and
              "2件を抜粋" in page.locator("#fig-record figcaption").inner_text())
    if SAMPLE:
        # 例題では数値を手順で結ぶ。別条件では異なる結論と受信・揺れの順を再現する。
        worked=page.locator("#worked-time")
        transfer=page.locator("#transfer-time")
        check("例題の3手順と実例から区別された数値",worked.locator(".worked-steps li").count()==3 and "14－9＝5秒" in worked.inner_text() and "架空" in worked.inner_text())
        check("別条件の町Bと町Cは異なる結論",all(x in transfer.inner_text() for x in ("町Bは8秒に揺れ","9秒に受信","12－9＝3秒","架空")))
        check("例題→実記録→練習の学習順にリンク",ids.index("worked-time")<ids.index("record")<ids.index("transfer-time") and all("#"+x in page.locator("#contents a").evaluate_all("(as)=>as.map(a=>a.getAttribute('href'))") for x in ("worked-time","record","transfer-time")))
        # SVGの形と位置が実際の架空時刻に対応するか。文字だけ正しくても不可。
        def practice_time_labels():
            timeline = page.locator("#fig-worked-time svg")
            marks = timeline.evaluate("""svg=>{
                const circle=svg.querySelector('circle');
                const receive=svg.querySelector('rect[width="10"]');
                const shake=svg.querySelector('path[fill="#913823"]');
                return [+circle.getAttribute('cx'),
                        +receive.getAttribute('x') + +receive.getAttribute('width')/2,
                        +shake.getAttribute('d').match(/^M([0-9.]+)/)[1]];
            }""")
            expected=[24+(300-24)*sec/14 for sec in (7,9,14)]
            return all(abs(a-b)<0.15 for a,b in zip(marks,expected))
        check("例題：発表7・受信9・揺れ14が図の同一軸の位置と一致",practice_time_labels())
        timeline=page.locator("#fig-worked-time svg")
        receive=timeline.locator('rect[width="10"]')
        orig=receive.get_attribute("x")
        receive.evaluate("e=>e.setAttribute('x','140')")
        check("反例：文字を変えず受信の記号だけ早い位置へ移すと検出",not practice_time_labels())
        receive.evaluate("(e,x)=>e.setAttribute('x',x)",orig)
        check("例題の記号を戻すと再び合格",practice_time_labels())
        def exercise_order():
            return page.locator("#fig-transfer-time svg").evaluate("""svg=>{
                const squares=[...svg.querySelectorAll('rect[width="10"]')].map(e=>+e.getAttribute('x')+5);
                const diamonds=[...svg.querySelectorAll('path[fill="#913823"]')].map(e=>+e.getAttribute('d').match(/^M([0-9.]+)/)[1]);
                return squares.length===2&&diamonds.length===2&&
                    Math.abs(squares[0]-244)<.1&&Math.abs(squares[1]-244)<.1&&
                    Math.abs(diamonds[0]-(58+248*8/12))<.1&&Math.abs(diamonds[1]-306)<.1&&
                    diamonds[0]<squares[0]&&diamonds[1]>squares[1];
            }""")
        check("練習：町Bでは揺れが先、町Cでは受信が先という異なる順序を図の実位置で確認",exercise_order())
        first_shake=page.locator("#fig-transfer-time svg path[fill='#913823']").first
        orig=first_shake.get_attribute("d")
        first_shake.evaluate("e=>e.setAttribute('d','M260 59l7 7 -7 7 -7 -7z')")
        check("反例：町Bの揺れの位置だけ後ろにずらすと検出",not exercise_order())
        first_shake.evaluate("(e,d)=>e.setAttribute('d',d)",orig)
        check("練習の位置を戻して再確認",exercise_order())
    check("語句一覧と出典・禁止語なし", "語句一覧" in page.locator("main").inner_text() and
          "出典" in page.locator("main").inner_text() and
          not any(s in page.locator("main").inner_text() for s in ("初学者","中学生")))
    fields = page.locator("[data-edit-id]")
    pattern = re.compile(r'<(h[1-6]|p|li) data-edit-id="[A-Za-z][A-Za-z0-9_-]{0,63}">[^<\r\n]+</\1>')
    check("編集対象の一意なIDと一行仕様", fields.count()>0 and
          sum(bool(pattern.fullmatch(line.strip())) for line in RAW.splitlines())==fields.count()
          and len(set(fields.evaluate_all("(xs)=>xs.map(e=>e.dataset.editId)")))==fields.count())
    check("全内部リンクが実在",page.locator('a[href^="#"]').evaluate_all("(xs)=>xs.every(a=>document.getElementById(a.hash.slice(1)))"))
    check("外部実行依存なし", not page.locator("script[src],link[rel=stylesheet],iframe[src],img[src^='http']").count())
    toc = page.locator("#contents a[href^='#']")
    targets = toc.evaluate_all("(as)=>as.map(a=>a.getAttribute('href'))")
    check("目次がある", bool(targets))
    for target in targets:
        page.goto(BOOK.as_uri()+"#contents")
        page.locator(f'#contents a[href="{target}"]').first.click()
        check("目次 "+target, page.url.endswith(target))
    report={}
    for width,height in ((1280,900),(390,844),(320,740)):
        page.set_viewport_size({"width":width,"height":height})
        page.goto(BOOK.as_uri())
        m=visual_metrics(page); report[str(width)]=m
        print("画面観測",width,json.dumps(m,ensure_ascii=False),flush=True)
        check(f"{width}px紙面横溢れなし", not m["doc_overflow"] and not m["section_overflow"])
        if SAMPLE:
            pair = page.locator("#transfer .paired-reading > div").evaluate_all("(xs)=>xs.map(e=>{const r=e.getBoundingClientRect();return {top:r.top,left:r.left,bottom:r.bottom}})")
            steps = page.locator("#transfer .reading-steps > li").evaluate_all("(xs)=>xs.map(e=>{const r=e.getBoundingClientRect();return {top:r.top,left:r.left,bottom:r.bottom}})")
            if width >= 1280:
                check("対照と手順をPCで横に並べる", len(pair)==2 and len(steps)==3 and abs(pair[0]["top"]-pair[1]["top"])<2 and all(abs(s["top"]-steps[0]["top"])<2 for s in steps))
            else:
                check(f"{width}px対照と手順を読む順に縦積み",len(pair)==2 and len(steps)==3 and pair[0]["bottom"]<=pair[1]["top"]+2 and all(steps[i]["bottom"]<=steps[i+1]["top"]+2 for i in range(2)))

        capture(page,f"new-first-{width}.png")
        if CAPTURE:
            for i in range(n):
                capture_section(cdp,sheets.nth(i),CAPTURE/f"new-{width}-{i+1:02}.png")
        for i,sid in enumerate(ids[1:]):
            expected=f"#{sid}"
            link=sheets.nth(i).locator(f'.pager a[href="{expected}"]')
            check(f"{width}px次頁リンク {sid}",link.count()>0)
            link.first.click()
            expect(page).to_have_url(BOOK.as_uri()+expected)
        for i in range(n-1,0,-1):
            expected=f"#{ids[i-1]}"
            link=sheets.nth(i).locator(f'.pager a[href="{expected}"]')
            check(f"{width}px前頁リンク {ids[i-1]}",link.count()>0)
            link.first.click()
            expect(page).to_have_url(BOOK.as_uri()+expected)
    page.goto(BOOK.as_uri())
    report["new"]=metrics(page)
    page.evaluate("document.documentElement.style.fontSize='200%'")
    m=visual_metrics(page);report["320-200pct"]=m
    print("画面観測 320px文字200%",json.dumps(m,ensure_ascii=False),flush=True)
    check("320px・文字200%で紙面切れなし",not m["doc_overflow"] and not m["section_overflow"])
    if SAMPLE:
        check("拡大時も対照の読み順が保持される",page.locator("#transfer .paired-reading > div").evaluate_all("(xs)=>xs.length===2&&xs[0].getBoundingClientRect().bottom<=xs[1].getBoundingClientRect().top+2"))

    if CAPTURE:
        for i in range(n):
            capture_section(cdp,sheets.nth(i),CAPTURE/f"new-320-200pct-{i+1:02}.png")
    page.goto(BOOK.as_uri())
    if CAPTURE:
        (CAPTURE/"metrics-layout.json").write_text(json.dumps(report,ensure_ascii=False,indent=2))
    check("4画面条件でSVGラベルは図内",not any(report[k]["svg_text_outside"] for k in ("1280","390","320","320-200pct")))
    if SAMPLE:
        check("見本：4画面条件でSVGラベル同士の矩形衝突なし",not any(report[k]["svg_text_bbox_overlaps"] for k in ("1280","390","320","320-200pct")))
        check("見本：4画面条件でSVGラベルの実表示12px以上",not any(report[k]["svg_labels_below_12px"] for k in ("1280","390","320","320-200pct")))
    if OLD:
        page.goto(OLD.as_uri())
        report["old"]=metrics(page)
        capture(page,"old-first-320.png")
        page.goto(BOOK.as_uri())
    page.set_viewport_size({"width":1280,"height":900})
    for i,sid in enumerate(ids[1:],1):
        page.keyboard.press("ArrowRight")
        check("右キー "+sid,abs(sheets.nth(i).bounding_box()["y"])<35)
    for i in range(n-2,-1,-1):
        page.keyboard.press("ArrowLeft")
        check("左キー "+ids[i],abs(sheets.nth(i).bounding_box()["y"])<35)
    zoom = page.locator("figure details summary").first
    if zoom.count():
        page.set_viewport_size({"width":320,"height":740})
        zoom.scroll_into_view_if_needed()
        zoom.focus()
        zoom.press("Enter")
        check("図の拡大をEnterで開く",zoom.evaluate("(e)=>e.parentElement.open"))
        diagram=page.locator("figure .diagram").first
        diagram.focus()
        start=diagram.evaluate("(e)=>e.scrollLeft")
        y=page.evaluate("scrollY")
        diagram.press("ArrowRight")
        page.wait_for_timeout(200)
        check("拡大図の右キーは横移動し次の紙面に飛ばない",
              diagram.evaluate("(e)=>e.scrollLeft")>start and abs(page.evaluate("scrollY")-y)<3)
        zoom.press("Space")
        check("図の拡大をSpaceで閉じる",not zoom.evaluate("(e)=>e.parentElement.open"))
    page.set_viewport_size({"width":1280,"height":900})
    page.goto(BOOK.as_uri())
    if CHECK_FIGURE_INK:
        check("見本：SVG代替名と説明の参照が同じ図の識別子を指す",page.locator("main figure svg").evaluate_all("(xs)=>xs.every(s=>{const ids=(s.getAttribute('aria-labelledby')||'').split(/\\s+/).filter(Boolean), title=s.querySelector('title'), desc=s.querySelector('desc');return ids.includes(title.id)&&ids.includes(desc.id)&&title.id&&desc.id&&title.textContent.trim()&&desc.textContent.trim()&&ids.every(id=>s.contains(document.getElementById(id)));})"))
        report["svg_label_color_normal"]=svg_label_contrast(page)
        print("SVG実文字色の観測・通常",json.dumps(report["svg_label_color_normal"],ensure_ascii=False),flush=True)
        page.goto(BOOK.as_uri())
    page.emulate_media(forced_colors="active",reduced_motion="reduce")
    check("強制色・低モーションでも見出し",sheets.nth(0).locator("h1").is_visible() and
          page.evaluate("matchMedia('(prefers-reduced-motion:reduce)').matches"))
    if CHECK_FIGURE_INK:
        report["svg_label_color_forced"]=svg_label_contrast(page)
        print("SVG実文字色の観測・強制色",json.dumps(report["svg_label_color_forced"],ensure_ascii=False),flush=True)
        for key in ("svg_label_color_normal","svg_label_color_forced"):
            c=report[key]
            check("見本："+key+" 実文字色4.5:1検査",c["labels_measured"]>0 and not c["low"] and not c["unmeasured"])
    page.goto(BOOK.as_uri())
    page.emulate_media(forced_colors="none",reduced_motion="no-preference",media="print")
    if SAMPLE:
        # 印刷のページ余白に画面専用の灰色面が残る退行を防ぐ。実PDFの余白も目視確認する。
        outer_bg = page.evaluate("( )=>[document.documentElement,document.body,document.querySelector('main')].map(e=>getComputedStyle(e).backgroundColor)")
        check("見本：印刷の外側・余白は白または透明",all(c in ("rgb(255, 255, 255)","rgba(0, 0, 0, 0)") for c in outer_bg))
    pdf=page.pdf(prefer_css_page_size=True,print_background=True)
    if CAPTURE:
        (CAPTURE/"new-print.pdf").write_bytes(pdf)
    reader=PdfReader(io.BytesIO(pdf))
    report["pdf_pages"]=len(reader.pages)
    check("実PDFは全ページA4縦",len(reader.pages)==n and
          all(abs(float(x.mediabox.width)-595.28)<3 and abs(float(x.mediabox.height)-841.89)<3 for x in reader.pages))
    for i,pdfpage in enumerate(reader.pages):
        text=compact(pdfpage.extract_text())
        title=compact(sheets.nth(i).locator("h1,h2").first.inner_text())
        check(f"実PDF {i+1}頁の見出し",title in text)
        if SAMPLE and ids[i]=="transfer":
            for edit_id in ("transfer-risk-title","transfer-correction-title","transfer-step-1","transfer-step-2","transfer-step-3","transfer-end"):
                line=compact(sheets.nth(i).locator(f'[data-edit-id="{edit_id}"]').inner_text())
                check("A4に判断の対照と手順が残る "+edit_id,line in text)
    offline=browser.new_context(java_script_enabled=False,has_touch=True,is_mobile=True,viewport={"width":320,"height":740})
    off=offline.new_page()
    off.goto(BOOK.as_uri()+"#contents")
    off.locator(f'#contents a[href="{targets[-1]}"]').first.tap()
    check("JSなしのタッチで目次リンク",off.url.endswith(targets[-1]))
    check("JSなしでも全頁とSVGが残る",off.locator("main > section[data-slide-id]").count()==n)
    offline.close()
    page.emulate_media(media="screen")
    page.goto(BOOK.as_uri())
    svgs=page.locator("main figure svg")
    original_diagrams=svgs.evaluate_all("(xs)=>xs.map(s=>({text:[...s.querySelectorAll('text')].map(t=>t.textContent),shapes:[...s.querySelectorAll('path,line,polygon,polyline,circle,rect')].map(t=>[...t.attributes].map(a=>[a.name,a.value]))}))")
    page.goto((ROOT/"editor.html").as_uri())
    page.locator("#open").set_input_files(str(BOOK))
    pane=page.frame_locator("#canvas")
    slot=pane.locator('[data-edit-id="record-end"]') if SAMPLE else pane.locator("[data-edit-id]").first
    expect(slot).to_have_attribute("contenteditable","plaintext-only")
    editor_diagrams=pane.locator("main figure svg").evaluate_all("(xs)=>xs.map(s=>({text:[...s.querySelectorAll('text')].map(t=>t.textContent),shapes:[...s.querySelectorAll('path,line,polygon,polyline,circle,rect')].map(t=>[...t.attributes].map(a=>[a.name,a.value]))}))")
    check("編集室でSVGの実文字・図形・矢印保持",original_diagrams==editor_diagrams)
    old=slot.inner_text()
    updated=old+"（確認用追記）"
    slot.fill(updated)
    revised=page.locator("#source").input_value()
    check("編集で物理1行だけ変わる", revised.count("\n")==RAW.count("\n") and sum(a!=b for a,b in zip(revised.splitlines(),RAW.splitlines()))==1)
    page.locator("#compare").click()
    check("行差分と安定ページID差分","削除 1行、追加 1行" in page.locator("#diff-status").inner_text() and
          "更新：" in page.locator("#slides-diff").inner_text())
    with page.expect_download() as d:
        page.locator("#save").click()
    saved=Path(work)/"book-edited.html"
    d.value.save_as(saved)
    check("別名保存と原本不変",saved.read_text(encoding="utf-8")==revised and BOOK.read_text(encoding="utf-8")==RAW)
    page.locator("#open").set_input_files(str(saved))
    expect(slot).to_have_text(updated)
    check("再読込で編集内容確認",True)
    check("外部通信・未処理例外なし",not remote and not errors)
    report["checks_passed"]=count
    if CAPTURE:
        (CAPTURE/"metrics.json").write_text(json.dumps(report,ensure_ascii=False,indent=2))
    print("観測値",json.dumps(report,ensure_ascii=False),flush=True)
    print(f"{count}項目合格",flush=True)
    browser.close()
