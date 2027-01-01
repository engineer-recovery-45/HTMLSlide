"""両方の見本で色の役割・紙面の順序・表示されたコントラストを検査する。
対象の読み取り課題の前後関係を検査するのであり、視線、理解、記憶の測定ではない。
CHROMIUM_BIN、VERIFY_CAPTURE_DIR、VERIFY_OLD_BOOK、VERIFY_OLD_KEY は任意。
"""
from pathlib import Path
import os
import re
import json
import unicodedata
from io import BytesIO
from playwright.sync_api import sync_playwright
from pypdf import PdfReader
from svg_contrast import svg_label_contrast

ROOT = Path(__file__).resolve().parents[1]
BOOK = ROOT / "examples/book-starter.html"
KEY = ROOT / "examples/keyword-starter.html"
CAP = Path(os.environ["VERIFY_CAPTURE_DIR"]) if os.getenv("VERIFY_CAPTURE_DIR") else None
ROLES = ("paper", "desk", "ink", "muted", "guide", "rule", "fine",
         "signal", "signal-wash", "caution", "caution-wash", "plate",
         "figure-paper", "body-font", "heading-font")
count = 0


def check(name, result):
    global count
    assert result, name
    count += 1
    print("OK", name, flush=True)


def tokens(page):
    return page.evaluate("(names)=>Object.fromEntries(names.map(n=>[n,getComputedStyle(document.documentElement).getPropertyValue('--'+n).trim()]))", ROLES)


def contrast(page):
    # 最も近い不透明な背景を使う。今回の見本は不透明な紙面と平坦な色面のみ。
    # 半透明・画像・グラデーションの背景やSVG文字はこの検査で保証しない。
    return page.evaluate(r"""()=>{
      const parse=s=>{const m=s.match(/^rgba?\(([^)]+)\)$/);return m?m[1].split(',').map(Number):null};
      const lum=a=>a.slice(0,3).reduce((v,x,i)=>{let r=x/255;
        return v+[.2126,.7152,.0722][i]*(r<=.04045?r/12.92:((r+.055)/1.055)**2.4)},0);
      const entries=[...document.querySelectorAll('main :is(h1,h2,h3,p,li,figcaption,dt,dd,a,.running span,.runhead span,.runfoot span,.title-number,.term-en,.refs,.bibliography small)')];
      let min=Infinity, measured=0, errors=[];
      for(const e of entries){
        if(!e.textContent.trim()||!e.getBoundingClientRect().height)continue;
        const c=getComputedStyle(e),fg=parse(c.color);let bg=null, valid=true;
        for(let a=e;a;a=a.parentElement){
          const st=getComputedStyle(a),r=parse(st.backgroundColor);
          if(st.backgroundImage!=='none'||parseFloat(st.opacity)!==1){valid=false;break}
          if(r&&(r.length===3||r[3]===1)){bg=r;break}
          if(r&&r[3]!==0){valid=false;break}
        }
        if(!fg||!bg||!valid||fg.length>3&&fg[3]!==1){errors.push([e.textContent.slice(0,35),'背景未評価']);continue}
        const ratio=(Math.max(lum(fg),lum(bg))+.05)/(Math.min(lum(fg),lum(bg))+.05);
        min=Math.min(min,ratio);measured++;
        if(ratio<4.5)errors.push([e.textContent.slice(0,35),ratio]);
      }
      return {measured,min,errors};
    }""")


def role_color(page, selector, label):
    return page.locator(selector).get_by_text(label, exact=True).evaluate("e=>getComputedStyle(e).fill")


def rgba(hexvalue):
    return "rgb(%s)" % ", ".join(str(int(hexvalue[i:i+2],16)) for i in (1,3,5))


