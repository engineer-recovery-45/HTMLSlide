# `slide/` のHTMLを GitHub Pages で公開する手順

2026年12月30日 JST 確認。

対象：[engineer-recovery-45/HTMLSlide](https://github.com/engineer-recovery-45/HTMLSlide)。今回のGitHubリポジトリ情報の読み取りでは、公開リポジトリ（`public`）、既定ブランチ `main`、`has_pages: false` でした。Pages の有効化・公開はまだ行っていません。所有者の契約プラン、利用枠残量、将来の課金設定、実際の設定画面は未確認です。

## 1. 公開方法を選ぶ

生成スライドは `main` の `slide/YYYYMMDD_<短いスラッグ>.html` に保存します。

| 方法 | Webサイトに含まれるファイル | 個別HTMLのURL例 | 向いている場合 |
|---|---|---|---|
| A. `main` のルート | `main` の公開対象全体（スライド以外も含み得る） | `https://engineer-recovery-45.github.io/HTMLSlide/slide/20260101_review-guide.html` | 設定を簡単にし、リポジトリ内の他のファイルも公開してよい |
| B. GitHub Actionsで生成HTMLだけ | 実行時に確認済みの `slide/` のHTMLと生成した索引だけ | `https://engineer-recovery-45.github.io/HTMLSlide/slide/20260101_review-guide.html` | スライド以外をWebサイトに含めず、公開前に確認したい（推奨） |
| C. 専用 `gh-pages` ブランチのルート | 専用ブランチにコピーした配布用ファイルだけ | `slide/` を保って配置すれば上と同じ | 自分で公開用ブランチを更新したい |

上記URLはGitHub Pagesのプロジェクトサイトの既定URL規則を当てはめた例です。日付・スラッグ・実際のURLは公開後に確認してください。例のファイルは作成していません。カスタムドメインを設定した場合はそのURLを使います。

ブランチからの公開で選べる場所はブランチ直下の `/(root)` または `/docs` です。**`/slide` を公開元として直接選択することはできません。** `/docs` を選んでも `main/slide/` は公開されません。ブランチ方式もGitHub側のPagesワークフローで配信されるため、Actionsを一切使わない方式とは言えません。

根拠：[Pages公開元の設定](https://docs.github.com/ja/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site)、[PagesサイトのURL](https://docs.github.com/en/pages/getting-started-with-github-pages/what-is-github-pages)。

## 2. 公開前に確認すること

- ファイルに個人情報、機密情報、アクセスキー、社外秘などがないこと。公開リポジトリには、公開対象外のファイルであっても機密情報を置かない。Pagesの公開範囲はリポジトリの閲覧権限とは別で、通常は誰でもサイトを読める。
- HTMLの本文、画像、フォント、データの公開・再配布に必要な権利があること。出典は含めるが、出典を示せば必ず転載できるわけではない。
- 編集室での隔離表示は、保存したHTML全体の安全性を保証しない。公開するHTMLをソースでも確認し、意図しないスクリプト、外部通信、フォーム、追跡コードを取り除く。スライドをローカルブラウザーで開き、表示とリンクを確認する。
- Pages の設定には管理権限またはメンテナー権限が必要。GitHub Free は公開リポジトリでPagesを利用可能。非公開リポジトリでの利用は対象のプラン等が必要で、非公開だからサイトも非公開とは限らない。公開制限も別途確認する。
- 公開リポジトリの標準GitHubホストランナーのActions利用は無料と公式に記載されています。ただし利用条件や容量・配信上限があり、大型ランナーなどの有料利用は別。非公開・内部リポジトリではプランごとの利用枠や追加利用料金に注意する。必要時も設定・予算・利用枠を確認し、課金許可なしに有料ランナーや超過利用をしない。

根拠：[Pagesサイトの作成と公開範囲](https://docs.github.com/en/pages/getting-started-with-github-pages/creating-a-github-pages-site)、[Actionsの課金と利用](https://docs.github.com/en/actions/concepts/billing-and-usage)、[Pagesの制限](https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits)。

## 3. 方法A：`main` のルートから配信する

1. [リポジトリ](https://github.com/engineer-recovery-45/HTMLSlide) の `main/slide/` に公開したいHTMLをコミットする。サイトの入口には `index.html`、`index.md`、または `README.md` を公開元の最上位に置く。現時点ではルートに `README.md` がある。実際の入口は配信後に確認する。
2. リポジトリを開き、**Settings → Pages** へ進む。
3. **Build and deployment** の **Source** を **Deploy from a branch** にする。
4. **Branch** を `main`、フォルダを `/(root)` にして **Save** を押す。`/docs` を指定しない。
5. **Actions** タブでPagesのビルド・配信結果を確認。**Settings → Pages → Visit site** から実際のサイトURLを控え、末尾へ `slide/ファイル名.html` を追加して開く。

標準のブランチ方式はJekyllを使います。静的HTMLをそのまま扱うためJekyllを無効にしたい場合は、公開元のルートに空の `.nojekyll` を置く手順が公式にあります。その場合は必要に応じてHTML製の `index.html` を用意してください。本手順書では追加していません。

この方式では以後 `main` の対象ファイルを更新するとPages公開も更新されます。`slide/` 以外が公開対象に入り得る点、意図せず公開更新する点に注意してください。

根拠：[公開元の設定](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site)、[エントリーファイル・Jekyllの無効化](https://docs.github.com/en/pages/getting-started-with-github-pages/creating-a-github-pages-site)。

## 4. 方法B：`slide/` の生成HTMLだけをActionsで公開する（推奨）

1. 公開したいHTMLの内容を確認した上で、`main/slide/` にコミットする。Actionsの設定と利用枠、公開範囲を確認する。
2. **Settings → Pages → Build and deployment → Source** で **GitHub Actions** を選択する。Actionsを許可するリポジトリ設定と、`github-pages` 環境のデプロイ可能ブランチを `main` に制限できることを確認する。保護ルールを迂回しない。
3. 次のワークフロー例を確認した上で `.github/workflows/publish-slides.yml` として追加する場合は、別途コミットする。この例は手動起動限定であり、定期実行、pushごとの自動起動は行わない。
4. **Actions → Publish HTML slides → Run workflow** で `main` を指定して1回実行する。公開前にその時点のスライドの内容、無料枠内の実行であることを確認する。
5. `build` と `deploy` が成功したことを確認してから **Settings → Pages → Visit site** を開く。公開物は生成HTMLと索引のみで、編集室やスキル、原資料は含めない。

### 手動公開用ワークフロー例

以下はコピーして使うための例です。2026年12月30日確認時の公式ワークフロー説明に掲載されたアクションのメジャーバージョンに合わせています。移動するタグを信頼したくない場合は、採用版の完全なコミットSHAを確認して固定してください。このリポジトリにワークフローを追加・実行したわけではありません。

```yaml
name: Publish HTML slides

on:
  workflow_dispatch:

concurrency:
  group: htmlslide-pages
  cancel-in-progress: false

permissions:
  contents: read

jobs:
  build:
    if: github.ref == 'refs/heads/main'
    runs-on: ubuntu-latest
    timeout-minutes: 5
    permissions:
      contents: read
      pages: read
    steps:
      - uses: actions/checkout@v6
        with:
          persist-credentials: false
      - uses: actions/configure-pages@v5
      - name: Prepare reviewed slide files
        id: prepare
        shell: bash
        run: |
          set -euo pipefail
          shopt -s nullglob
          [[ -d slide && ! -L slide ]]
          site_dir=$(mktemp -d "$RUNNER_TEMP/htmlslide-pages.XXXXXX")
          mkdir -p "$site_dir/slide"
          printf '%s\n' '<!doctype html><html lang="ja"><meta charset="utf-8"><title>HTMLSlide</title><body><h1>HTMLSlide</h1><ul>' > "$site_dir/index.html"
          count=0
          for file in slide/*.html; do
            name=${file##*/}
            if [[ ! -f "$file" || -L "$file" || ! "$name" =~ ^[0-9]{8}_[a-z0-9]+(-[a-z0-9]+)*\.html$ ]]; then
              echo "Unexpected file in slide/: $file" >&2
              exit 1
            fi
            cp -- "$file" "$site_dir/slide/$name"
            printf '<li><a href="slide/%s">%s</a></li>\n' "$name" "$name" >> "$site_dir/index.html"
            count=$((count + 1))
          done
          test "$count" -gt 0
          printf '%s\n' '</ul></body></html>' >> "$site_dir/index.html"
          printf 'site_dir=%s\n' "$site_dir" >> "$GITHUB_OUTPUT"
      - uses: actions/upload-pages-artifact@v4
        with:
          path: ${{ steps.prepare.outputs.site_dir }}

  deploy:
    needs: build
    runs-on: ubuntu-latest
    timeout-minutes: 10
    permissions:
      pages: write
      id-token: write
    environment:
      name: github-pages
      url: ${{ steps.deployment.outputs.page_url }}
    steps:
      - uses: actions/deploy-pages@v4
        id: deployment
```

この例では、所定のファイル名を持つ `slide/*.html` を 空の一時公開ディレクトリ内の `slide/` にコピーし、リンク一覧となる `index.html` を自動生成します。対象HTMLが0件の場合、ファイル名が規則外の場合、ディレクトリやHTMLがシンボリックリンクの場合は更新せず失敗します。書式名の検査は内容の安全性を保証しません。公開する全HTMLは実行前に人が確認してください。外部素材を含まない自己完結HTMLを前提とします。

専用のPages成果物は `actions/upload-pages-artifact` が 一時公開ディレクトリだけをまとめ、`actions/deploy-pages` が配信します。デプロイに `pages: write` と `id-token: write` が必要で、`github-pages` 環境および `needs` でビルド完了と保護ルールを結び付けます。権限をむやみに拡大しないでください。

根拠：[Pagesカスタムワークフロー](https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages)、[公式 configure-pages](https://github.com/actions/configure-pages)、[公式 upload-pages-artifact](https://github.com/actions/upload-pages-artifact)、[公式 deploy-pages](https://github.com/actions/deploy-pages)。

## 5. 方法C：公開専用のブランチを更新する

公開専用ブランチを作成する権限があり、手動でのコピーを管理する場合の代替です。

1. `gh-pages` などの公開専用ブランチに、公開を確認した `slide/` とそのリンク一覧 `index.html` だけを配置。公開元のルートに必要に応じ空の `.nojekyll` を作成する。`main` 全体をそのまま公開用にコピーしない。
2. Settings → Pages → Deploy from a branch で、公開専用ブランチと `/(root)` を選択して保存。
3. 更新するたびに公開専用ブランチのファイルを見直してコミットし、配信結果を確認する。`main` へコミットするだけでは、専用ブランチの内容は更新されない。

## 6. 配信結果の確認とトラブル時

- URLは既定のプロジェクト名 `HTMLSlide` と実際のファイル名の大文字小文字・拡張子を正確に合わせる。`github.com/.../blob/main/...` はソースの閲覧URLであり、Pagesの表示URLではない。
- 公式案内では公開の反映に最大10分程度かかることがあります。これは成功や完了時刻の保証ではありません。失敗したら **Actions** の対象実行のログと **Settings → Pages** の設定を確認する。無制限の再実行を行わない。
- 404なら公開元のブランチ、フォルダ、配信したコミット、デプロイ可否、ファイル名を確認。`/slide/` 自体の索引が必要なら方法A/Cで別途 `slide/index.html` を作るか、方法Bのワークフローを見直して一時公開ディレクトリ内に生成する（例の方法Bはサイトのルート索引を生成し、生成HTML以外のファイル名を拒否する）。
- 目的外のファイルがWebサイトに含まれた場合は、公開元の停止・変更や、不要ファイルを除いた版への更新を行う前に範囲を確認する。公開後のURLのコピー、検索エンジン、他者が保存したデータまで確実に取り消せるとは限らない。
- 公開した後はサイトのルート、公開した各HTML、キーボードとスマートフォン表示、出典リンクを実ブラウザーで確認する。

根拠：[Pagesサイトの作成と公開確認](https://docs.github.com/en/pages/getting-started-with-github-pages/creating-a-github-pages-site)、[404のトラブルシューティング](https://docs.github.com/en/pages/getting-started-with-github-pages/troubleshooting-404-errors-for-github-pages-sites)。

**検証範囲：** 例のYAML構造とBash構文を確認し、架空ファイルを使った一時ディレクトリでの配布物作成（正常2ファイル、空、規則外ファイル、ファイルのシンボリックリンク、ディレクトリのシンボリックリンク）を5条件で確認しました。GitHub Actions上の実行とPages配信は未確認です。

**今回の実施範囲：** 手順書の作成のみ。Pages設定・公開・Actions定義の新設・起動・課金設定は変更していません。実際のサイトURL・デプロイ結果は未確認です。
