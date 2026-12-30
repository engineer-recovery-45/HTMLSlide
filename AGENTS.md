# HTMLSlide の作業ガイド

- HTMLスライドを作るときは [html-slide-authoring](.agents/skills/html-slide-authoring/SKILL.md) を、スライドの日本語を整えるときは [japanese-slide-copy](.agents/skills/japanese-slide-copy/SKILL.md) を使う。
- キーワードだけなら [入力用プロンプト](prompts/keyword-to-html-slides.md) の既定値で進める。生成物はリポジトリ内 `slide/YYYYMMDD_<短いスラッグ>.html` に作成日のJSTで保存し、同名は枝番を付けて上書きしない。既存資料の修正は指定差分に限り、元ファイルを残す。
- 生成スライドは書籍型を既定とし、[見本](examples/book-starter.html) とスキル内の設計・受入確認を使う。表紙、リンク付き目次、章立て、段階的な本文、まとめ、出典、語句一覧を含める。スライド内表示には「初学者」「中学生」の語句を入れない。内容・検証要件は作成スキルに従う。
- スライドと編集ツールは別の自己完結型HTMLとする。CDN、外部フォント、起動サーバー、実行時のパッケージ依存を追加しない。
- `editor.html` のプレビューは、読み込んだHTMLをそのまま親DOMに置かない。テンプレートから許可要素だけを再構築し、編集フレームはスクリプト権限なし、生成する埋め込みは空のsandboxと先頭のCSPを維持する。
- 編集・比較・保存を変えたときは [README](README.md#開発時の確認) の実ブラウザー試験を使う。実環境で確認した範囲と未確認を分ける。公開・コミット・索引更新・CIの新設は別の依頼とする。