def role_errors(page, mode, palette):
    # 色を判断の唯一の手掛かりにしない。ここでは同じ対象が両見本で
    # 逆の色にならないことを定義済みの実文字ラベルで検査する。
    expected = (
        ("#fig-cover svg","知らせは観測してから送る","signal"),
        ("#fig-cover svg","強い揺れは地面を伝わる","caution"),
        ("#fig-record svg","地震波を検知","signal"),
        ("#fig-record svg","最初の警報を提供","signal"),
        ("#fig-transfer svg","能登","ink"),
        ("#fig-transfer svg","米国","ink"),
        ("#fig-signals svg","各地の揺れを予測","signal"),
        ("#fig-signals svg","その場所で測った値ではない","caution"),
        ("#fig-threshold svg","① 警報を出すか","signal"),
        ("#fig-threshold svg","② どの地域に知らせるか","signal"),
        ("#fig-methods svg","震源を推定する方法","signal"),
        ("#fig-methods svg","PLUM法","signal"),
        ("#fig-california svg","最初の発信　15.1秒","signal"),
        ("#fig-california svg","最初の端末で受信　15.8秒","signal"),
    ) if mode=="book" else (
        ("figure svg","観測情報を伝える経路","signal"),
        ("figure svg","強い揺れ","caution"),
    )
    return [(label,role) for sel,label,role in expected if role_color(page,sel,label)!=rgba(palette[role])]


def before(page, a, b):
    return page.evaluate("""([a,b])=>{
      const x=document.querySelector(a),y=document.querySelector(b);
      return !!x&&!!y&&x.getBoundingClientRect().height>0&&y.getBoundingClientRect().height>0&&
        !!(x.compareDocumentPosition(y)&Node.DOCUMENT_POSITION_FOLLOWING)&&
        x.getBoundingClientRect().bottom<=y.getBoundingClientRect().top+2;
    }""",[a,b])


def reading_errors(page, mode):
    pairs = (
      ("#cover .lead","#cover .condition-line"),
      ("#cover .condition-line","#fig-cover"),
      ("#transfer .answer-line","#transfer .lead"),
      ("#transfer .lead","#fig-transfer"),
      ("#fig-transfer","#transfer .paired-reading"),
      ("#transfer .paired-reading","#transfer .reading-steps"),
      ("#worked-time .lead","#fig-worked-time"),
      ("#fig-worked-time","#worked-time .worked-reading"),
      ("#transfer-time .lead","#fig-transfer-time"),
      ("#fig-transfer-time","#transfer-time .worked-reading"),
    ) if mode=="book" else (
      (".title-block","figure"),("figure",".compare"),(".compare",".actions"),
      (".actions",".sources"),
    )
    return [(a,b) for a,b in pairs if not before(page,a,b)]


def capture_sections(page, folder, prefix):
    if not folder:
        return
    folder.mkdir(parents=True,exist_ok=True)
    for s in page.locator("main > section").all():
        name=s.get_attribute("id")
        s.screenshot(path=str(folder/f"{prefix}-{name}.png"),animations="disabled")


def compact(text):
    return re.sub(r"\s+","",unicodedata.normalize("NFKC",text or ""))


