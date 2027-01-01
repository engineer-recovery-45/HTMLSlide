"""組合せ見本の学習順・値・誤答条件の回帰検査。一般教材の理解度は測らない。"""
from pathlib import Path
import re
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
    return issues

raw = FILE.read_text(encoding="utf-8")
assert assess(raw) == [], assess(raw)
for old, new, expected in (
    ("16時10分10.0秒", "16時10分16.0秒", "worked"),
    ("13 − 8 = 5秒", "13 − 8 = 6秒", "transfer"),
    ("町Bは揺れの方が先", "町Bも受信の方が先", "transfer"),
    ('href="#src-action"', 'href="#unknown"', "出典"),
):
    assert old in raw
    assert expected in assess(raw.replace(old, new)), expected
print("組合せ見本の学習順・根拠・既知の問い／誤答改変4件検出")
