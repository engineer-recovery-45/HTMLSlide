"""目次・本文・表・図の読み筋を抽出し、既知の見本の説明箇所を守る補助検査。

一般教材の読みやすさ、因果関係、根拠の正否は判定しない。
python tests/book_copy.py examples/book-starter.html --check-starter
python tests/book_copy.py slide/example.html --full
python tests/book_copy.py slide/example.html --full --page record
"""
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
import argparse
import re
import sys


class Book(HTMLParser):
    """完成HTMLの本文・見出し・図注を文書順で取り出す。標準ライブラリのみ。"""

    def __init__(self, html):
        super().__init__(convert_charrefs=True)
        self.main = False
        self.stack = []
        self.page = None
        self.pages = []
        self.fields = {}
        self.feed(html)

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "main":
            self.main = True
        if not self.main:
            return
        if tag == "section" and "data-slide-id" in a:
            self.page = {"id": a["data-slide-id"], "entries": []}
            self.pages.append(self.page)
        if self.page is not None and tag in (
            "h1", "h2", "h3", "h4", "h5", "h6", "p", "figcaption", "text", "li",
            "dt", "dd", "th", "td", "summary", "caption"
        ):
            entry = {"tag": tag, "edit": a.get("data-edit-id"), "parts": []}
            self.page["entries"].append(entry)
            self.stack.append(entry)

    def handle_data(self, data):
        # 表セルに置かれた編集可能段落も、セルと別の編集欄の両方に残す。
        for entry in self.stack:
            entry["parts"].append(data)

    def handle_endtag(self, tag):
        if self.stack and self.stack[-1]["tag"] == tag:
            entry = self.stack.pop()
            entry["text"] = re.sub(r"\s+", " ", "".join(entry.pop("parts"))).strip()
            if entry["edit"]:
                if entry["edit"] in self.fields:
                    raise ValueError("編集IDが重複: " + entry["edit"])
                self.fields[entry["edit"]] = entry["text"]
        if tag == "section":
            self.page = None
        if tag == "main":
            self.main = False


# 一般的な言語品質の基準ではない。地震見本の出典と本紙面で確かめた
# 各問いの答えのうち、図注に逃がさず特定の本文欄に置くべき手掛かり。
# 順序や語句の変化が有意義な改稿なら、原典と実画面の校閲を経て更新する。
CHECKS = (
    ("cover-lead", ("気象庁", "地震の発生後", "地震計", "揺れを予測", "発表基準を満たせば速報を出します", "先に情報が届く場合")),
    ("cover-condition", ("震源", "間に合わないことがあります", "予知する仕組みではありません")),
    ("map-lead", ("検知", "警報を発表", "家庭での受信", "受信した時刻", "強い揺れが届いた時刻")),
    ("origin-title", ("震源", "地下", "震央", "真上")),
    ("signals-lead", ("地震計", "気象庁", "震源", "推定", "各地", "見積もります", "観測値", "実際に測った値", "予測値")),
    ("record-lead", ("16時10分台", "地震波を検知したのは10.0秒", "最初の警報を提供したのは16.0秒", "差が6.0秒", "家庭の受信時刻は分かりません")),
    ("practice-end", ("この表だけでは決められません", "受信した時刻", "同じ場所", "強い揺れが届いた時刻")),
    ("california-lead", ("15.1秒", "最初の1台", "15.8秒", "差の0.7秒", "最初の発信からその端末での受信")),
    ("transfer-lead", ("能登の6.0秒", "検知から警報", "米国の15.8秒", "地震の発生から最初の端末", "始まりも終わりも異なります")),
    ("transfer-answer", ("どちらが速いかは分かりません",)),
    ("transfer-end", ("同じ区間", "1件ずつ", "国の平均を決めることはできません")),
    ("transfer-risk", ("6.0秒", "15.8秒", "日本の速報の方が速い", "判断する")),
    ("transfer-correction", ("検知・発表・受信", "二つの出来事", "同じ出来事の組", "比較する")),
    ("transfer-step-1", ("比べる区間", "一つ決める", "地震発生から最初の端末での受信まで")),
    ("transfer-step-2", ("両方の記録", "始まりと終わりの時刻", "探す")),
    ("transfer-step-3", ("必要な時刻がない", "比較できない", "記す")),
)


