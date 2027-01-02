# HTMLSlide

日本語のHTMLスライドを作り、ブラウザー上で手直しして別名で保存する、ローカル用の編集室です。

## 使い方

1. [editor.html](editor.html) を保存してブラウザーで開く。GitHubのファイル閲覧画面では実行されません。
2. 「編集するHTML」で開くか、「見本を開く」。点線で囲んだ見出し・本文を画面で直接編集できます。「選択した欄の文字」で標準・太字・強調を切り替えられます。
3. 構造やレイアウトを調整する場合は「HTMLソース」を編集し「表示を更新」。HTMLを埋め込む場合はソースの本文中の要素間にカーソルを置き、「別のHTMLを埋め込む」に断片や文書を貼って挿入します。
4. 「差分を表示」で読込時の版と比較します。別ファイルも比較元に指定できます。行の増減と、一意のスライドIDごとの追加・削除・変更・並べ替えの有無を表示します。追加・更新の「このページを表示」から編集画面へ移れます。編集を続けると前の結果は消えるので、もう一度比較してください。「開いたときのHTMLと比較」は比較元だけを切り替えます。編集中の原稿は元に戻りません。見た目のピクセル比較ではありません。
5. 「HTMLを保存」でダウンロード。元ファイルは上書きせず、サーバーにも送信しません。未変更ならUTF-8原本のバイト列を維持します。編集時はBOMと一様なCRLFを維持し、混在改行はLFに統一します。

見たまま編集は [基本見本](examples/starter.html)／[書籍型見本](examples/book-starter.html) 形式の一意な `section[data-slide-id]` と、属性が `data-edit-id` だけで各要素が単一行で書かれた `<h2 data-edit-id="a-title">見出し</h2>`、`p`、`li` が対象です（`h1`～`h6`）。書式は要素全体に適用します。対応外の高度なHTMLはソースで編集してください。入力はUTF-8・1 MiB以下、埋め込みは256 KiB以下です。保存も1 MiB（1,048,576バイト）までです。改行や先頭のBOMも含みます。超過時は、ソース欄の下書きは残りますが、見たまま編集や埋め込みによる上限超過の変更は取り込みません。

**隔離表示と保存は別です。** 表示には許可した構造・インラインCSS・SVGの一部・埋め込み画像だけを使い、取り込んだスクリプト・フォーム・外部リンク遷移やネットワーク素材は動かしません。任意のHTMLを完全に再現するブラウザーではありません。ダウンロードには元のソース（読み込んだスクリプトなども含む）が残るため、出所不明の保存物を通常のブラウザータブで開かないでください。挿入機能で新しく作った埋め込みは静的な許可要素と隔離設定のみを保存します。

## 紙面を組み合わせて本を編む

- [教科書型の見本](examples/book-starter.html)：定義、仕組み、実記録、条件と例外をじっくり読む。
- [キーワード強調型の見本](examples/keyword-starter.html)：正式名と短い定義を示し、因果・関係図、同じ判断の誤解と確認、行動を一枚で復習する。

- [組合せ見本](examples/combined-starter.html)：章の入口、仕組み、完成例、重要語句、条件を変えた自力問題、語句と出典の順に同じ学習目標へつなぐ。

必要な章・頁・図・例題・注記のHTML部品を自由に組み合わせて構いません。すべての見本を一つの型へ揃える必要はありません。統合時は用語・前提順・役割色・図と出典・ID・移動リンクを一冊のものに揃えます。[共通の視覚ルールとAIslop校閲](.agents/skills/html-slide-authoring/references/editorial-design.md)。[紙面を選ぶ手引き](.agents/skills/html-slide-authoring/references/keyword-design.md)。

## Codexで作る

リポジトリ内から `$html-slide-authoring` を指定します。日本語の推敲は `$japanese-slide-copy` を指定してください。[キーワード生成プロンプト](prompts/keyword-to-html-slides.md) はキーワードだけで利用でき、参考URLも指定できます。

**調査と内容。** [調査と理解の手順](.agents/skills/html-slide-authoring/references/research-learning.md) に沿って、日英等の公開Webから定義、仕組み、実例、反例、条件、現行の情報を調査します。確認した一次資料・信頼できる二次資料と実在例を軸に、基礎の基礎から基礎・応用・発展・補足へ進めます。出典の事実、例からの判断、練習用の仮定を区別します。表紙、リンク付き目次、章立て、本文、図解・図注、途中の判断まで分かる例題、別条件の練習と解答、まとめ、語句一覧、原典を追える出典を含めます。スライド上には対象者を示す「初学者」「中学生」の語句を記載しません。

