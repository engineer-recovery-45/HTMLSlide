# 配色と図解 ― 何を採り、何を採らないか

確認日：2026-12-31 JST。色を増やすことと、読み手に判断材料が増えることは別である。ここでは独自の実装方針と、その根拠の適用範囲を分ける。外部のコード・図・文章・スキルは複製しない。

## 教材の判断を変えた研究

| 本文・抄録で確認したもの | 採用すること | この研究からは言えないこと |
|---|---|---|
| [Meusel et al. (2024), The influence of content-relevant background color as a retrieval cue on learning with multimedia](https://link.springer.com/article/10.1007/s10639-024-12460-1)。ドイツ語母語話者191人を5群に割り付けた実験。背景色に関連づけるだけでは十分な想起の手掛かりにならず、測定の天井・床効果も論じている。 | 章色は道案内にとどめる。肝心の区別は概念名、形、位置、次の問いにも繰り返し使う。 | ある色を選べば日本語教材でも定着する、とはいえない。[Elliot & Maier (2014)](https://pubmed.ncbi.nlm.nih.gov/23808916/) のレビュー抄録も、境界条件・実生活への一般化に課題を指摘する。 |
| [Bali et al. (2026), Understanding the cognitive cost of multimedia learning](https://link.springer.com/article/10.1186/s41235-025-00699-2)。大学生61人を対象に音声付き教材の図の量を変えた二つの実験。情報や参加者により結果が異なる。 | 図には一つの読み取り課題を割り当てる。部品は必要なら詳しく描くが、課題に関係しない絵は減らす。 | 図の多さに最適な一律の上限や、日本語の縦読み教材での効果量は示さない。 |
| [Richter, Scheiter & Eitel (2016), Signaling text-picture relations in multimedia learning](https://www.sciencedirect.com/science/article/abs/pii/S1747938X15000664)。研究統合の公開抄録。[Mayer (2002), Multimedia Learning](https://finaid.jsu.edu/online/faculty/MULTIMEDIA%20LEARNING%20by%20Richard%20E.%20Mayer.pdf) 第V・VI節。 | 対象に名前を直結させ、図注では同じ語を使う。例：軸のそばに「検知」「警報の提供」と置き、その差と分かる括弧で結ぶ。 | 信号の有用性は事前知識などにも左右される。「鮮やかな色ほど良い」という研究ではない。 |
| [Karpicke & Roediger (2008), The critical importance of retrieval for learning](https://pubmed.ncbi.nlm.nih.gov/18276894/)。外国語語彙の想起と再学習を比べた原著の公開抄録。 | 図を見て説明するだけで終えず、別の事例でもう一度、何を手掛かりにしたか尋ねる。答えと理由を残す。 | 語彙実験の成績を、図の記憶や本教材の改善率として使えない。 |

## 2026年の研究から、手掛かりを増やす案を反証する

次の情報は2026-12-31 JSTに公開本文と該当箇所を確認した。日本語で自己学習する今回の見本を対象とする比較試験ではない。色の選択はこれらの研究から導ける単一の正解ではない。

| 原典・範囲 | 何を採るか／限界 |
|---|---|
| Schellerほか [Signals to remember: investigating the retrieval function of colors](https://link.springer.com/article/10.1007/s11423-026-10745-5)（2026-10-19、Methods/Results、スイスのドイツ語圏の生徒168名、オーロラの教材、単色/複数色と学習時/再生時の提示を比較） | 記憶や負荷に色の種類・再提示の効果は確認されなかった。色を記憶促進の仕掛けとして過信せず、意味を付け、別条件の問いを置く。色覚異常の参加者を含まない対象であり、全読者への最適色を示さない。 |
| Maほか [Effects of cueing interventions on online learning outcomes: a meta-analytic review of 40 studies](https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2026.1717604/full)（2026-03-24、Methods/Results/Discussion、2000〜2025年の40研究・5,049名） | 手掛かりによる改善の平均傾向はあるが、対象・媒体・手掛かりの種類で差があり、社会的+視覚的な手掛かりの組では悪化も報告された。著者の対象は主にオンライン学習の教材。静的日本語HTMLの色・矢印だけで同じ効果量が出るとは言わず、競合する信号を減らす。 |
| Engel-Hermann・Skulmowski [Visual cues as perceptual load](https://www.sciencedirect.com/science/article/pii/S2211949326000141)（2026-06、大学生191名、解剖学の視覚化の静止/限定操作と境界の手掛かり） | 静止画像では手掛かりが有益だったが、限定的に動かせる条件では手掛かりが記憶を妨げた結果もある。役に立つと感じることと得点は別。操作・境界・強調の追加は必要なときだけ比較し、静止画で済む場合は残す。 |
| W3C [COGA 4.2.3](https://www.w3.org/TR/coga-usable/#use-a-consistent-visual-design-pattern)（2021-04-29 Working Group Note）、[WCAG 視覚的提示の解説](https://www.w3.org/WAI/WCAG22/Understanding/visual-presentation.html)、デジタル庁 [カラーの概要](https://design.digital.go.jp/dads/foundations/color/)（β版v2.18.5、2026-08-05更新） | 位置・見出し・色の役割を一貫させる。図・テキストを別の背景色で見たコントラストを計測する。和文40字は行長点検の目安として使う。COGAは認知アクセシビリティの補足ガイド、視覚的提示はAAAの設定手段を含む基準、デジタル庁は公的Web設計の指針である。教材の認知負荷の実測・全規格適合を意味しない。 |

心理学の名前を借りた特定色の記憶増強、万人が一度で理解する規則、数値のない効果の倍率を宣伝文にしない。読み取る対象が同じなら、普通の文字と区切りで済む場合は二重の手掛かりを足さない。

## 役割色と白黒で同じ意味にする

**見本の見取り図。** [共通の視覚ルール](editorial-design.md) で紙面と書体・案内、主経路の深緑、例外や注意の朱を両型に統一した。章は番号と名称で示す。単なる第二の値や国名には注意色を割り当てない。対象を見れば区別できるように、速報には観測器、強い揺れには地中の線、記録には始点と終点を描く。常に暖色を「危険」に見立てず、個々の対象に名前を付ける。別の題材なら、この色をコピーするのではなく、原典の慣例・読者の作業に合わせて再設計する。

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


### 編集結果が古くなったことを伝える（2027-01-01 JST確認）

編集室では比較後に一文字直しても、前の「差分なし」と「更新0」が画面に残る場合があった。[W3Cの状態メッセージの解説（WCAG 2.2、Intent）](https://www.w3.org/WAI/WCAG22/Understanding/status-messages.html)は、操作結果の短い通知と結果一覧自体を区別する。[デジタル庁のボタンの使い方](https://design.digital.go.jp/dads/components/button/usage/)を参考に、比較元を選ぶ操作では何を比較するのかをボタン名にした。[W3Cの認知アクセシビリティ補足「Provide Feedback」](https://www.w3.org/WAI/WCAG2/supplemental/patterns/o4p10-status-feedback/)は、いま終わった操作の結果を明確にする設計例を示す。実装では入力が変わった最初の一回だけ、一覧を消して再比較を案内する。毎回のキー入力で結果を読み上げたり、重い比較を自動実行したりする案は採らなかった。

[OpenAIのスキル評価の実例](https://developers.openai.com/blog/eval-skills)に倣い、単にボタンの有無を見るのではなく、前後の状態を取り違える失敗を検査する。[yomiyasuの公開説明](https://github.com/nanaism/yomiyasu/blob/main/README.md)では、文を自然にしても動作・範囲を変えない点を参照した。外部のコードや文章は用いず、教材の比較練習を新しく書いた。これは操作と表示の整合を確かめる試験であり、実際の読者の理解や認知負荷の測定ではない。

## 図から先に読む人にも、同じ結論が伝わるか

[名古屋大学高等教育研究センター『研究を視覚的に伝える―学術情報デザインの基礎』増補改訂版](https://web.cshe.nagoya-u.ac.jp/publication/handbook/img/design_fundation.pdf#page=22)（遠藤潤一・斎藤芳子執筆、第2版2016年10月11日。2027年1月1日確認）。冊子40–41頁は、項目名を番号だけにしたグラフと、比較した国・期間・出典を明示したグラフを対照している。[36–39頁](https://web.cshe.nagoya-u.ac.jp/publication/handbook/img/design_fundation.pdf#page=20)では、グラフの奥行きや画像の縦横比によって、元の量や形が別物に見える例を扱う。

この手引きは研究ポスターと口頭発表の制作教材。デザインの良否を具体例で吟味するのに向くが、本教材での理解度を比較測定した研究ではない。[スライドの章の導入（冊子43頁）](https://web.cshe.nagoya-u.ac.jp/publication/handbook/img/design_fundation.pdf#page=23)は発表者の説明を前提にしている。自習用HTMLに、そのまま情報量の少なさを求めない。既存の余白・整列・役割色の規則も重ねて増やさない。

**見本での使い方。** 本文を隠し、図と図注だけで「何と何を、どの条件で比べたか」を答える。次に図形を隠し、SVGの名前・説明と近くの文章から同じ答えを作る。数値の一致だけでなく、引く順序や単位、実測か仮定かも照合する。共通の時間軸では、同じ時刻の印は同じ位置に、時間差は同じ縮尺に置く。順序が入れ替わる二事象の間に、一方向の矢印を描かない。数値を表さない模式図には不要な目盛を足さない。

[組合せ見本・図3](../../../../examples/combined-starter.html#worked)は、検知から提供までを気象庁の原表と突き合わせる実例。[図5](../../../../examples/combined-starter.html#transfer)では、受信時刻が同じでも揺れの到達順が逆になる。二つの町の値は実測ではない。速報の仕組みの出典と架空の条件を区別する。
