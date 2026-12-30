# HTMLSlide

日本語のHTMLスライドを作り、ブラウザー上で手直しして別名で保存する、ローカル用の編集室です。

## 使い方

1. [editor.html](editor.html) を保存してブラウザーで開く。GitHubのファイル閲覧画面では実行されません。
2. 「編集するHTML」で開くか、「見本を開く」。点線で囲んだ見出し・本文を画面で直接編集できます。「選択した欄の文字」で標準・太字・強調を切り替えられます。
3. 構造やレイアウトを調整する場合は「HTMLソース」を編集し「表示を更新」。HTMLを埋め込む場合はソースの本文中の要素間にカーソルを置き、「別のHTMLを埋め込む」に断片や文書を貼って挿入します。
4. 「差分を表示」で読込時の版と比較します。別ファイルも比較元に指定できます。行の増減と、一意のスライドIDごとの追加・削除・変更・並べ替えの有無を表示します。見た目のピクセル比較ではありません。
5. 「HTMLを保存」でダウンロード。元ファイルは上書きせず、サーバーにも送信しません。未変更ならUTF-8原本のバイト列を維持します。編集時はBOMと一様なCRLFを維持し、混在改行はLFに統一します。

見たまま編集は [基本見本](examples/starter.html)／[書籍型見本](examples/book-starter.html) 形式の一意な `section[data-slide-id]` と、属性が `data-edit-id` だけで各要素が単一行で書かれた `<h2 data-edit-id="a-title">見出し</h2>`、`p`、`li` が対象です（`h1`～`h6`）。書式は要素全体に適用します。対応外の高度なHTMLはソースで編集してください。入力はUTF-8・1 MiB以下、埋め込みは256 KiB以下です。

**隔離表示と保存は別です。** 表示には許可した構造・インラインCSS・SVGの一部・埋め込み画像だけを使い、取り込んだスクリプト・フォーム・外部リンク遷移やネットワーク素材は動かしません。任意のHTMLを完全に再現するブラウザーではありません。ダウンロードには元のソース（読み込んだスクリプトなども含む）が残るため、出所不明の保存物を通常のブラウザータブで開かないでください。挿入機能で新しく作った埋め込みは静的な許可要素と隔離設定のみを保存します。

## Codexで作る

リポジトリ内から `$html-slide-authoring` を指定。推敲だけなら `$japanese-slide-copy` を指定します。[キーワード生成プロンプト](prompts/keyword-to-html-slides.md) をコピーすれば、キーワードだけでも構成から作成できます。生成するHTMLは [slide/](slide/) に作成日のJSTで `YYYYMMDD_<短いスラッグ>.html` の形で新規保存します（同名があれば短い枝番を付ける）。書籍型を既定に、表紙、リンク付き目次、章立て、本文、まとめ、語句一覧と原典を追える出典を含めます。章とページの量は内容に合わせ、[書籍型見本](examples/book-starter.html) と [設計・受入確認](.agents/skills/html-slide-authoring/references/book-design.md) を利用します。予備知識がなくても読める段階的な説明にし、対象者を示す「初学者」「中学生」の語句はスライド内に記載しません。数字や文字のアニメーション、操作フィードバックやガラス効果を使う場合は [デザイン手引き](.agents/skills/html-slide-authoring/references/motion-design.md) と [単一HTMLの見本](examples/motion-starter.html) に沿って必要な技法だけを選びます。[調査と設計の根拠](docs/research.md) に採用・不採用の理由があります。

## GitHub Pagesで公開する場合

[公開手順書](docs/github-pages.md) に設定方法、`slide/` のみ配信する方法、公開・費用の注意点があります。このリポジトリのコミットだけではPagesの有効化・公開を行いません。

## 開発時の確認

編集室の実行はインストール不要。試験に限り、PythonとPlaywrightおよびChromiumを使います。ブラウザーをPlaywrightの既定以外から使う場合は `CHROMIUM_BIN` 環境変数に実行ファイルのパスを設定します。

```sh
python3 -m pip install playwright
python3 -m playwright install chromium
python3 tests/editor_browser.py
python3 tests/book_starter_browser.py
python3 tests/motion_starter_browser.py
```

ブラウザーを実際に開いて編集、埋め込み、差分、保存、再読込、隔離と表示幅を確認します。書籍型見本は目次、全ページ移動、JavaScriptなしでの閲覧、編集室での保存、印刷用レイアウトも確認します。スキルの読み込みや生成品質、実スマートフォン・Safari・Firefox・読み上げ支援は別の検証です。