def missing(fields, check):
    key, words = check
    text = fields.get(key, "")
    start = 0
    for word in words:
        at = text.find(word, start)
        if at < 0:
            return word
        start = at + len(word)
    return None


def starter_results(fields):
    return [(key, missing(fields, (key, words))) for key, words in CHECKS]


def mutation_checks(fields):
    """既知の手掛かりを一つ消す改変が検査を通らないことを確かめる。"""
    count = 0
    for key, words in CHECKS:
        for word in words:
            broken = {**fields, key: fields.get(key, "").replace(word, "")}
            if missing(broken, (key, words)) is None:
                raise ValueError("改変を検出できない: " + key + " / " + word)
            count += 1
    return count


def outline(book, *, full=False, page_ids=()):
    """長文や抽象表現を校閲候補として示す。警告は失敗/点数ではない。"""
    heads = Counter()
    for page in book.pages:
        if page_ids and page["id"] not in page_ids:
            continue
        print("\n[" + page["id"] + "]")
        for entry in page["entries"]:
            text, tag = entry["text"], entry["tag"]
            if not text:
                continue
            if tag in ("h1", "h2"):
                heads["疑問形" if text.endswith(("?", "？")) else "その他"] += 1
            if tag == "text":
                print("図:", text)
                continue
            if tag == "figcaption":
                print("図注:", text)
                continue
            sentences = [s for s in re.split(r"(?<=[。！？])", text) if s]
            if tag in ("p", "li", "dt", "dd", "th", "td", "summary", "caption"):
                print(tag, entry["edit"] or "-", text if full else sentences[0])
                for sentence in sentences:
                    if len(sentence) >= 65:
                        print("  文の関係を点検:", sentence)
                    if re.search(r"(?:この|その)(?:差|結果|場合|値|条件|方法)|重要なのは|の実現|に寄与", sentence):
                        print("  指示対象・表現を点検:", sentence)
            else:
                print(tag, entry["edit"] or "-", text)
    print("\n見出し形（観測値のみ）:", dict(heads))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("book", type=Path)
    parser.add_argument("--check-starter", action="store_true")
    parser.add_argument("--compare", type=Path, help="旧見本の同じ説明箇所との比較")
    parser.add_argument("--quiet", action="store_true", help="読み筋の抽出を省略する")
    parser.add_argument("--full", action="store_true", help="段落・表・語句の全文を抽出する。読みやすさの判定ではない")
    parser.add_argument("--page", action="append", default=[], help="指定したdata-slide-idだけを抽出する。複数指定可")
    args = parser.parse_args()
    book = Book(args.book.read_text(encoding="utf-8"))
    if not book.pages:
        parser.error("main/section[data-slide-id] がありません")
    absent_pages = set(args.page) - {page["id"] for page in book.pages}
    if absent_pages:
        parser.error("指定頁が存在しません: " + ", ".join(sorted(absent_pages)))
    if not args.quiet:
        outline(book, full=args.full, page_ids=args.page)
    if args.compare:
        old = Book(args.compare.read_text(encoding="utf-8"))
        for key, absent in starter_results(old.fields):
            print("旧見本:", key, "手掛かりあり" if absent is None else "不足: " + absent)
    if args.check_starter or args.compare:
        errors = 0
        for key, absent in starter_results(book.fields):
            if absent is not None:
                errors += 1
            print("検査:", key, "合格" if absent is None else "不足: " + absent)
        if errors:
            return 1
        print("既知見本の説明位置:", len(CHECKS), "項目合格。欠落改変", mutation_checks(book.fields), "件を検出。")
    return 0


if __name__ == "__main__":
    sys.exit(main())
