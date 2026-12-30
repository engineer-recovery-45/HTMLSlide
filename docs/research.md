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

## 書籍型への刷新（2026-12-30 JST）

電子書籍の構造、説明の設計、画面の読みやすさ、日本語の推敲を別の観点として調べ、HTMLSlideのローカル・単一ファイル・編集互換の条件に合わせて再設計した。以下は実際に原典を開いて選んだもの。ライセンスも確認した日本語スキルは外部コードや指示全文、語彙表、作例を転載せず、考え方を参考に独自の文章と見本にした。

| 調査した一次資料（確認日：2026-12-30） | 参考にした点 | HTMLSlideでの採用・判断 |
|---|---|---|
| W3C [EPUB 3.3 §7 EPUB navigation document](https://www.w3.org/TR/epub-33/#sec-nav) | 目次で文書内の構造を示し、本文の読み順に組み込める。 | 表紙・目次・章・本文・巻末を一体化。EPUBパッケージは導入せず、内部HTMLリンク・順序・章名・ページ番号を検証する。 |
| W3C WAI [Headings](https://www.w3.org/WAI/tutorials/page-structure/headings/)（2017-05-04更新）／[Reflow](https://www.w3.org/WAI/WCAG22/Understanding/reflow)／[Contrast (Minimum)](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html) | 見出しの階層、幅320 CSS px相当のリフロー、文字色と背景の対比の基準。 | 論理順の見出し、スマホで1列、文字拡大、コントラスト測定、フォーカスとナビを確認。情報を理解するため二次元表示が必要な図表は局所スクロールと説明で対応。検査だけでWCAG全部に適合すると断定しない。 |
| W3C [Requirements for Japanese Text Layout](https://www.w3.org/TR/jlreq/)（ワーキンググループノート） | 日本語の禁則、和欧文の組版。 | 固定行長を押し付けず、読める幅・行間・自然な折り返しを確認。和文組版の全規則を実装したとはしない。 |
| 米国教育省IES/WWC [Organizing Instruction and Study to Improve Student Learning](https://ies.ed.gov/ncee/wwc/PracticeGuide/1)（2007年9月、勧告3・4）／[勧告3の実施方法](https://ies.ed.gov/ncee/wwc/Docs/PracticeGuide/20072004.pdf#page=25) | 図と説明を組み合わせ、抽象概念と具体例を結び付ける（ガイド内の証拠区分：中程度）。 | 仕組みの説明、図の近くに言葉、対応する具体例・例外。教育研究の対象範囲を超えて閲覧者全員の理解向上を保証しない。 |
| MDN [印刷（CSS）](https://developer.mozilla.org/ja/docs/Web/CSS/Guides/Media_queries/Printing) | 画面用と印刷用スタイルの分離、ページサイズ・余白。 | 印刷ナビを隠し、実PDFを確認。実プリンターや他エンジンの動作は別途確認。 |
| nanaism [yomiyasu SKILL](https://github.com/nanaism/yomiyasu/blob/c39bffbcac7461f8d93c4f7c0c379d691ad947bc/skills/yomiyasu/SKILL.md)／[スライド用途の規則](https://github.com/nanaism/yomiyasu/blob/c39bffbcac7461f8d93c4f7c0c379d691ad947bc/skills/yomiyasu/references/doc-types/slides.md)（MIT） | 事実・主張の強さ・文の働きを保ち、主述を明確にする。章や目次、正当な見出しの体言止めまで機械的に直さない。 | 意味保持を最優先。章名と具体的なページ要点を分け、読み手の判断に必要な文だけを修正する。 |
| coji [natural-japanese SKILL](https://github.com/coji/natural-japanese/blob/840bd400cbcb64c8b64d492a144da54fc05776c5/skills/natural-japanese/SKILL.md)／[スライド構成](https://github.com/coji/natural-japanese/blob/840bd400cbcb64c8b64d492a144da54fc05776c5/skills/natural-japanese/references/doctypes/slide.md)（MIT） | 情報を増やさず論旨を保つ。読む相手と目的・濃淡を決め、見出しと要点だけを通読する。 | 章構成を先に決めてページ要点を通読し、文の関係を残す。発表向けに根拠を箇条書きだけにする規則や固定の章数は、自習用書籍型へは強制しない。 |
| viasnake [ja-writing-humanizer SKILL](https://github.com/viasnake/ja-writing-humanizer/blob/d9a84050a1f74d5359871acf283cddb2f47c67f2/skills/ja-writing-humanizer/SKILL.md)（MIT）、hikimay [japanese-tech-writing SKILL](https://github.com/hikimay/japanese-tech-writing/blob/9f57b2c2902a140741961976cb359815d5c059c0/SKILL.md)（MIT、第三者語彙表の通知あり） | 過剰な宣伝調・反復を抑え、文書の目的と事実・論理を守る。 | 主張・限定・比較の確認を先に行い、自然な表現へ局所修正。AI生成判定用の点数や第三者の語彙表は持ち込まない。 |
| matsutouya [humanizer-ja SKILL](https://github.com/matsutouya/humanizer-ja/blob/b4edf87d98ab81f8a2f5068e9641a50ea4a141d6/SKILL.md)（MIT）、文化庁 [公用文作成の考え方](https://www.bunka.go.jp/koho_hodo_oshirase/hodohappyo/93650001.html)（2022-01-07） | 文種に応じた表現、過剰敬語や主体の確認。 | 不要な敬語や中身のない文を減らす。架空の一人称、経験、ランダムな語尾変化は客観的説明に不適合なので不採用。 |
| OpenAI Developers [Testing Agent Skills Systematically with Evals](https://developers.openai.com/blog/eval-skills)（2026-01-22） | スキルの成功条件を決め、実行と成果物を対象とした検査で回帰を見つける。 | [書籍型見本](../examples/book-starter.html) と [ブラウザー検証](../tests/book_starter_browser.py)、作成スキルの受入確認を追加する。モデルでの生成品質評価は別の課題。 |

以上は選定根拠であり、世界中にある全資料を網羅した主張や、どの題材・読者でも「最高」となる効果の測定結果ではない。生成時には対象分野の原典を改めて確認する。

## 単一HTMLのモーションと質感（2026-12-30 JST）

ユーザー提示の7技法（Bézierのイージング・数字ロール・レイアウト補間・マイクロインタラクション・ガラス・文字単位・統一ルール）を設計候補として受け取り、技法の実装方法と制約を以下の原典で確認した。指定のUI名・曲線・時間は発想と候補であり、各ライブラリのコード・外観・性能を調査して再現したものではない。

| 一次資料・開発元の技術資料（確認日：2026-12-30） | 採用する考え方・適用条件 |
|---|---|
| MDN [cubic-bezier()](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/easing-function/cubic-bezier)／[transition-property](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/transition-property) | 曲線のx制御点とyの行き過ぎを確認し、ユーザー提示値を役割別に使う。transition:allはやめて対象プロパティを限定。 |
| Google Chromeチーム等 [How to create high-performance CSS animations](https://web.dev/articles/animations-guide)（2020-10-06更新）／MDN [Element.animate()](https://developer.mozilla.org/en-US/docs/Web/API/Element/animate) | transform・opacity中心とし、状態を先に確定して必要な演出だけ動かす。実測なしに高速性を保証しない。 |
| W3C WAI [Animation from Interactions](https://www.w3.org/WAI/WCAG22/Understanding/animation-from-interactions)（2025-09-16更新）／MDN [prefers-reduced-motion](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media/prefers-reduced-motion) | 余計な動きを避け、CSSとJSの両方で低モーション設定・画面内切替を尊重する。静的/JSなし/印刷でも情報を保つ。 |
| MDN [aria-hidden](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-hidden)／[status role](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/status_role) | 動画用の重複文字だけを支援技術から除き、実際の値を平文に残す。通知は必要な更新だけ。 |
| MDN [hover](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media/hover)／[Clipboard.writeText()](https://developer.mozilla.org/en-US/docs/Web/API/Clipboard/writeText) | hover可能な入力装置でのみ装飾hoverを追加し、キーボード・タッチでも操作可能にする。コピー成功は実際の成功時のみ表示。 |
| MDN [backdrop-filter](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/backdrop-filter)／W3C WAI [Contrast (Minimum)](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html) | 透過で背景効果を見せる仕組みを参考にするが、読みやすい不透明色を先に定義。コントラストと非対応時の代替を確認。 |
| MDN [Intl.Segmenter](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/Segmenter) | 日本語等の文字列を見た目の文字単位で扱い、非対応時は分割しない。元の編集可能見出しを保持。 |

上記から書籍型スライド内で必要な箇所にだけ効果を加える [デザイン手引き](../.agents/skills/html-slide-authoring/references/motion-design.md)、自作の [単一HTML実装見本](../examples/motion-starter.html)、[ブラウザー試験](../tests/motion_starter_browser.py) を作成した。外部コード・素材をコピーせず、各機能の確認は実装見本の試験に限定する。

## 縦長書籍ページと図解の刷新（2026-12-30 JST）

印刷物の外観を固定倍率で模倣するのではなく、通常画面と印刷の両方で読みやすい縦長の版面を設計した。実用書に対する品質目標であり、読者の理解や市販書籍との優劣を実測していない。

| 実際に開いた一次資料（確認日：2026-12-30） | 採用・判断 |
|---|---|
| W3C [Requirements for Japanese Text Layout](https://www.w3.org/TR/jlreq/)（Working Group Note, 2020-08-11、§2.2、§4.1、§4.3） | 版面と見出し、図と説明の近接、注記やページ番号の配置を参考にする。紙の固定組版をWebへ強制せず、横書きの文章を上から下へ読む縦長ページとする。 |
| W3C [CSS Paged Media Module Level 3, Page Size](https://www.w3.org/TR/css-page-3/#page-size)（Working Draft, 2023-09-14） | A4の210×297mmと `@page` の向き指定に基づきA4縦を既定にする。CSS実装の保証ではないため、実PDFのページ寸法、数、本文と図の収まりを検証。 |
| W3C WAI [Complex Images](https://www.w3.org/WAI/tutorials/images/complex/)（2026-04-08更新） | 図の短い識別名と十分な文字の説明、通常の本文や表でも意味を伝える。情報量を表す図を自作し、図だけに必要事項を閉じ込めない。 |
| W3C WAI [Understanding Reflow](https://www.w3.org/WAI/WCAG22/Understanding/reflow.html)・[Resize Text](https://www.w3.org/WAI/WCAG22/Understanding/resize-text.html) | 小画面の1列/局所スクロール、内容と機能を失わない文字拡大を確認。縦長を固定比率・固定高さの縮小で実装しない。 |

書籍型見本の図は外部図版を転用しない独自の模式図、対比、縦フロー、判断図、作例。原典にない測定結果は作らない。実ブラウザーで本文・図・編集室・A4縦PDFを検証し、実機、読み上げ、理解度は別の確認とする。