with sync_playwright() as p:
    opts={"executable_path":os.environ["CHROMIUM_BIN"]} if os.getenv("CHROMIUM_BIN") else {}
    browser=p.chromium.launch(headless=True,**opts)
    page=browser.new_page(viewport={"width":1280,"height":900})
    report={}
    page.goto(BOOK.as_uri())
    palette=tokens(page)
    check("共通の役割トークンをすべて定義",all(palette.values()))
    book_bg=page.locator("main>section").first.evaluate("e=>getComputedStyle(e).backgroundColor")
    book_font=page.locator("body").evaluate("e=>getComputedStyle(e).fontFamily")
    page.goto(KEY.as_uri())
    check("両見本で役割の色・書体トークンが一致",tokens(page)==palette)
    check("両紙面の実背景と本文書体が一致",page.locator("main>section").first.evaluate("e=>getComputedStyle(e).backgroundColor")==book_bg and page.locator("body").evaluate("e=>getComputedStyle(e).fontFamily")==book_font)
    for mode,path in (("book",BOOK),("keyword",KEY)):
        page.goto(path.as_uri())
        for width,height,scale in ((1280,900,100),(390,844,100),(320,740,100),(320,740,200)):
            page.set_viewport_size({"width":width,"height":height});page.goto(path.as_uri())
            page.evaluate("(n)=>document.documentElement.style.fontSize=n+'%'",scale)
            check(f"{mode} {width}/{scale} 意味のまとまりを読む順に配置",not reading_errors(page,mode))
            check(f"{mode} {width}/{scale} 図の意味と共通色が一致",not role_errors(page,mode,palette))
            if mode=="book":
                condition=page.locator("#cover .condition-line").bounding_box()
                report[f"cover-{width}-{scale}"]={"condition_bottom":condition["y"]+condition["height"]}
                if scale==100:
                    check(f"{width}pxの表紙初期画面で例外条件の全文が読める",condition["y"]+condition["height"]<=height)
            if scale==100 and width in (1280,390):
                capture_sections(page,CAP,f"new-{mode}-{width}")
        page.set_viewport_size({"width":1280,"height":900});page.goto(path.as_uri())
        for forced in ("none","active"):
            page.emulate_media(forced_colors=forced)
            stats=contrast(page);report[f"{mode}-{forced}"]=stats
            check(f"{mode} {forced} 本文・見出し・出典の不透明な実背景との対比4.5:1以上",stats["measured"]>0 and not stats["errors"])
            if mode=="keyword":
                svg=svg_label_contrast(page);report[f"{mode}-svg-{forced}"]=svg
                check(f"{mode} {forced} SVG実文字色が背景に対して4.5:1以上",svg["labels_measured"]>0 and not svg["low"] and not svg["unmeasured"])
        page.emulate_media(forced_colors="none")
        # 紙面や書体が章ごとに変わらず、色名なしでも位置の名称が読める。
        check(f"{mode} 全紙面で同じ背景",page.locator("main > section").evaluate_all("(xs)=>new Set(xs.map(e=>getComputedStyle(e).backgroundColor)).size===1"))
        main_heads="main>section>h1,main>section>h2" if mode=="book" else ".title-block h1"
        check(f"{mode} 主見出しの書体と色を統一",page.locator(main_heads).evaluate_all("(xs)=>xs.length>0&&new Set(xs.map(e=>getComputedStyle(e).fontFamily+'|'+getComputedStyle(e).color)).size===1"))
        if mode=="book":
            pdf=PdfReader(BytesIO(page.pdf(prefer_css_page_size=True,print_background=True)))
            check("表紙と比較頁の重要な全文を実PDFに保持",len(pdf.pages)==25 and
                  compact(page.locator('[data-edit-id="cover-condition"]').inner_text()) in compact(pdf.pages[0].extract_text())
                  and compact(page.locator('[data-edit-id="transfer-answer"]').inner_text()) in compact(pdf.pages[19].extract_text()))
    # 故意の改変で、意図的に解決した不具合の検査が有効かを確かめる。
    page.goto(KEY.as_uri())
    label=page.locator("figure svg").get_by_text("観測情報を伝える経路",exact=True)
    label.evaluate("(e,c)=>e.setAttribute('fill',c)",palette["caution"])
    check("反例：別見本の同じ情報経路を例外色にすると検出",bool(role_errors(page,"keyword",palette)))
    page.goto(BOOK.as_uri())
    page.locator("#cover .condition-line").evaluate("e=>e.hidden=true")
    check("反例：成立条件を画面から消すと検出",bool(reading_errors(page,"book")))
    page.goto(BOOK.as_uri())
    page.locator("#fig-transfer").evaluate("e=>e.after(document.querySelector('#transfer .answer-line'))")
    check("反例：比較の答えを図の後へ追いやると検出",bool(reading_errors(page,"book")))
    page.goto(BOOK.as_uri())
    page.locator("#fig-worked-time").evaluate("e=>e.after(document.querySelector('#worked-time .lead'))")
    check("反例：例題の対象・条件説明を図の後ろに移すと検出",bool(reading_errors(page,"book")))
    page.goto(BOOK.as_uri())
    page.locator("#cover h1").evaluate("(e,c)=>e.style.color=c",palette["paper"])
    check("反例：見出しを紙色にして判別不能にすると検出",bool(contrast(page)["errors"]))
    for mode,env in (("book","VERIFY_OLD_BOOK"),("keyword","VERIFY_OLD_KEY")):
        if os.getenv(env):
            for width,height in ((1280,900),(390,844)):
                page.set_viewport_size({"width":width,"height":height})
                page.goto(Path(os.environ[env]).resolve().as_uri())
                capture_sections(page,CAP,f"old-{mode}-{width}")
    if CAP:
        (CAP/"visual-design.json").write_text(json.dumps(report,ensure_ascii=False,indent=2))
    print("観測",json.dumps(report,ensure_ascii=False),flush=True)
    print(f"{count}項目合格",flush=True)
    browser.close()
