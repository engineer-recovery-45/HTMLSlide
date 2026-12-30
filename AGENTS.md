# HTMLSlide の作業ガイド

- HTMLスライドを作るときは [html-slide-authoring](.agents/skills/html-slide-authoring/SKILL.md) を、スライドの日本語を整えるときは [japanese-slide-copy](.agents/skills/japanese-slide-copy/SKILL.md) を使う。
- キーワードだけなら [入力用プロンプト](prompts/keyword-to-html-slides.md) の既定値で進める。既存資料の修正は指定差分に限り、元ファイルを残す。
- スライドと編集ツールは別の自己完結型HTMLとする。CDN、外部フォント、起動サーバー、実行時のパッケージ依存を追加しない。
- `editor.html` のプレビューは、読み込んだHTMLをそのまま親DOMに置かない。テンプレートから許可要素だけを再構築し、編集フレームはスクリプト権限なし、生成する埋め込みは空のsandboxと先頭のCSPを維持する。
- 編集・比較・保存を変えたときは [README](README.md#開発時の確認) の実ブラウザー試験を使う。実環境で確認した範囲と未確認を分ける。外部公開やCIの新設は別の依頼とする。
