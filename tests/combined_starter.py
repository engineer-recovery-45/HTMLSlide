"""組合せ見本の学習順・値・誤答条件の回帰検査。一般教材の理解度は測らない。"""
from pathlib import Path
import re
import xml.etree.ElementTree as ET
from book_copy import Book

FILE = Path(__file__).resolve().parents[1] / "examples/combined-starter.html"

def assess(raw):
    book = Book(raw)
    pages = {p["id"]: p for p in book.pages}
    def contents(key):
        return " ".join(e["text"] for e in pages[key]["entries"])
    issues = []
    if list(pages) != ["cover", "mechanism", "worked", "keyword", "transfer", "terms"]:
        issues.append("学習順")
    for id, words in (
        ("cover", ("地震波の検知から最初の警報の提供まで", "自分が何秒前に知らせを受けたかとは限りません")),
        ("mechanism", ("地震計", "観測データ", "震源に近い場所では揺れの方が早い場合")),
        ("worked", ("16時10分10.0秒", "16時10分16.0秒", "16.0 − 10.0 = 6.0秒")),
        ("keyword", ("誤った読み方", "同じ場所に揺れが到達した時刻")),
        ("transfer", ("架空条件", "町Aは8秒に受信して13秒に揺れ", "町Bは7秒に揺れて8秒に受信", "13 − 8 = 5秒", "町Bは揺れの方が先")),
        ("terms", ("語句一覧", "出典")),
    ):
        if id not in pages or not all(word in contents(id) for word in words):
            issues.append(id)
    if not all(x in raw for x in ('href="#src-record"', 'href="#src-mechanism"', 'href="#src-action"')):
        issues.append("出典")
    if not re.search(r'id="keyword"[^>]+class="keyword-sheet"', raw):
        issues.append("紙面の切替")
    # 表示本文に正解があるだけでは検出できない、図の別経路での誤読を調べる。
    svgs = [ET.fromstring(fragment) for fragment in re.findall(r"<svg\b.*?</svg>", raw, re.S)]
    descs = {svg.find("desc").get("id"): svg.findtext("desc") for svg in svgs}
    desc = descs.get("worked-fig-desc", "")
    operands = re.search(r"提供した16時10分([0-9.]+)秒から、地震波を検知した16時10分([0-9.]+)秒を引くと([0-9.]+)秒", desc)
    if not operands or tuple(map(float, operands.groups())) != (16, 10, 6):
        issues.append("代替説明の引き算")
    key = next((svg for svg in svgs if svg.find("desc").get("id") == "key-fig-desc"), None)
    if key is None or not any("家庭では揺れが先の場合もある" == e.text for e in key.findall("text")) or "揺れの到達が先のこともある" not in descs.get("key-fig-desc", ""):
        issues.append("家庭での順序")
    exercise = next((svg for svg in svgs if svg.find("desc").get("id") == "transfer-fig-desc"), None)
    aligned = False
    if exercise is not None:
        ticks = {int(t.text): float(t.get("x")) for t in exercise.findall("text") if (t.text or "").isdigit()}
        received = sorted((float(e.get("cy")), float(e.get("cx"))) for e in exercise.findall("circle"))
        quake = sorted((float(e.get("y")) + float(e.get("height")) / 2,
                        float(e.get("x")) + float(e.get("width")) / 2) for e in exercise.findall("rect"))
        if set(ticks) == set(range(7, 14)) and len(received) == len(quake) == 2:
            step = ticks[8] - ticks[7]
            aligned = (step > 0 and all(ticks[k] - ticks[k-1] == step for k in range(8,14))
                       and received[0][0] == quake[0][0] < received[1][0] == quake[1][0]
                       and [x for _, x in received] == [ticks[8], ticks[8]]
                       and [x for _, x in quake] == [ticks[13], ticks[7]])
    if not aligned:
        issues.append("町をまたぐ共通目盛")
    captions = re.findall(r"<figcaption>(.*?)</figcaption>", raw, re.S)
    if len(captions) != 5 or any(f"<b>図{i}</b>" not in c for i,c in enumerate(captions,1)):
        issues.append("図注の識別")
    if len(captions) != 5 or not all(w in captions[4] for w in ("架空", "5秒後", "1秒前", "架空の時刻の出典ではありません")):
        issues.append("図注の順序と根拠")
    return issues

raw = FILE.read_text(encoding="utf-8")
assert assess(raw) == [], assess(raw)
for old, new, expected in (
    ("16時10分10.0秒", "16時10分16.0秒", "worked"),
    ("13 − 8 = 5秒", "13 − 8 = 6秒", "transfer"),
    ("町Bは揺れの方が先", "町Bも受信の方が先", "transfer"),
    ("提供した16時10分16.0秒から、地震波を検知した16時10分10.0秒", "提供した16時10分10.0秒から、地震波を検知した16時10分16.0秒", "代替説明の引き算"),
    ("家庭では揺れが先の場合もある", "家庭で受信 → 強い揺れ", "家庭での順序"),
    ('cx="102" cy="150"', 'cx="66" cy="150"', "町をまたぐ共通目盛"),
    ('x="278" y="92" width="8"', 'x="242" y="92" width="8"', "町をまたぐ共通目盛"),
    ("町Bは受信の1秒前に揺れています", "町Bは受信の1秒後に揺れています", "図注の順序と根拠"),
    ('<b>図4</b>', '<b>図3</b>', "図注の識別"),
    ('href="#src-action"', 'href="#unknown"', "出典"),
):
    assert old in raw
    assert expected in assess(raw.replace(old, new)), expected
print("組合せ見本の学習順・根拠・既知の問い／誤答改変10件検出")
