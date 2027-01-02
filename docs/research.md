# 調査から採用した設計

## 教科書の内容編成を再設計する（2027-01-01 JST）

読者から、章立て・図解が不足し、理解目的を達成できないという指摘があった。用語の定義と注意を読めることと、必要な前提を備えてその用語を場面に適用できることは別である。日英の公開情報から、学習順序・実例・非例・練習・図解について、以下の資料の本文と該当節を確認した。

| 根拠・該当箇所 | 制作への反映 | 限界 |
|---|---|---|
| 豪州 AERO [At a glance: Explicit instruction](https://www.edresearch.edu.au/guides-resources/practice-guides/glance-explicit-instruction)（2026-07-03公表、2026-11-18更新、Explicit instruction is / In practice） | 複雑な学びを段階に分け、説明・見本・支援付き練習から自力適用へ。学ぶ理由と既習との関係、定義に当てはまる例と非例を示す。 | 教師が読者の反応を見て支援量を調整するのと、静的HTMLの支援は異なる。 |
| 英国 Ofsted [Renewed inspection framework: overview of research](https://assets.publishing.service.gov.uk/media/69a065526457311dafbbcd8e/Renewed_inspection_framework_Overview_of_research.pdf#page=25)（2026-02、pp.24–27、Curriculum / Teaching） | 事実の集積ではなく、分野固有の知識・技能の選別と前提の積み上げが分かる順序にする。章の成果に実際の適用を含める。 | 英国の学校教育等を対象とする研究概要。個人の自習教材の効果量を示すものではない。 |
| 豪州 NSW CESE [Cognitive load theory in practice](https://education.nsw.gov.au/about-us/education-data-and-research/cese/publications/practical-guides-for-educators/cognitive-load-theory-in-practice)（2018-11、Strategies 1–5, 7） | 既習事項に合わせ、完成例から徐々に支援を減らす。不要情報を削り、必要な条件と図の説明を近づける。 | 新しい内容を学ぶ場合と熟達した読者では必要な支援が違う。 |
| 米国 IES [Organizing Instruction and Study to Improve Student Learning](https://ies.ed.gov/ncee/wwc/Docs/PracticeGuide/20072004.pdf#page=25)（2007-09、勧告2–4、特に図と説明の組合せ） | 完成した解法と問題を組み合わせ、図のラベル・説明を対象の近くに置く。具体と抽象の対応を示す。 | 図を無条件に追加する指針ではない。読者の理解には図の内容と説明の対応も必要。 |
| 文科省公開 [中学校数学第1学年・編修趣意書](https://www.mext.go.jp/content/20240408-ope_dev03-000035241-46.pdf#page=4)（令和5年度検定、受理番号105-30、p.3） | 章の入口で既習確認、例題から類似問題、独力の問題、補充問題へ進む構成、既習の学習マップを参考にする。誤答例でつまずきを確かめる。 | 発行者による教科書の編修方針の説明で、学習効果の測定ではない。 |
| 文科省公開 [改訂版 科学と人間生活・編修趣意書](https://www.mext.go.jp/a_menu/shotou/kyoukasho/kentei/000042810/20250528-app_dev04-233.pdf#page=5)（p.4、発行日の確認はできず） | 章の学習関係マップ、身近な体験から導入、必要な基礎の復習、節末確認、章末演習という本文設計。 | 公開教科書の構成例。読者に対する効果の証明ではない。 |
| OpenStax [Introduction to Python Programming, Preface](https://openstax.org/books/introduction-python-programming/pages/preface)（About / Pedagogical Foundation / Learning questions、発行日の確認はできず） | 節の学習目標と実践課題を対応させる。段階的な説明、誤答の理由、初出語の強調を取り入れる。 | 実装や教材を転載しない。外部動画・実行環境を必要とする機能は今回の自己完結HTMLには持ち込まない。 |
| 文化庁 [公用文作成の考え方](https://www.bunka.go.jp/seisaku/bunkashingikai/kokugo/hokoku/pdf/93651301_01.pdf#page=18)（2022年、分かりやすく書く） | 読み手に必要な内容を先に置き、専門語・具体例・図を使い分ける。比喩や簡略化で正確さを失わない。 | 公用文の指針。教材の全ての説明を同じ短さ・同じ文型にする根拠ではない。 |

[内容設計](../.agents/skills/html-slide-authoring/references/research-learning.md)を、知識の前提→具体的な完成例→仕組みの段階説明→例と非例の対照→支援付きの判断→別条件の独力判断へ改める。実例は資料に基づき、資料を読むための例題と実際の当事者の経過を区別する。分類表は索引とし、章は読者が必要な知識を積み上げる順序に設計する。本文用・重要語強調用など複数の見本は章内で組み合わせられる。学ぶために必要な関係を洗い出し、同じ箱と矢印で状態変化・比較・数量・条件分岐を代用しない。図解数のノルマやページ数による合否は設けない。20ページ以上は調査・編集上の目標とする。

完成物は、初出語を知らない状態から入口の復習を見て進めるか、図の方向を逆に読んだり似た概念を取り違えたりしても誤りの理由が説明できるか、同じ例だけでなく条件を変えた判断に答えられるかを点検する。不具合を直して元の反例と別条件から再試験する。これらは設計と説明の検証である。実読者の理解時間・認知負荷・学習成績は測定していない。

## 以前の調査記録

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

## 教材の深掘り調査・認知負荷・日本語（2026-12-30 JST）

最新の研究・実践案を検索するとともに、古くても適用上重要な資料を確認した。「認知負荷が低い」は人の理解度と別に測るべき内容なので、情報設計の改善目標として扱う。学習科学の知見を、自習用の単一HTMLに適用する設計上の提案であり、学習成果や読者ごとの認知負荷を測定した結論ではない。

| 原典・著者/発行元で確認した範囲（確認日：2026-12-30） | 採用・限界 |
|---|---|
| Australian Education Research Organisation（豪州AERO） [At a glance: Explicit instruction](https://www.edresearch.edu.au/guides-resources/practice-guides/glance-explicit-instruction)（2026-07-03公表、2026-11-18更新、Explicit instruction / In practice）・[Teach explicitly](https://www.edresearch.edu.au/guides-resources/practice-guides/teach-explicitly) | 目標を決め、知識を段階的に示し、例・非該当例・説明・独力での練習を用意する。教師が児童生徒の理解を見て支援する方法なので、静的HTMLだけで同等の効果が出るとは言わない。 |
| NSW Department of Education, CESE（豪州） [Cognitive load theory in practice](https://education.nsw.gov.au/about-us/education-data-and-research/cese/publications/practical-guides-for-educators/cognitive-load-theory-in-practice)（2018-11）、[原文PDF Strategy 2](https://education.nsw.gov.au/content/dam/main-education/about-us/educational-data/cese/2017-cognitive-load-theory-practice-guide.pdf#page=14)、[Cognitive load theory: Research that teachers really need to understand](https://education.nsw.gov.au/about-us/education-data-and-research/cese/publications/literature-reviews/cognitive-load-theory.html)（2017、Webページ2026-07-30更新）・[レビュー本文](https://education.nsw.gov.au/content/dam/main-education/about-us/educational-data/cese/2017-cognitive-load-theory.pdf#page=5) | 初めに解き方まで示す例題、知識に応じて支援を減らす（経験の差による効果の逆転）、不要な情報を省き関連情報を近くに置く。レビューは検査結果を認知負荷の間接指標とする研究や現実場面への一般化の限界も扱う。文字数や枚数だけで判定せず、全読者への一律適用や数値的改善の断定はしない。 |
| 米国教育省 IES/WWC [Organizing Instruction and Study to Improve Student Learning](https://ies.ed.gov/ncee/wwc/PracticeGuide/1)（2007-09、勧告2・3・4・5b・7）、[原文PDF Recommendation 3](https://ies.ed.gov/ncee/WWC/Docs/PracticeGuide/20072004.pdf#page=24) | 明示した解答例と問題練習、図と近くの説明、抽象と具体の関係、思い出す問い、理由を問う問題を採用。ガイドの証拠評価には差がある（2～4はModerate、5b・7はStrongと掲載）。これらは同じ設計のHTML自習書の効果測定ではない。 |
| Cambridge University Press, Mayer, [Cognitive Theory of Multimedia Learning](https://doi.org/10.1017/9781108894333.008)（2021、著者公開要約）、[Principles for Managing Essential Processing](https://doi.org/10.1017/CBO9781139547369.016)（2014、公開要約）、[The Signaling (or Cueing) Principle in Multimedia Learning](https://doi.org/10.1017/9781108894333.022)（2021、公開要約） | 情報処理容量・理解に必要な選択、要素名を先に示すこと、読者が自分の速度で進む単位、重要箇所への注意の誘導を参考にする。本文未取得の章は公開要約の範囲に限る。音声・動的提示の研究を単一の静的文書に直接一般化しない。 |
| 文化庁・文化審議会 [公用文作成の考え方](https://www.bunka.go.jp/koho_hodo_oshirase/hodohappyo/93650001.html)（2022-01-07）、[本文 III-3](https://www.bunka.go.jp/seisaku/bunkashingikai/kokugo/kokugo/kokugo_76/pdf/92877201_03.pdf#page=38) | 見出しを追えば話の流れが分かる構造、主述、係り受け、一文一論点を参考にする。長文を読み直す50～60字の目安を上限・規格とはしない。 |
| nanaism [yomiyasu SKILL.md](https://github.com/nanaism/yomiyasu/blob/main/skills/yomiyasu/SKILL.md)（MIT、確認時のmain） | 意味と条件を保ち、主体・対象・修飾・比喩・名詞の詰め込みを直し、修正前後の主張や確度を比較する考え方を参考にした。原文・語彙判定器を転用せず、教材に必要な理解の順、段落や理由のつながりを独自に追加。 |
| W3C WAI [Complex Images](https://www.w3.org/WAI/tutorials/images/complex/)（2026-04-08更新）、[Reflow](https://www.w3.org/WAI/WCAG22/Understanding/reflow)、[Resize Text](https://www.w3.org/WAI/WCAG22/Understanding/resize-text.html) | 図と本文の対応、文字での同等情報、狭い画面でも読み直しや探す操作を増やさない配置を保つ。学習研究上の冗長性の考慮をアクセシビリティ用の代替説明の削除に流用しない。 |

Kalyugaほかの2003年の専門性逆転の論文の出版社ページは取得できなかった。NSW教育省のレビューで直接確認した説明の範囲を採用し、未読論文の実験条件や数値は引用しない。

### 既存教材への適用観察（学習者の実測ではない）

[属人化を解決する方法（確認版53d19d8）](https://github.com/engineer-recovery-45/HTMLSlide/blob/53d19d836cf8d7a36c1bba0a4b368322e0ca93ed/slide/20261230_knowledge-continuity.html) の全23ページを、読者が次々と理解する観点で通読した。既存資料を訂正・改訂したものではない。

- 3頁・4頁：出荷予定が止まる身近な例は明確。一方、次の重要度説明でBCPの正式名称・略語・定義・公的指針が長い一文に入る。仕事が止まると困る例→優先順位の理由→計画の正式語と意味→根拠、の順に分ける設計で改善できる可能性がある。
- 6頁・7頁：権限に関する条件や判断を抽出する方法は具体的。見出しに抽象的な「依存」「切り分け」が並び、どんな不足が仕事を止めるかは本文で分かる。見出し自体を行動や疑問の形にすると、本文を読む前に話題を予測しやすくなる。正式語は本文で定義して残す。
- 9頁の出荷一覧の5件→3件の作例や、13頁の通常／例外の試験例には条件・期待結果があり、良い土台になる。これらから条件を一つ変えた問い（例えば注文IDの重複時に何をするか）を作り、解答と理由を別ページで確認できるようにすると、説明から独力で判断する練習につなげられる。15頁の失敗例は誤りの説明に使えるが、問い→独力で考える→後から解説を確認、という構成を明確にしていない。
- 章内でNASA等の根拠を提示するのは検証上有用。複数機関の説明を身近な出荷例と結び付け、専門機関の名前を覚えることが目的にならないよう、例→何が言えるか→近くの出典番号の順を選ぶ。

この観察から、[調査・理解設計](../.agents/skills/html-slide-authoring/references/research-learning.md) を新設し、日本語・書籍型スキルと生成プロンプトに接続した。[書籍型見本](../examples/book-starter.html) では、集合案内の一貫した例、完成例の考え方、別の条件の練習、理由のある解答、戻るリンクを用意する。既存の公開教材と索引には変更を加えない。

## 実在例と、視覚・操作の設計を見直す（2026-12-30 JST）

日本語・英語の検索で「教材の段階化／実例と判断」「シグナリングと図の注釈」「小画面と対比」「補足の開閉とキーボード」を別に調べた。以下は本文・該当節または明記した公開抄録を確認できた採用資料。公開日と対象となる版を分け、日付が表示されていない資料に推定日を補っていない。

| 読んだ資料・確認範囲 | 取り入れる判断 | 適用限界 |
|---|---|---|
| 豪州 AERO [At a glance: Explicit instruction](https://www.edresearch.edu.au/guides-resources/practice-guides/glance-explicit-instruction)（2026-11-18更新）、NSW州教育省 [Cognitive load theory in practice](https://education.nsw.gov.au/about-us/education-data-and-research/cese/publications/practical-guides-for-educators/cognitive-load-theory-in-practice)（2018-11、戦略1〜5） | 前提に合わせた順序、例題を見せてから実践、不要な情報の削除、同時に必要な情報を近くに。題材の前提→原理→応用→発展・補足を必須の理解に合わせて編成する。 | 学校・指導者のある場面の知見。本リポジトリの自己学習教材に効果の量を転用しない。 |
| 米国教育省 IES/WWC [Organizing Instruction and Study to Improve Student Learning](https://ies.ed.gov/ncee/wwc/PracticeGuide/1)（2007-09、[勧告3本文](https://ies.ed.gov/ncee/wwc/Docs/PracticeGuide/20072004.pdf#page=25)、勧告2/3/4/7） | 図と近接する文、具体と抽象の対応、途中の判断を示す例題、理由を考える練習。例示は観察・再計算できる実在の資料をまず探す。 | 実在例を優先するのは根拠追跡の方針。歴史事例を使えば常に学習効果が上がる、とは資料は示していない。 |
| Noetelほか [Multimedia Design for Learning](https://journals.sagepub.com/doi/abs/10.3102/00346543211052329)（2021-10-23オンライン、2022、第92巻3号。査読済みのメタレビューの公開抄録まで）、米国 CAST [UDL Guidelines 3.0, 3.2](https://udlguidelines.cast.org/representation/building-knowledge/patterns-features/)（2024、本文） | 要点の手掛かり、関連する文と図の近接、余分な装飾を減らす施策を採用。CASTは重要な関係や特徴に明示的な手掛かりを置く設計指針。 | 査読レビューも本文未取得の細かい効果量は使わない。媒体や進行方法が異なり、静的HTMLで同等の効果を意味しない。 |
| 英国 ONS [Annotations](https://service-manual.ons.gov.uk/data-visualisation/guidance/annotations)／[Chart text](https://service-manual.ons.gov.uk/data-visualisation/guidance/chart-text)（発行日は未確認） | 説明する箇所の近くに短い注釈を置き、主要情報を本文にも残す。単位、対象、時期、重要な比較を明示し、小画面で確認する。 | 公的統計グラフの制作ガイダンス。全種類の図の有効性を比較した研究ではない。 |
| W3C [WCAG 2.2](https://www.w3.org/TR/WCAG22/)（W3C勧告 2024-12-12。1.4.1、1.4.3、1.4.4、1.4.10、2.1.1、2.4.7、2.4.11）、WAI [Complex Images](https://www.w3.org/WAI/tutorials/images/complex/) | 色以外の手掛かり、文字対比、リフロー、フォーカス、図の近くの同等な説明を確認。色が消える場合やJSなしでも読める設計を選ぶ。 | 受入試験はWCAG適合監査や補助技術の実機調査ではない。 |
| デジタル庁デザインシステムβ版 v2.18.5 [見出し](https://design.digital.go.jp/dads/components/heading/accessibility/)・[ディスクロージャー](https://design.digital.go.jp/dads/components/disclosure/)（2026-11-27更新）／英国 GDS [Details](https://design-system.service.gov.uk/components/details/)／WHATWG [The details element](https://html.spec.whatwg.org/multipage/interactive-elements.html#the-details-element) | 論理的な見出しを保ち、必要な情報を折りたたまない。少数の任意の補足には、状態の分かる既定のHTML開閉を使う。 | 公的サービスの設計指針とHTML仕様。開閉機能やアニメーションが学習を改善するとまでは言わない。 |
| HTMLSlide [公開変更記録 b1a90a5](https://github.com/engineer-recovery-45/HTMLSlide/commit/b1a90a525608a144a76d55e5089d62ea2b7fedd3)（2026-12-30、index.html） | 書籍見本の中心を架空の集合案内から、実際に索引の先頭へ教材を1件追加した変更へ。既存項目を残すという確認手法は教材の説明と明示する。 | 差分はリンクの追加・周辺行の保存を示す。リンク先の稼働や変更担当者の意図を、差分そのものから断定しない。 |

採用しなかった案：全ページの同じ配色・強調、横並び図の縮小、根拠なしのグラフ、全章の折りたたみ、説明に使わない動き、操作しないと判断条件・出典・解答が読めない状態。図の種類や装飾の数、DOM検査や機械的な正答率を認知負荷の値に換算しない。実際の読者で確かめる場合は、答えと理由・根拠に到達できたか、どこで戻ったか道筋を確認し、同じ課題と条件で比較する。

## 見本の「最初の一画面」を直す（2026-12-30 JST）

利用者の指摘を受け、前回の[見本の実ファイル](https://github.com/engineer-recovery-45/HTMLSlide/blob/8fb85b284038aada0869b7b6a92c300e714e8664/examples/book-starter.html)をChromiumで開き、画面とDOMの両方を確認した。旧版は表紙に別名保存、索引の既存項目、HTMLの意味、A/Bの図と凡例、四つの学習ラベルが重なっていた。利用者が最初に知りたい答えを絞らず、特に小画面では記号と意味を行き来する必要があった。機能試験に合格したことと、読み筋の分かりやすさは別の問題。

| 原典で確認した項目・範囲（2026-12-30） | 採用する判断と適用の限界 |
|---|---|
| 英国政府 GDS [Create a clear structure for your content](https://guidance.publishing.service.gov.uk/writing-to-gov-uk-standards/tone-of-voice/clear-structure/) | 見出しの先頭で内容を示し、要約を本文冒頭で言い直さない。英国の公的Web向け指針なので、長文を読む日本語教材に視線の動きまで同じと仮定しない。 |
| W3C WAI [COGA Design Guide](https://www.w3.org/TR/coga-usable/design_guide.html)・[Separate Each Instruction](https://www.w3.org/WAI/WCAG2/supplemental/patterns/o3p09-separated-instructions/) | 目的の分かる見出し、短い区切り、余白。手順や判断の要素を分けるが、理由と条件のつながりを失うほど分割しない。認知アクセシビリティの指針であり、この文書の全員への効果は未測定。 |
| 豪州 AERO [At a glance: Explicit instruction](https://www.edresearch.edu.au/guides-resources/practice-guides/glance-explicit-instruction)（2026-11-18更新）、米国 IES/WWC [Organizing Instruction and Study to Improve Student Learning](https://ies.ed.gov/ncee/wwc/PracticeGuide/1)（2007-09、勧告2・3・7） | 一つの説明・実例を見てから、別の判断を求めて理由を確かめる。教室での指導や支援と、個人の自己学習HTMLで生まれる効果を同一視しない。 |
| Fiorella・Mayer、Cambridge UP [Principles for Reducing Extraneous Processing in Multimedia Learning](https://www.cambridge.org/core/books/abs/cambridge-handbook-of-multimedia-learning/principles-for-reducing-extraneous-processing-in-multimedia-learning/F29A19FCD34C542806F736E0661C05F5)（第3版、2021-11-19オンライン、著者公開要約）、Noetelほか [Multimedia Design for Learning](https://journals.sagepub.com/doi/full/10.3102/00346543211052329)（2021オンライン／2022巻号、公開抄録） | 不要な装飾と重複を減らし、手掛かりを少数にして、図と対応する語を近づける。静的日本語HTMLで同じ効果量が得られるとは主張しない。代替説明や安全上の条件は削らない。 |
| デジタル庁 [タイポグラフィ概要](https://design.digital.go.jp/dads/foundations/typography/)（2026-12-23更新）、文化庁 [公用文作成の考え方](https://www.bunka.go.jp/koho_hodo_oshirase/hodohappyo/93650001.html)（2022-01-07建議）、W3C [WCAG 2.2](https://www.w3.org/TR/WCAG22/)（2024-12-12勧告版） | 和文は通常17px・行高1.75を見本の開始値とし、複数の太さ・枠・色が競わないようにする。文字の拡大と狭幅時の縦積み、色だけに依らない強調、フォーカスを確認。規格適合の監査ではない。 |

新版では、気象庁の[緊急地震速報のしくみ](https://www.jma.go.jp/jma/kishou/know/jishin/eew/shikumi/shikumi.html)、[特性や限界](https://www.jma.go.jp/jma/kishou/know/jishin/eew/shikumi/tokusei.html)、[能登の警報発表状況](https://www.data.jma.go.jp/eew/data/nc/pub_hist/2024/01/20240101161010/reachtime/reachtime.html)の該当箇所を使い、速報を受け取る時間と「検知から警報発表までの6秒」を混同しないようにした。主経路は「最初の答え→波が届く順→間に合わない条件→実在記録→自分で確認→別方式」。PLUM法は発展に置き、原典の表の特定方法だけを任意の補足に置いた。旧版と新版で題材が異なるため、配置の差と学習時間・理解度の差は同一ではない。

320×740 CSS px・文字標準・初期スクロール位置で、旧版の最初の図は下端869px、新版の同位置の役割を持つ図は466px。新版では問い・短い答え・図と「近くでは間に合わない」条件が、リンク操作やスクロールなしに読める。頁数14→7、図9→6は題材変更後の観測値であり、教材一般に適用する上限・効果量ではない。各ページの表示、A4縦、編集経路は試験対象。実読者の理解度・認知負荷・実端末での操作感は未測定。

同じ観察を手元の旧版と比較する場合は、`VERIFY_OLD_BOOK` に旧HTMLのパス、`VERIFY_CAPTURE_DIR` に一時撮影先を指定して [書籍型見本の試験](../tests/book_starter_browser.py) を実行する。

## SVGを「挿絵の数」ではなく、読むための道具にする

2026-12-30 JST、日本語・英語で複雑な図の説明、ラベルと注釈、図と文章の統合を再調査した。下表は本文の該当箇所を確認して制作基準に反映したもの。新しい資料だから採用したのではなく、各領域で何の根拠になるかを分けた。

| 確認した発行元・資料・箇所 | 制作に生かす点 | 当てはめないこと |
|---|---|---|
| デジタル庁デザインシステムβ版 v2.18.5 [代替テキスト（前提）](https://design.digital.go.jp/dads/foundations/alt-text/)（2026-12-24更新、「周囲のテキストと合わせて内容が伝わるようにする」）／W3C WAI [Complex Images](https://www.w3.org/WAI/tutorials/images/complex/)（Overview・Long descriptions） | 図を識別する短い名前と、読者に必要な比較・値・向きを含む通常の説明を関連づける。構造のある値は表で示せる。 | 長い文章をSVGの属性に詰めることや、読み上げ実機での確認を代替するものではない。 |
| 英国 Government Analysis Function [Data visualisation: charts](https://analysisfunction.civilservice.gov.uk/policy-store/data-visualisation-charts/)（2022-05-19公表、Axes・Annotations） | 読むべき値のすぐそばに短い注釈を置く。ラベルが窮屈なら図の向きを変え、注釈を増やしすぎない。 | 政府統計チャートの制作指針。因果関係の有無や図解の学習効果を裏づけない。 |
| Sweller・van Merriënboer・Paas [Cognitive Architecture and Instructional Design: 20 Years Later](https://link.springer.com/article/10.1007/s10648-019-09465-5)（2019-01-22、査読レビュー本文「Split-Attention Effect」「Redundancy Effect」「Worked Example Effect」） | 離れた語と図を統合しないと問題を解けない構造を避け、完成例の途中判断を見せる。独立して同じ内容を伝える説明枠の重複は減らす。 | 教材・学習経験・課題などに依存する。アクセシビリティの代替説明は残す。SVG、ページ数、配色だけで理解度が変わるとはいえない。 |

20ページ以上はユーザー指定の編集目標。上の資料に最適なページ数やSVG比率の裏づけはなく、本リポジトリでもその学習効果を測定していない。構成は頁数より、各頁の問い・現物の根拠・読後にできる判断を優先する。過去の観察値は上記の各時点の見本についての記録である。

## 見本の読み違いから直したこと（2026-12-30）

見本と「生産性向上の基礎」を同じスマホ幅で開いて調べた。旧版は `217095c`。枚数の違う教材の読了時間は比較していない。

| 旧版で可能だった読み違い | 見本で変えたこと | 完成物で確かめる問い |
|---|---|---|
| 7ページの地震見本に図注は6つあるが、SVGは冒頭2ページの短い矢印4本だけ。観測情報の経路と揺れの経路を空間的に追えない | 表紙の断面図に震源・観測点・離れた町を直書きし、同じ地震から二つの経路が出ることを描いた | 震源の近くで順序が逆になるときにも、説明が成立するか |
| 能登の「6秒」を、端末の持ち主が使えた時間と読める。本文に注意があっても、旧図は二つの時刻を書いた箱。国外の別条件で試す材料がない | 気象庁の発表表とカリフォルニア州の配信記録を別々の時間軸に置いた。異なる始点・終点を並べた練習で結論を再検討する | 検知から発表までの6.0秒と、発生から最初の端末までの15.8秒で、二つの国の速さを順位付けできるか |
| 「生産性向上の基礎」は10ページにfigureが7つあってもインラインSVGは0。枠の個数では、比較値の違いや処理の順を読めるか検査できない | 目次の案内図・説明図・用語表・出典を区別。本文では波の先端、予測に使う材料の違い、発表条件、計時の両端など、描く関係を先に決めた | 図だけで違いを指せるか。図を隠しても、条件と根拠を本文から取り戻せるか |
| 画面全体が横にはみ出さなくても、小さな図の文字や、拡大後の読み方に問題が残り得る | 描画後のSVGラベルの境界・重なりを測る。拡大時は図だけを横に読め、図にフォーカスがあるときは左右キーでページを送らない | 320 CSS pxで文字を拡大し、紙面・編集室・A4縦のPDFでも時刻・図の区別が残るか |

試作の17ページは「0秒・15.1秒・15.8秒」の点を等間隔に並べていたため、発生から発信までと、発信から受信までが同じ長さに見えた。横軸を0～15.8秒の比例尺に描き直し、右端の0.7秒だけを太線で示した。異なる測定区間を比べる18ページでは、逆に、線の長さを読み取る図ではないことを図注に明記した。

国際例の根拠は見本の出典[6][9][11]。この点検は説明・表示・操作の反証であり、読者の理解度を測定したものではない。

## 読者が文の意味を取り出せるか検査する（2026-12-31）

[日本語の追加調査と採否](../.agents/skills/japanese-slide-copy/editorial-audit.md) を行い、[読者の確認手順](../.agents/skills/japanese-slide-copy/reader-review.md) を両スキル、見本、生成プロンプトに組み込んだ。書籍型の説明を、抽象的な問いや否定から始める型に固定せず、重要な事実・条件を具体的な対象と一緒に冒頭へ置く。原典の値を取り違えないことは前提。文章から必要な理由を取り出す検査と、実ブラウザーの描画・編集の検査を区別する。新しい文体が読者にとって何倍改善したかは測定していない。

利用者が追加提示した確証バイアスの紙面1枚は、定義・流れ図・判断の対照・行動の順序の参考にした（元のX投稿本文とその他の掲載画像は未確認）。独自のSVGを用いた地震の見本18頁に、同じ指標を比較する際の誤りと修正を細線で対応させ、三つの作業を番号順に置いた。PCと印刷では並べ、小画面では縦に読み、色だけに判断を依存させない。投稿画像の複写や画像素材の追加は行わない。

同一題材の旧版（fd25a53の見本）と新版を実ファイルで照合。説明位置を守る14欄の固定検査は新版14/14、意図して手掛かりを消した66変異は66/66を検出した。旧版には新版で定めた位置・語句と一致しない箇所があり、この検査の合否は一般的な自然さの比較指標ではない。Chromium 131で既存試験を含む259項目を実施し全件合格。1280/390/320pxと320px文字200%、全頁撮影、目次・前後・キー、静的編集室と別名保存・再読込、A4縦の全23頁（実PDF）を確認した。通常色と強制色のSVG実文字120件で採寸した最小対比は双方5.263:1、比較頁の通常色・白黒・強制色の目視も実施。SVG20図は維持し、章と頁の数は変えず、既存教材本体と索引は改変していない。人間の認知負荷・理解・記憶の効果を測った値ではない。

## 2つの紙面と、日本語の文章・組版（2026-12-31）

再度、利用者の例示した重要語句の画像一枚の情報階層を確認した。本文を丁寧に説明する [教科書型](../examples/book-starter.html) と、重要語句の定義と関係を一枚で復習する [キーワード強調型](../examples/keyword-starter.html) の実物を同じ地震速報の題材で用意した。使い分けは [keyword-design.md](../.agents/skills/html-slide-authoring/references/keyword-design.md) を参照。重要概念が並ぶ場合は一頁に一つの中心を選び、必要な詳細を通常の書籍頁へ続ける。画像の転用はしていない。

気象庁の [緊急地震速報とは](https://www.jma.go.jp/jma/kishou/know/jishin/eew/shikumi/whats-eew.html)、[しくみ](https://www.jma.go.jp/jma/kishou/know/jishin/eew/shikumi/shikumi.html)、[能登の2024年1月1日の発表記録](https://www.data.jma.go.jp/eew/data/nc/pub_hist/2024/01/20240101161010/reachtime/reachtime.html)、[訓練](https://www.jma.go.jp/jma/kishou/know/jishin/eew/kunren/kunren.html) と[行動](https://www.jma.go.jp/jma/kishou/know/jishin/eew/koudou/koudou.html)から、短い定義、予知との違い、6秒の区間、平常時の準備と受信時に身を守る注意を独自にまとめた。見本の図は模式で距離・速度を測定したものではない。出典への直接リンクを紙面内に残す。

[日本語の追加調査](../.agents/skills/japanese-slide-copy/editorial-audit.md)をもとに、[組版の実践手順](../.agents/skills/japanese-slide-copy/typesetting.md) を追加。旧見本を実ブラウザーで開き「どうし｜て」「家｜庭」「10.0｜秒」「15.8｜秒」等の実際の折返しを再現した。普通の折返しと禁則を基礎に、短い見出しや要点で自然な文節を扱う機能を試し、未対応相当の表示も確認対象とする。正文の段落を意味で整える工程と画面の行を調整する工程は分離。新しい教材の理解度や認知負荷を測定したわけではない。

同じChromium 131.0.6778.85で旧版（badadde3）を観測すると、指定した語句のうち390pxで5件、320pxで2件の途中分割があった。今回の2つの見本では標準文字の1280/390/320pxで同じ監視語句の途中分割は0件、320px文字200%でも紙面の横切れはなかった。この観測は指定語句の検査であって、あらゆる和文の分かち書きを保証しない。新しい書籍見本は23頁・説明SVG20点を維持し、本文14欄の検査に合格、66欠落変異を検出、既存のブラウザー試験259項目に合格した。独立キーワード見本の新規試験70項目では初稿のラベルの重なり、出典のA4はみ出し、編集室で点線が消える不具合を発見・修正し、最終版のA4実PDFは縦1頁に収まり、11の重要な編集欄、静的な関係図、編集・差分・別名保存・再読込・原本不変も確認した。通常色・白黒相当・強制色、JSなし、外部通信なしを確認。実読者による自然さ、読解時間・記憶、実機の別ブラウザー・印刷機は未測定・未確認である。

## 二つの見本の配色・読み順を同じ本のルールにする（2026-12-31 JST）

利用者が提示した確証バイアスの一枚の画像を再確認し、余白・正式語・大きな番号・関係図・対照・実践の階層を独自の見本に生かした。元投稿全体や他の画像は未確認、複写は行わない。[2026年の研究と反例](../.agents/skills/html-slide-authoring/references/visual-evidence.md)では、色の違い/再提示で記憶の差を確認できなかった原著、手掛かりの種類・対象で結果が異なる研究統合、限定操作の視覚化で手掛かりが逆効果だった原著を比較した。W3C COGAとデジタル庁の公開設計指針は意味の一貫性を整えるために使用する。国内外の研究がこの見本の効果倍率を保証するわけではない。

旧版（925dd5b）の教科書型では章ごとに六つの異なる色面があり、キーワード型は赤を観測情報の経路に割り当てていた。一冊内で移動する際、教科書型の赤は強い揺れを示していたため意味が変わる。教科書型の米国/能登の図では、米国側だけ注意色になるため評価の差にも見える。今回、両見本の生成りの紙面、正文・見出し・案内・情報経路の深緑・例外や揺れの朱を一組のトークンに統一した。国の比較は同じ面と同じ色の起点・終点を使う。新旧の全頁の画面を見比べる過程で、同じ正常手順の途中やPLUM法、受信時刻にも注意色が残ることが分かったため、6/8/13/17頁の観測・予測、二つの警報条件、予測方式、発信と受信は同じ主経路色に改め、測定と予測の混同を防ぐ注意だけを朱にした。書籍の章名と頁番号は一定の案内色、図番号はインク色の文字に置き換え、色面や装飾の陰影を取り除く。表紙の「間に合わない／予知ではない」条件は元の説明から切り出し、比較頁の答えは元の本文から冒頭に移し、問いの言い直しだけを削除した。能登の記録の10.0秒と16.0秒は資料の同じ二行を強調する。既存教材本体、索引、編集室の動作・安全性は変えない。

実装と手順：[共通の視覚ルールとAIslop校閲](../.agents/skills/html-slide-authoring/references/editorial-design.md)。配色と説明の役割の不一致、低コントラスト、重要条件の欠落、答えが離れた位置に移動する不具合を実物で検査する。正文の推敲と表示上の行は分離し、既存の日本語組版検査を維持している。

Chromium 131.0.6778.85の描画では、表紙の条件全文の下端は1280pxで413.3px、390pxで412.9px、320pxで466.5px。320×740px標準文字の初期画面内に例外条件が収まる。200%拡大では縦スクロールを維持し、最初の画面に押し込まない。正文・出典・SVG中のラベル、リンクを旧新で照合し、変更した編集欄3つは条件と答えを独立した2欄に分け、比較の問いの重複だけを取り除いた。キーワード頁の編集本文は全て同じ。両見本の全リンクと全SVGの文字列は同じである。

最終検証：書籍型259項目、両見本の日本語組版・キーワード70項目、共通配色・読取位置・背景対比37項目が合格。正文16欄・67欠落変異も確認。新設検査では同じ情報経路の注意色への反転、成立条件の非表示、比較答えの図後への移動、見出しの紙色化の4改変を検出した。通常色のHTML文字367件・41件（書籍型・キーワード型）の最小対比は各6.774:1、強制色で各13.994:1。SVG実文字は書籍型120件（通常最小5.587:1、強制色5.783:1）、キーワード型8件（通常6.839:1、強制色7.139:1）、いずれも4.5:1以上を実画面で確認。全頁の1280/390pxの旧新画面を同じ順に並べ、320px/文字200%、実A4 PDF23頁と1頁も確認した。狭幅・拡大時に文字が横にはみ出す不具合、SVGラベルの矩形衝突は検出されなかった。編集室に図を保ち、本文の編集・差分・別名保存・再読込を実行し、原本不変を確認した。実読者の読解速度・負荷・想起・色覚の個人差、実機・物理印刷・全アクセシビリティ基準は未測定または未確認である。

## 画面の表示ではなく、保存したファイルで変更を確かめる（2027-01-02 JST）

編集室には1 MiB（1,048,576バイト）の上限がある。編集欄では改行がLF一つになるが、元がCRLFだけのファイルなら保存時には二つのバイトに戻す。先頭にUTF-8の印（BOM）があればその3バイトも残す。見えている文字を数えただけでは、ファイルが収まるかは分からない。[WHATWG Encoding Standard の TextEncoder](https://encoding.spec.whatwg.org/#interface-textencoder) は文字列をUTF-8のバイト列に変換する仕様であり、編集室の上限や改行方針を定めるものではない。そこで保存に使う文字列を測り、上限ちょうどを受け入れ、1バイト超えたら拒否する。改行の混在した入力は無編集なら原本を維持し、本文を変更したときは従来どおりLFで保存する。

旧版では、上限ちょうどのBOM・CRLF原稿に半角1文字を足すと画面に反映できたのに、比較も保存もできなかった。見たまま編集でさらに長い文を拒否したときは、拒否した文字が画面だけに残った。新版では画面編集の不採用時は直前に受理した本文を表示し、ソース欄に直接入力した長すぎる原稿は消さず、短くして続けられる。採用した日本語の書き方は原因・残っているもの・直す場所を特定すること。[デジタル庁デザインシステムの入力欄の使い方](https://design.digital.go.jp/dads/components/input-text/usage/)と[W3Cのエラー修正の提案](https://www.w3.org/WAI/WCAG22/Understanding/error-suggestion.html)を参照した。[yomiyasu](https://github.com/nanaism/yomiyasu/tree/c39bffbcac7461f8d93c4f7c0c379d691ad947bc)（2026-12-24の版、MIT）の読み手中心の校閲は取り入れるが、短文化のために「どの入力を残したか」は省かない。原文や実装は転載していない。

基本見本では、画面で「午前」を直して終えず、差分から該当頁を開き直し、最後に**別名保存したファイル**の「午後」を確かめる。[OpenAIのスキル評価](https://developers.openai.com/blog/eval-skills)の成果物を検査する考え方を、ダウンロードした実バイト列の照合に適用した。[AEROの形成的評価](https://www.edresearch.edu.au/summaries-explainers/explainers/formative-assessment)は学習者の反応から次の指導を判断する教育場面の資料であり、この見本の学習効果を示す実験ではない。すべての資料の確認日は2027-01-02。人の理解・記憶や端末ごとの操作感はここでは測っていない。

図1は、直す前からあるファイルと、別名保存したファイルを区別するための対照図。ファイル名の側に「午前」「午後」を直接書き、保存後の方にチェック形を添えた。正解を色だけで示さない根拠は[W3Cの色の使用](https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html)。[ソフト操作の動画で複数の視覚的な手掛かりを比べた研究](https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2026.1795142/full)（2026年、§3–4）は音声付き動画を比べたもので、この静的な図の配色や学習効果を実証するものではない。色や点滅を増やすことは採らず、図を読まなくても判断できる図注を残した。

初稿の実PDFでは、短い二つの手順を一枚ずつに割り付け、余白にも画面の地色が付いた。紙で照合するときは同じ一枚に並ぶ方が両方を見返せるため、基本見本はA4縦一枚の練習用紙にし、印刷時の余白を白に戻した。320pxで文字を拡大すると外側の余白まで広がって数文字ずつ折り返していたため、狭い画面では余白を固定し、文字の拡大は抑えない。