**画面と保存。** 縦長書籍型を既定にし、PCは中央の1列、モバイルは可変高さ、印刷はA4縦に対応させます。固定16:9や、1画面に収めるための縮小・切り捨てはしません。[書籍型見本](examples/book-starter.html) と [設計・受入確認](.agents/skills/html-slide-authoring/references/book-design.md) を利用します。生成したHTMLは [slide/](slide/) に作成日のJSTで `YYYYMMDD_<短いスラッグ>.html` として新規保存します。同名があれば短い枝番を付けます。

[書籍型見本](examples/book-starter.html)では、[地下の断面](examples/book-starter.html#origin)を指でたどり、[能登の6秒](examples/book-starter.html#record)を二つの時刻の記録で読み、[米国の記録とはどこが違うか](examples/book-starter.html#transfer)を考えます。[配色・SVG・記憶研究の採否](.agents/skills/html-slide-authoring/references/visual-evidence.md)と[日本語の校閲例](.agents/skills/japanese-slide-copy/editorial-audit.md)を制作に使います。制作では実質のある20ページ以上を目指し、題材と根拠が支えない場合は枚数を優先しません。題材ごとに、読者が最初に探す答えと判断に必要な条件を先に示します。比較や自己確認など、学ぶために必要なときだけ操作を加えます。補足を開かなくても主な内容を読めるようにします。[デザイン手引き](.agents/skills/html-slide-authoring/references/motion-design.md) と [単一HTMLの見本](examples/motion-starter.html) から、理解と操作を助ける技法だけを選びます。[調査と設計の根拠](docs/research.md) に採用・不採用の理由があります。

新規作成用の生成プロンプトは、検証合格した新規HTMLと、実在する全教材の相対リンク・日付・題名・枚数を載せたルートの `index.html` を同一mainコミットにする既定値です。最新mainに対し非強制更新、読み戻しを行います。個別に禁止・範囲指定された場合は従います。公開設定変更・手動GitHub Actions起動・課金はしません。既存教材は依頼がない限り改訂しません。

## GitHub Pagesで公開する場合

[公開手順書](docs/github-pages.md) に設定方法、`slide/` のみ配信する方法、公開・費用の注意点があります。Pagesが未設定ならコミットだけでは有効化されません。既にPagesの自動反映が設定されている場合、mainのコミット後に既存の公開処理が発生し得ます。生成プロンプトでは自動反映の状態・URLを確認可能な範囲で確認し、設定変更・手動実行は行いません。

## 開発時の確認

編集室の実行はインストール不要。試験に限り、PythonとPlaywrightおよびChromiumを使います。ブラウザーをPlaywrightの既定以外から使う場合は `CHROMIUM_BIN` 環境変数に実行ファイルのパスを設定します。

```sh
python3 -m pip install playwright pypdf pillow
python3 -m playwright install chromium
python3 tests/editor_browser.py
python3 tests/editor_size_browser.py
python3 tests/book_copy.py examples/book-starter.html --check-starter
python3 tests/book_starter_browser.py
python3 tests/combined_starter.py
VERIFY_BOOK=examples/combined-starter.html python3 tests/book_starter_browser.py
python3 tests/japanese_layout_browser.py
python3 tests/visual_design_browser.py
python3 tests/motion_starter_browser.py
```

ブラウザーを実際に開いて編集、埋め込み、差分、保存、再読込、隔離と表示幅を確認します。縦長書籍型見本は図解の通常/静的編集室での表示、1280/390/320px・文字200%の収まり、目次、全ページ移動、JavaScriptなしでの閲覧、編集室での保存、A4縦実PDFの向き・ページ数も確認します。pypdfは試験だけに利用し、HTML自体は依存しません。書籍型見本では最初の画面の問い・答え・図、実例の測定区間と練習、静的・印刷表示を確認します。[日本語の組版手順](.agents/skills/japanese-slide-copy/typesetting.md)で意味を保つ改稿と画面の折返しを別々に確認します。 自然な日本語と説明の順は、見出し・段落の冒頭・図から読者が答えを説明できるかを [読者の確認手順](.agents/skills/japanese-slide-copy/reader-review.md) で確かめます。`book_copy.py` は本文の読み筋を抜き出す補助と見本の既知の説明箇所の退行検査で、文意や認知負荷を機械判定するものではありません。visual_design_browser.py は見本の実背景と文字の対比、同じ関係を表す色、条件・答えを読む順、反例を確認します。調査・根拠と認知負荷を減らす観点の確認は生成教材ごとに行います。実際の読者の理解度、認知負荷、スキルの読み込みや生成品質、実スマートフォン・Safari・Firefox・読み上げ支援は別の検証です。
