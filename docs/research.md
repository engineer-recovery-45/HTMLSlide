# 調査から採用した設計

2026年12月30日 JST に公開Webを検索し、以下の配布元・著者・標準化団体のページを確認。第三者のスキルをインストール・転載せず、必要な考え方をHTMLSlide向けに再設計した。

| 確認した一次資料 | 参考にした点 | 今回の判断 |
|---|---|---|
| [OpenAI Build skills](https://learn.chatgpt.com/docs/build-skills) | リポジトリ内の探索場所、SKILL.mdの名前・説明、明示呼び出し | `.agents/skills/` に作成・推敲を分けて置く。 |
| [Frontend Slidesの原文](https://github.com/zarazhangrui/frontend-slides/blob/main/SKILL.md) | 単一HTML、見た目をブラウザーで確かめる手順、題材に合わせた構成 | オフライン単一HTMLと視覚検証を採用。固定16:9の強制、外部フォント、演出の既定利用は不採用。 |
| [Slidev公式スキル](https://github.com/slidevjs/slidev/blob/main/skills/slidev/SKILL.md) | スライド単位の構造、実レンダーの収まりと編集箇所を確認する手順 | 構造と検証を採用。Vue/Vite系の環境は持ち込まない。 |
| [reveal.js公式 Markup](https://revealjs.com/markup/)／[Marp公式](https://marp.app/) | HTMLのsection・Markdown区切りでページを分ける設計 | 安定ID付きsectionを採用。別形式の変換、複雑な発表用機能、CDN/ビルド系は初期範囲外。 |
| [W3C WAIの発表資料ガイド](https://www.w3.org/WAI/teach-advocate/accessible-presentations/) | 視認性、色の対比、文字サイズ、動きの判断 | 通常の読み順・狭い画面・印刷・キーボード・代替説明を検証。規格準拠や実機対応の保証とはしない。 |
| [yomiyasuの原文](https://github.com/nanaism/yomiyasu/blob/main/skills/yomiyasu/SKILL.md)／[ja-writing-humanizerの原文](https://github.com/viasnake/ja-writing-humanizer/blob/main/skills/ja-writing-humanizer/SKILL.md) | 推敲で事実と強さを保ち、反復・直訳調を局所的に直す | 独自日本語スキルに反映。原文も外部ルールもコピーせず、作者判定・検出器・一律のNGワードを使わない。 |
| [文化庁「公用文作成の考え方」](https://www.bunka.go.jp/koho_hodo_oshirase/hodohappyo/93650001.html) | 読む相手に合わせた用語・書き方 | 読み手・判断・主体を具体化し、専門用語は必要なら残して説明。 |
| [WHATWG iframe](https://html.spec.whatwg.org/multipage/iframe-embed-object.html#attr-iframe-sandbox)／[W3C CSP 3](https://www.w3.org/TR/CSP3/) | srcdoc、sandbox、コンテンツの許可範囲 | 表示用コピーを許可要素から作り、sandboxと先頭CSPで実行・通信を抑止する二層構成。元データを安全化したとみなさない。 |

選定の軸は「配布時にインストール不要」「見たまま直せる」「上書きしない」「根拠と表現の強さを守る」の4つ。フレームワークを導入した場合の互換性や別形式への変換は比較試験していない。
