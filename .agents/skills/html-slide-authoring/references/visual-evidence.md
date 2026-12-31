# 配色と図解 ― 何を採り、何を採らないか

確認日：2026-12-31 JST。色を増やすことと、読み手に判断材料が増えることは別である。ここでは独自の実装方針と、その根拠の適用範囲を分ける。外部のコード・図・文章・スキルは複製しない。

## 教材の判断を変えた研究

| 本文・抄録で確認したもの | 採用すること | この研究からは言えないこと |
|---|---|---|
| [Meusel et al. (2024), The influence of content-relevant background color as a retrieval cue on learning with multimedia](https://link.springer.com/article/10.1007/s10639-024-12460-1)。ドイツ語母語話者191人を5群に割り付けた実験。背景色に関連づけるだけでは十分な想起の手掛かりにならず、測定の天井・床効果も論じている。 | 章色は道案内にとどめる。肝心の区別は概念名、形、位置、次の問いにも繰り返し使う。 | ある色を選べば日本語教材でも定着する、とはいえない。[Elliot & Maier (2014)](https://pubmed.ncbi.nlm.nih.gov/23808916/) のレビュー抄録も、境界条件・実生活への一般化に課題を指摘する。 |
| [Bali et al. (2026), Understanding the cognitive cost of multimedia learning](https://link.springer.com/article/10.1186/s41235-025-00699-2)。大学生61人を対象に音声付き教材の図の量を変えた二つの実験。情報や参加者により結果が異なる。 | 図には一つの読み取り課題を割り当てる。部品は必要なら詳しく描くが、課題に関係しない絵は減らす。 | 図の多さに最適な一律の上限や、日本語の縦読み教材での効果量は示さない。 |
| [Richter, Scheiter & Eitel (2016), Signaling text-picture relations in multimedia learning](https://www.sciencedirect.com/science/article/abs/pii/S1747938X15000664)。研究統合の公開抄録。[Mayer (2002), Multimedia Learning](https://finaid.jsu.edu/online/faculty/MULTIMEDIA%20LEARNING%20by%20Richard%20E.%20Mayer.pdf) 第V・VI節。 | 対象に名前を直結させ、図注では同じ語を使う。例：軸のそばに「検知」「警報の提供」と置き、その差と分かる括弧で結ぶ。 | 信号の有用性は事前知識などにも左右される。「鮮やかな色ほど良い」という研究ではない。 |
| [Karpicke & Roediger (2008), The critical importance of retrieval for learning](https://pubmed.ncbi.nlm.nih.gov/18276894/)。外国語語彙の想起と再学習を比べた原著の公開抄録。 | 図を見て説明するだけで終えず、別の事例でもう一度、何を手掛かりにしたか尋ねる。答えと理由を残す。 | 語彙実験の成績を、図の記憶や本教材の改善率として使えない。 |

## 役割色と白黒で同じ意味にする

**見本の見取り図。** インク色は本文と構造、青緑は今追う経路、赤土色は異なる経路・注意する境界。章色は欄外だけに置く。対象を見れば区別できるように、速報には観測器、強い揺れには地中の線、記録には始点と終点を描く。常に暖色を「危険」に見立てず、個々の対象に名前を付ける。別の題材なら、この色をコピーするのではなく、原典の慣例・読者の作業に合わせて再設計する。

本文・SVGラベルと背景は4.5:1以上をこの見本の目安とし、意味を伝える非文字図形は隣接色と3:1以上。色がなくても輪郭・形・線種・直接ラベルで区別し、実画像でも見る。[WCAG 2.2：色の使用](https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html)、[文字のコントラスト](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html)、[非文字のコントラスト](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html) を参照。全規格への適合宣言ではない。[CUD推奨配色セット](https://jfly.uni-koeln.de/colorset/index.html)と[東京都ガイドライン](https://www.fukushi.metro.tokyo.lg.jp/documents/d/fukushi/tokyouniversaldesignguideline-pdf)で扱う色は、任意の組合せが安全という意味ではない。図を見ない人も同じ判断ができるよう、[W3C WAI Complex Images](https://www.w3.org/WAI/tutorials/images/complex/) に沿って値・条件・関係を近くの本文にも書く。

## HTMLとAIの実装を比較する

| 見た実物 | 採る設計 | そのまま採らない理由 |
|---|---|---|
| [Slidev公式スキル](https://github.com/slidevjs/slidev/blob/main/skills/slidev/SKILL.md)、[出力の説明](https://github.com/slidevjs/slidev/blob/main/docs/guide/exporting.md)、[MIT](https://github.com/slidevjs/slidev/blob/main/LICENSE) | スキルの入口と詳細な参照を分け、ブラウザー画面と出力結果を別々に確かめる。 | Vueやビルド環境、クリックしないと現れない断片は、単一HTMLの静的編集・印刷には不要。 |
| [Marpit公式実装資料](https://github.com/marp-team/marpit/blob/main/docs/introduction.md)（MIT） | 本文構造と共通CSSを分離して印刷できる形にする。 | ページ全体をSVGで縮める方法はスマホの文字拡大と競合する。 |
| [reveal.js Scroll View](https://revealjs.com/scroll-view/)、[PDF](https://revealjs.com/pdf-export/)、[MIT](https://github.com/hakimel/reveal.js/blob/master/LICENSE) | 発表と縦方向の自習閲覧を区別し、PDFも別の読書環境として見る。 | JSによる起動やプラグインを教材の読解条件にしない。 |
| [OpenAI公式・Reports, PDFs, and Slide Automation](https://github.com/openai/plugins/blob/main/plugins/build-web-data-visualization/skills/reports-pdfs-and-slide-automation/SKILL.md) | 図の目的を先に決め、直接ラベルと一貫した色を使い、静的出力も確かめる。 | 記述やコードの移植はしない。今回の編集室に合う要素のみ自作する。 |

## 日次改善の採否

旧見本から、読み取りで迷う一点とそのページを選ぶ。直結ラベルを付ける、断面にする、起点の違う軸を分けるなど、**欠点を変えられる提案だけ**を試す。更新日は「最後に一次資料を読んだ日」と区別する。新しいフレームワーク・モデルの広告やスクリーンショットは学習効果の証拠にしない。本文、図注、白黒、320px、静的編集室、実PDFで同じ問いと例外に答えられるかを旧版と比べ、改善しなければ変更しない。

AIやプロンプトが変わった回は、[OpenAI「Evaluation best practices」](https://developers.openai.com/api/docs/guides/evaluation-best-practices) の「変更前後を同じタスクで比べる」という考え方を使う。見本なら、①地表・震源を指し分ける、②6秒の両端を答える、③国別の速さを比べられない理由を説明する、を同じ順に試せる。ほかの題材では答えの決まった新しい問いを作る。HTMLの試験、原典との照合、生成結果の比較、実読者への試験のうち、実施したものだけを記録する。モデル名を変えただけで品質向上とせず、有料APIや外部サービスを前提にしない。

### 数値は合っていても、別の行を引いていないか

[気象庁の能登の原表](https://www.data.jma.go.jp/eew/data/nc/pub_hist/2024/01/20240101161010/reachtime/reachtime.html)では、地震の発生を載せる表と速報を記録する表が並ぶ。発生表の先頭行と警報の提供時刻だけを結ぶと、警報が地震の前に出たように見える。見本10頁では、同じ分の二つの発生時刻を速報の検知・提供と並べ、差を示す括弧は速報の二行に限定した。行間を時間に比例させないので、そのことも図内に書く。

12月31日（2026年）に原表の対象、暫定値の表示、到達時間図の基準を照合した。[W3Cの行・列見出しの例](https://www.w3.org/WAI/tutorials/tables/two-headers/)は表の値を対応する見出しと一緒に読めるようにするもの。[複雑な図の説明](https://www.w3.org/WAI/tutorials/images/complex/)と合わせ、ここでは原表と照合できる直接ラベルと平文を選んだ。色の追加、新しいライブラリー、動画はこの取り違えを解決しない。これは編集上の判断で、理解度を測った結果ではない。
