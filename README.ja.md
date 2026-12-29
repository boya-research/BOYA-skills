言語: [繁體中文](README.md) | [简体中文](README.zh-CN.md) | [English](README.en.md) | [日本語](README.ja.md)

> **公開範囲**：このリポジトリは BOYA 公式 Skills の唯一の公開ソースです。Desktop、Website、Web、API、製品アセットは非公開の [BOYA Product](https://github.com/DylanChiang-Dev/BOYA-product) monorepo で管理しています。Skills は BOYA アカウントなしでダウンロード・インストールできます。

<div align="center">

# Boya 博雅

### 文系・理系を問わない AI 論文・実験ワークフロー

**コードを書かなくても、BOYA Desktop / Codex / Claude Code / OpenCode で、論文を「ぼんやりしたテーマ」から「提出できる状態」まで一歩ずつ進められます。**

<strong>AI が作業を担い、あなたが判断する。</strong><br/>
Boya はテーマの絞り込み、引用確認、文献読解、方法と実験の設計、結果の判読、アウトライン作成、初稿修正、自己レビュー、口頭試問・投稿準備を手伝います。<br/>
ただし、文献の捏造、結論の代筆、見栄えのよい結果だけを選ぶこと、AI 利用の隠蔽には加担しません。

*A BOYA Desktop / Codex / Claude Code / OpenCode workflow for researchers in the humanities, social sciences and STEM — from vague idea to pre-registered experiment and submission-ready paper, no coding required.*

<br/>

[![Stars](https://img.shields.io/github/stars/DylanChiang-Dev/BOYA-skills?style=for-the-badge&logo=github&color=ffca28)](https://github.com/DylanChiang-Dev/BOYA-skills/stargazers)
[![Forks](https://img.shields.io/github/forks/DylanChiang-Dev/BOYA-skills?style=for-the-badge&logo=github&color=42a5f5)](https://github.com/DylanChiang-Dev/BOYA-skills/network/members)
[![License: MIT](https://img.shields.io/badge/License-MIT-4caf50?style=for-the-badge)](LICENSE)
[![Skills](https://img.shields.io/badge/skills-26-7e57c2?style=for-the-badge)](#-26-個の-skill)
[![version](https://img.shields.io/badge/version-2.9.1-7e57c2?style=for-the-badge)](MEMORY.md)
[![日本語](https://img.shields.io/badge/日本語-Aligned-e4002b?style=for-the-badge)](#)

</div>

---

論文を書いているなら、Boya はあなたをエンジニアに変えようとしているのではありません。指導教員、研究方法の授業、投稿前チェックリストにある「誰も一度に全部は説明してくれない」ステップを、agent が一緒に歩けるプロセスに分解します。

ここから始められます：

- **テーマが広すぎる**：漠然としたアイデアを研究可能な問いに絞り込む。
- **文献が散らかっている**：引用の真偽を確認し、文献マトリクスとレビューの筋道を整理する。
- **実験をする**：勝ち負けの判定方法を先に書いて事前登録をロックしてから本番を走らせる。終わったら事前のルールどおりに正直に判読し、通らなかった結果もそのまま書く。
- **初稿の締切が近い**：自己レビュー、引用形式の整理、AI 利用説明を先に済ませ、口頭試問や投稿に備える。

メインの README は繁体字中国語です：[README.md](README.md)。简体中文版は [README.zh-CN.md](README.zh-CN.md)、English は [README.en.md](README.en.md)。2.6.0 からすべての skill を英語で呼び出し、英語で回答を受け取れます。下の「[英語で使う](#-英語で使う)」と [GUIDE.en.md](GUIDE.en.md) をご覧ください。

詳しい使用ガイドは [GUIDE.md](GUIDE.md)（中国語）と [GUIDE.en.md](GUIDE.en.md)（英語）をご覧ください：インストール後どこから始めるか、研究段階ごとにどの skill を使うか、templates / knowledge / evals の組み合わせ方。

一言でこのリポジトリの目的を説明すると：**指導教員の頭の中にある「論文を 3 本読めばこのテーマが成立するか分かる」という判断を、できるだけ明確なルールと問いかけに分解し、いつでも呼び出せるプロセスとして書き起こすこと。** 情報格差を縮めますが、あなたの代わりに研究はしません。

## 🧭 基本方針

> ### AI は副操縦士であり、機長ではない。

Boya の最上位の設計原則は**ヒューマン・イン・ザ・ループ（human-in-the-loop）**です。ワークフローは自動的に次のステップへ引き継げますが、「あなたにしか決められない」関門では必ず**ハードストップしてあなたの判断を待ちます**。これが「全自動論文生成機」との唯一の境界線です。以下はすべてこの原則の展開です。

- **作業は AI、判断は人間。** skill は検索、確認、形式整理、模擬質問を処理します。研究課題、方法の選択、解釈は常にあなたのものです。
- **引用は必ず原典に戻る。** `reference-check` は文献の実在と書誌の一致を示すだけです。論拠となる主張は `claim-audit` で原文の該当箇所と照合し、直すかどうかはあなたが決めます。外部の証拠：2026 年の Nature 論文の対照実験では、文献検索モジュールを一般モデル（o4-mini）の直接呼び出しに置き換えると、15 件の実験提案の参考文献のうち平均 44.5% が捏造でした（Ghareeb et al., [doi:10.1038/s41586-026-10652-y](https://doi.org/10.1038/s41586-026-10652-y)；著者による評価、特定モデルでの結果）。
- **隠すのではなく説明する。** すべての skill は記録を残すことと AI 利用の開示を推奨します。目的は品質であり、協力の事実を隠すことではありません。
- **研究のタイプで分岐し、文系・理系のラベルは貼らない。** `boya` は最初に、結論が何に支えられているか（資料の解釈／インタビュー・質問紙／実験や計算）を判断し、分かる場合は尋ねません。分野は雑誌、構成、引用形式の慣行だけを左右します。
- **ヒューマン・イン・ザ・ループ、ワンクリックではない。** これは全自動論文生成機ではありません。ワークフローは次のステップを自動的に呼び出しますが、「あなたにしか決められない」関門で止まります。各ステップで AI が作業し、あなたが舵を握ります。

## 🗺️ ワークフローマップ

一つのアイデアから投稿可能な論文まで、26 個の skill がそれぞれ一区間を担当し、`boya` が最上層でナビゲートします。研究設計の関門は文系・理系では分けず、結論が何に支えられるかで分けます。資料の解釈やインタビュー・質問紙は研究設計へ、実験やプログラムで結果を比べる研究は実験設計と結果判読へ。両方ある場合は両方を通り、アウトラインで合流します：

```mermaid
flowchart TD
    Start([💡 一つのアイデア]) --> S1[テーマを磨く<br/>research-question]
    S1 --> S2[文献を探す<br/>literature-search→reference-check]
    S2 --> S3[文献を読む<br/>literature-analysis]
    S3 --> SF[理論枠組み<br/>theoretical-framework]
    SF --> S4[研究設計<br/>research-design]
    S3 -.実験型の研究.-> SE[実験設計と事前登録<br/>experiment-design]
    SE --> SR[実験記録と結果判読<br/>experiment-analysis]
    S4 --> S5[骨組みを作る<br/>paper-outline]
    SR --> S5
    S5 --> S6[初稿を書く<br/>academic-revision]
    S6 --> S7[自己レビュー<br/>manuscript-review]
    S7 --> SC[論拠となる主張を原典で確認<br/>claim-audit]
    SC --> S8[最終稿・口頭試問<br/>thesis-defense-prep · citation-format · bilingual-abstract]
    S8 --> S9[投稿先との照合<br/>journal-fit]
    S9 --> S10[倫理と開示<br/>ai-use-disclosure]
    S10 -.査読コメントが届く.-> SRR[査読への回答<br/>review-response]
    SR -.図が必要.-> SFG[研究図表<br/>research-figure]
    S10 --> End([📄 投稿できる論文])
    RM{{boya<br/>全行程をナビゲートする背骨}} -.今どこにいるかを特定.-> S1
    RM -.どの skill を呼ぶか.-> S5
    RM -.あなたにしか決められないこと.-> S10
    RR{{research-record<br/>任意のプロジェクトファイル}} -.有効化後にチェックポイントを同期.-> RM
```

## 📦 26 個の skill

> **入口 1 つ＋専用 skill 25 個＝26 個**。まず `boya` を呼ぶだけで自動的に引き継がれます。慣れた利用者は専用 skill を直接呼ぶこともできます。1.0 の実例による証拠は保持しています。2.0 で主張の照合、任意の研究ファイル、承認後の部分修正、一問ずつの初心者案内を追加し、各 skill が実際にどの材料で実行されたかは、ありのまま [`VERIFICATION.md`](VERIFICATION.md) に記録しています。

### コア · 一段階に一つ

| skill | 内容 | 段階 |
|---|---|---|
| [`research-question`](skills/research-question) | ソクラテス式のテーマ絞り込み：問題意識 → 範囲を区切った発散 → 三問による収束（新しいか／実行可能か／誰が気にするか）→ 指導教員シミュレーション → 1 ページの研究課題ブリーフ。問いかけるだけで答えは与えない | テーマ |
| [`literature-search`](skills/literature-search) | 文献探索：研究課題を検索戦略に分解し、OpenAlex / Crossref / Semantic Scholar から**要確認の候補リスト**を集めて関連度で層別。任意で「先に読むべきもの」の出典ヒント（公式リストと版年を照合、見つからなければ要確認）。確認と精読へ引き継ぐ。捏造はしない | 文献探索 |
| [`reference-check`](skills/reference-check) | 参考文献確認：公開 API で実在性と書誌項目を照合し、DOI の貼り間違い、著者名の分割ミス、検索元で未発見の記録を示す。未発見だけで捏造とは判定しない | 文献探索 |
| [`literature-analysis`](skills/literature-analysis) | 精読とマトリクス：1 本ごとの四欄ノート（主張／証拠／方法／反論可能点）、複数論文の比較マトリクス、レビューのための対話マップ | 文献読解 |
| [`theoretical-framework`](skills/theoretical-framework) | 理論枠組みの確定：文献地図から候補枠組みを並べ（何を説明するか／理論的コスト／手元の裏付け）、階層を推奨（主枠組み→媒介メカニズム→実証の手がかり→着地点）、主枠組みはハード GATE であなたが決める | 枠組み |
| [`research-design`](skills/research-design) | 研究設計：方法マップ、インタビューガイド・質問紙の起草と人による調整、ロールプレイによる予備インタビュー、コーディング案（解釈はあなた）、統計上の誤りの確認 | 設計 |
| [`experiment-design`](skills/experiment-design) | 実験設計と事前登録：証明したい一文を「結果がどちらに傾いたら何と言うか」に展開し、同じものを比べているかを確認し、他の条件を固定し、ベースラインと上限を置き、調整と検証を分け、自動採点に人手の対照を付け、試走で費用を測ってからロックする | 実験設計 |
| [`experiment-analysis`](skills/experiment-analysis) | 実験記録と結果判読：本番実行ごとに記録カード 1 枚、ロック後の変更は逸脱記録に、事前登録に照らして仮説を判定、結論ごとに確認的／対照あり未登録／探索的／記述的を付す。不利な結果もそのまま報告 | 実験判読 |
| [`paper-outline`](skills/paper-outline) | 論文の骨組み：構成（IMRaD／レビュー／理論的議論／政策）を選び、アウトラインを育て、段落ごとの claim–evidence–warrant の連鎖を作る。著者の材料から一度に一節だけ起草でき、各文を材料に対応させ、不足は明示 | アウトライン |
| [`academic-revision`](skills/academic-revision) | 学術的な推敲：過去の文章から著者の声を較正し、既存の段落を直し、決まり文句や空疎な構造を診断。任意で sidecar ハッシュと承認リストにより「この段落だけ直す」を保証。主張の強さの双方向較正 | 初稿 |
| [`manuscript-review`](skills/manuscript-review) | 自己レビュー（**模擬査読**）：査読者のテーブル（方法論／分野／悪魔の代弁者／編集長）が順に審査し、誠実性の自己点検と意見の等級付け（必修／議論可／誤読）を行う | 自己レビュー |
| [`claim-audit`](skills/claim-audit) | 主張と出典の照合：数値、因果、比較、傾向、中核となる論拠を優先して原典に戻る。原文の位置を特定し、verdict と pass/review/block を残す。DOI の存在を内容の支持とは見なさない | 主張照合 |
| [`thesis-defense-prep`](skills/thesis-defense-prep) | 口頭試問の準備：論文 → スライドの骨組み、層別の難問（確認／方法／理論／貢献／落とし穴）、応答の戦略 | 口頭試問 |
| [`journal-fit`](skills/journal-fit) | 投稿先との照合：最終稿を目標誌の実際の執筆要領、または学会の当該回の投稿ページと照合し（学会の分岐を含む）、must-fix／should-fix／要確認を列挙。venue の規定や CCF ランクを作らず、投稿先も代わりに決めない | 投稿 |
| [`research-figure`](skills/research-figure) | 研究図表：実データから再実行可能なコードで論文の図を描き、動機の例・手法の概観・主要結果の三種の中核図を計画。納品前に重なり・整列・文字サイズを点検。手法の模式図は画像モデルで生成してよいが著者が一項目ずつ確認し、データの図は画像モデルで描かない | 図表 |
| [`review-response`](skills/review-response) | 査読への回答：コメントごとに固定番号を付け、回答方針と原稿の位置に対応させ、学会の rebuttal や雑誌の回答書を書き、最後に漏れを一件ずつ点検。結果は作らず、著者が同意し実行できる修正だけを約束する | 査読回答 |
| [`research-code`](skills/research-code) | 研究コードと学習：既存プロジェクトを先に読みベースラインを再利用し、手法の各モジュールをコードに対応させる。デバッグは再現・根本原因・最小の修正・検証の順。最適化の前にボトルネックを測る。評価とデータ分割は変えず、実行していないものは実行していないと言う | 研究コード |
| [`paper-watch`](skills/paper-watch) | 新着論文の追跡：呼ばれたときに研究プロファイルに沿って新着論文を走査し、重複を除き、関連度で分け、テーマが重なりそうなものに印を付ける。自動スケジュールはせず、候補はすべて実際の検索から | 新着論文 |
| [`patent-draft`](skills/patent-draft) | 論文から特許草稿へ：公開の時期を先に注意喚起し、論文を中国の発明特許向けの技術開示書、請求項と明細書の初稿に整理。著者の材料だけを使い、法的助言はせず、弁理士の審査に回す | 特許 |
| [`systematic-review`](skills/systematic-review) | システマティックレビュー：PRISMA 2020 に沿ってプロトコルを先にロックし、独立した二名のスクリーニングと研究者の裁定、固定の除外コード、シード研究による漏れの確認、フロー図の数値は記録ファイルから算出 | システマティックレビュー |
| [`paper-promotion`](skills/paper-promotion) | 発表後の広報：論文が公開または採録された後、SNS のスレッド、ブログやニュースレター記事、プロジェクトページ、解説動画の台本、コード公開の README、政策向け要約の草稿を作る。公開の時期を先に確認し、各文を論文の位置に対応させ、論文より強く主張しない。リンクや評価を作らず、代わりに投稿しない | 広報 |
| [`ai-use-disclosure`](skills/ai-use-disclosure) | AI 利用の開示：利用の棚卸し → 剽窃／代筆／補助の三分類 → 対象機関の様式に沿った正直で具体的な声明 → 自分の証拠となる記録 | 開示 |

### 仕上げ · 最終稿の段階

| skill | 内容 | 段階 |
|---|---|---|
| [`citation-format`](skills/citation-format) | 引用形式の整理：APA／Chicago／MLA への変換と全文の統一、本文中の引用と文末リストの一対一対応（孤立項目の検出）、欠けた項目は作らずに明示。**形式だけを扱い、真偽は確認しない** | 形式 |
| [`bilingual-abstract`](skills/bilingual-abstract) | 中英二言語の要旨：最終稿から中国語要旨と英語要旨（英語の慣行で書き直し、逐語訳ではない）とキーワードを凝縮。凝縮のみで追加はせず、数値を一つずつ確認 | 要旨 |

### ナビゲーター · 背骨

| skill | 内容 | 段階 |
|---|---|---|
| [`boya`](skills/boya) | **唯一の推奨入口**：最初の呼び出しの後、自動で位置を特定し、次の skill を実行し、チェックポイントを保存。研究課題、枠組み、方法、取捨選択では必ずハードストップしてあなたの判断を待つ | ナビゲーション |
| [`research-record`](skills/research-record) | 研究プロジェクトファイル：利用者が明示的に有効にした後、材料へのポインタ、人の決定、未知の項目、boya checkpoint を保存。全文は複写せず、利用者の代わりに決定を確定しない | 全行程（任意） |

## 🚀 インストール

> Boya 2.0 では 14 個の技術 ID を変更しました。1.x から更新するときは上書きコピーだけでは不十分で、古いディレクトリが新しい skill と併存して二重に発動します。[GUIDE.md の 2.0 移行表](GUIDE.md#boya-20-名稱遷移)に従い、古いインストールを確認して削除してください。新規の利用者は一式をインストールし、`boya` から始めるだけです。

### 方法 1：BOYA Desktop（推奨）

[BOYA Desktop](https://boya-website.pages.dev/zh-hant/desktop/) はローカル優先の公式研究ワークベンチで、Boya のワークフロー、文書、Notebook、実行記録、証拠の連鎖を一つの画面にまとめています。インストール後、研究フォルダを開いて `boya` から始めます。skill を別途コピーする必要はありません。

現在公開しているのは macOS Apple Silicon Preview です。Windows、Intel Mac、または既存の agent を使いたい方は、下の手動の方法を使ってください。

### 方法 2：agent に Boya 一式のインストールを依頼する

Codex、Claude Code、OpenCode を開き、次の文を貼り付けます：

```text
https://github.com/DylanChiang-Dev/BOYA-skills から Boya skills を 26 個すべてインストールしてください。reference-check だけではありません。まず現在の agent 環境と利用可能な skills ディレクトリを判断し、書き込むパスを説明して、私が確認してから実行してください。
```

よくある書き込み先：

- OpenCode：現在のワークスペースの `.opencode/skills/`
- Codex：グローバル `~/.agents/skills/`、プロジェクト内 `.agents/skills/`。Codex 内蔵の `$skill-installer` を使う場合は `$CODEX_HOME/skills/`（既定では多くの場合 `~/.codex/skills/`）に書き込むこともあります
- Claude Code：グローバル `~/.claude/skills/`、プロジェクト内 `.claude/skills/`

単一の skill だけを入れたいときに限り、「26 個すべて」を具体的な skill 名（例：`reference-check`）に変えてください。

### 方法 3：インストーラを使う（繰り返し実行でき、あなたの変更を保持）

一部の skill はリポジトリの `knowledge/`（ナレッジカード）と `templates/`（テンプレート）にリンクしており、`skills/` だけをコピーするとリンクが切れます。インストーラは英語版（`knowledge/en/`、`templates/en/`）も含めて一緒に入れ、更新時にはあなたが変更したファイルを保持します：

```bash
git clone https://github.com/DylanChiang-Dev/BOYA-skills.git
python3 BOYA-skills/scripts/install.py --target ~/.claude/skills --dry-run   # 書き込むパスを先に確認
python3 BOYA-skills/scripts/install.py --target ~/.claude/skills
```

`--target` はお使いの agent の skills ディレクトリに置き換えます。ナレッジカードとテンプレートはその一つ上の階層（例：`~/.claude/knowledge/`）に置かれます。あなたが変更したファイルは上書きされず、新版は `.boya-new` として保存されます。新版で削除され、あなたも変更していないファイルだけが掃除されます。よくあるディレクトリ（Cursor と Gemini CLI はコミュニティツール `skills` CLI 1.10.1 の設定に基づく、2026-12-04 確認）：

| Agent | グローバル | プロジェクト内 |
|---|---|---|
| Claude Code | `~/.claude/skills` | `.claude/skills` |
| Codex | `~/.agents/skills` または `${CODEX_HOME:-~/.codex}/skills` | `.agents/skills` |
| OpenCode | — | `.opencode/skills` |
| Cursor | `~/.cursor/skills` | `.agents/skills` |
| Gemini CLI | `~/.gemini/skills` | `.agents/skills` |

「`SKILL.md` を入口とするフォルダ」に対応するその他の agent では、`--target` をそのドキュメントが示す skills ディレクトリに向けてください。コミュニティツール `npx skills add DylanChiang-Dev/BOYA-skills --agent <agent> --skill '*'` も使えます（2026-12-04 に全 skill を列挙できることを確認）が、skill ディレクトリだけをコピーするため、ナレッジカードとテンプレートは上の方法で別途補ってください。

### 方法 4：skill 一式を手動でコピーする

`SKILL.md` を含む skill ディレクトリは認識されます。手動でコピーするときは、リポジトリの `knowledge/` と `templates/` も skills ディレクトリの一つ上の階層（例：`~/.claude/knowledge/`）にコピーしてください。そうしないと skill からナレッジカードやテンプレートへのリンクが切れます。

**OpenCode ワークスペースへのインストール**

```bash
git clone https://github.com/DylanChiang-Dev/BOYA-skills.git

mkdir -p .opencode/skills
cp -r BOYA-skills/skills/* .opencode/skills/
```

インストール後は 26 個すべての Boya skills が見えるはずです。`boya` から始めてください。環境に全自動の研究 agent が別にある場合、それで Boya の人による決定のハードゲートを置き換えないでください。

**Codex グローバルインストール（すべてのプロジェクトで利用可）**

```bash
git clone https://github.com/DylanChiang-Dev/BOYA-skills.git

mkdir -p ~/.agents/skills
cp -r BOYA-skills/skills/* ~/.agents/skills/
```

お使いの Codex が `$CODEX_HOME/skills/` から skill を読み込む場合は、こちらを使います：

```bash
mkdir -p "${CODEX_HOME:-$HOME/.codex}/skills"
cp -r BOYA-skills/skills/* "${CODEX_HOME:-$HOME/.codex}/skills/"
```

**Codex プロジェクトインストール（現在のプロジェクトのみ）**

```bash
mkdir -p .agents/skills
cp -r BOYA-skills/skills/* .agents/skills/
```

インストール後、Codex では `$reference-check` のように明示的に呼び出すことも、自然言語で発動することもできます。例：「この参考文献が本物か確認してください」。

**Claude Code グローバルインストール（すべてのプロジェクトで利用可）**

```bash
mkdir -p ~/.claude/skills
cp -r BOYA-skills/skills/* ~/.claude/skills/
```

**Claude Code プロジェクトインストール（現在のプロジェクトのみ）**

```bash
mkdir -p .claude/skills
cp -r BOYA-skills/skills/* .claude/skills/
```

インストール後、Claude Code では自然言語で発動します。例：「この参考文献が本物か確認してください」。

## 🌐 英語で使う

2.6.0 から、英語の利用者は中国語が分からなくても Boya 一式を使えます（検証した範囲は [`VERIFICATION.md`](VERIFICATION.md) の 2026-12-13 の行）。

- **英語で呼び出せる**：各 skill の説明に英語のトリガーフレーズ（例："check my references"、"review my paper"、"take me through my research"）を加え、`ROUTER.md` にも列挙しました。
- **英語で回答する**：共通の前置きに言語ルールを追加しました。利用者が書いた言語で回答します。Must fix／Debatable／Misreading や Verified／To be supplied などの固定ラベルは [`knowledge/en/output-glossary.md`](knowledge/en/output-glossary.md) の英語表記に従います。
- **英語のテンプレートとナレッジカード**：[`templates/en/`](templates/en) に英語テンプレート 17 点、[`knowledge/en/`](knowledge/en) に英語のナレッジカードと英語学術文の症状カードがあります。
- **変わらないもの**：agent が読むルール本体（`SKILL.md`、`references/`）は繁体字中国語の一系統だけで、鉄則、ハードストップ、記録を残す要件はどの言語でも同じです。skill 付属スクリプトの端末出力は中国語のままで、agent が英語に直して報告します。

日本語での呼び出しは、この版では個別に検証していません。言語ルールは「利用者の言語で回答する」ですが、固定ラベルの対照表があるのは英語だけです。

英語の説明は [README.en.md](README.en.md) と [GUIDE.en.md](GUIDE.en.md) をご覧ください。

## 🇯🇵 日本語環境で使うときの注意

この README は日本語の入口です。日本の大学院制度、各大学の様式、学会・投稿規定、研究倫理方針を完全に網羅するものではありません。

### 文献確認

`reference-check` は Crossref / OpenAlex / Semantic Scholar などの公開 API を使います。英語論文や DOI のある文献には有効ですが、日本語文献、書籍、紀要、学位論文、政府資料、新聞記事、アーカイブ資料は API だけでは確認できないことがあります。

**API で見つからないことは、文献が存在しないことを意味しません。** 日本語資料では、必要に応じて次のような経路で原典確認してください。

- CiNii Research
- J-STAGE
- IRDB
- 大学図書館の蔵書検索
- 各大学の機関リポジトリ
- 国立国会図書館サーチ
- 出版社ページ
- 政府・自治体・省庁の公式ページ

### 引用形式

引用形式の優先順位：

```text
大学・研究科・授業の指定様式 > 指導教員の指示 > 投稿先の規定 > 一般的なスタイル
```

`citation-format` は形式整理を補助しますが、大学や投稿先の正式ルールを自動で知っているわけではありません。使うときは、指定様式、投稿規定、または正しいサンプルを agent に渡してください。

### AI 利用説明

大学、授業、学会、投稿先によって AI 利用の扱いは異なり、今後も変わります。`ai-use-disclosure` を使うときは、最新の方針文を一緒に渡してください。

このリポジトリは AI 利用を正直に説明するための補助をします。AI 利用を隠す、検出を回避する、代筆を軽い校正のように見せる、といった用途は扱いません。

## 🔬 実測事例

1.0 のワークフローはすべて**実際の研究材料**で実行し、露呈した落とし穴をルールに書き戻しています。多くは著者自身の修士論文に使ったもので、ワークフロー全体の実例になっています。事例の本文は中国語です。

2026-12-18 から、Boya は skill に Draft／Beta／Stable の状態を付けず、改訂したらそのままバージョンを上げます。それ以降に追加した skill と機能が何で実行済みか、何が未実行かは、ありのまま [`VERIFICATION.md`](VERIFICATION.md) に記録しています。

| # | 事例 | 一言でいうと |
|---|---|---|
| 001 | [reference-check：著者の修士論文](examples/2026-06-12-master-thesis-case.md) | 47 件を全数確認し、**DOI の貼り間違い 3 件**、著者名の分割ミス 1 件、出典不備 11 件を検出。正誤表を公開 |
| 002 | [literature-analysis：修士論文の文献整理](examples/2026-06-13-litmatrix-thesis-litreview.md) | 異質な 5 本を群に分けてマトリクス化。「引用の文脈≠主題／異質な資料は群分け」を露呈 |
| 003 | [manuscript-review：教材原稿の審査](examples/2026-06-13-selfreview-teaching-chapter.md) | 「原稿タイプの取り違え／証拠と主張の規模の不釣り合い／絶対的な主張」を露呈 |
| 004 | [thesis-defense-prep：修士論文の模擬口頭試問](examples/2026-06-14-defenseprep-thesis.md) | 層別に本番相当の質問を作成。「論文段階の誤判定／質的研究の転用可能性の見落とし」を露呈 |
| 005 | [research-question：「両岸関係」のテーマ絞り込み](examples/2026-06-14-topicrefine-cross-strait.md) | 実行可能性の赤信号（資料が非公開）に当たり、やり方を変えて問いを守る例を示した |
| 006 | [research-design：修士論文の設計の点検](examples/2026-06-14-methoddesign-thesis.md) | 「対象の層別をよく考える／AI が演じる回答者は従順すぎる」を露呈 |
| 007 | [paper-outline：修士論文の骨組みの点検](examples/2026-06-14-outlinebuilder-thesis.md) | 「完全性の錯覚（揃っている≠論証の線）／warrant の欠落」を露呈 |
| 008 | [academic-revision：修士論文の AI 調の走査](examples/2026-06-14-styletune-thesis.md) | GenAI を論じる論文の序論そのものが AI 生成のように読めた。「AI 調の専門的な偽装」を露呈 |
| 009 | [ai-use-disclosure：重度の AI 協働の声明](examples/2026-06-14-aidisclosure-heavy-ai-use.md) | 「重度に使ったとき AI は言い出しにくい」を露呈 |
| 010 | [bilingual-abstract：修士論文の中英要旨](examples/2026-06-14-abstractbilingual-thesis.md) | 「公式キーワードの中英がそもそも対応していない／『有意』は統計用語なので安易に写さない」を検出 |
| 011 | [citation-format：修士論文の参考文献](examples/2026-06-14-citeformat-thesis.md) | 「先に確認、後で整形。未確認のリストは誤ったデータのきれいな包装」を裏付けた |
| 012 | [boya：研究ワークフロー全体のナビゲート](examples/2026-06-14-researchroadmap-workflow.md) | 最大の退行「目次の読み上げ機」を検出。線形の順ではなく成果物から逆算する |
| 013 | [journal-fit：修士論文と行政学の雑誌の照合](examples/2026-06-18-venuefit-thesis-jpa.md) | 「執筆要領を作らない」「学位論文を雑誌論文にするときはまず原稿タイプを判断」を裏付けた |
| 014 | [theoretical-framework：日台半導体研究の枠組み](examples/2026-06-21-framework-jasm.md) | 枠組み確定の手順を固めた：枠組みのサラダにしない、論拠となる文献を作らない、主枠組みはハード GATE |
| 015 | [paper-outline：silicon sampling の理論的論文](examples/2026-06-27-outlinebuilder-silicon-sampling.md) | 主題文の前置きを順方向の骨組み作りで試し、理論的議論に特有の落とし穴 2 件に当たった |
| 016 | [literature-search：中国語テーマの全工程](examples/2026-06-30-litdiscovery-genai-assessment-taiwan.md) | 中国語の正確な題名からの逆引きで実在の DOI に到達。探索→層別→venue 確認の連鎖を補った |
| 017 | [theoretical-framework：台湾の炭素料金政策](examples/2026-06-30-framework-carbon-fee-policy.md) | 政策分析の分岐を補った：政策課題、分析の次元、評価基準、政策コスト、GATE まで通した |
| 018 | [journal-fit：英語の高等教育評価論文と JALT](examples/2026-06-30-venuefit-jalt-genai-assessment.md) | JALT の submissions page を確認。記事ページは執筆要領ではなく、AI 開示と APA 7 は実際の出典に戻る必要があることを裏付けた |
| 019 | [claim-audit：台湾の炭素料金の主張＋承認後の部分修正](examples/2026-07-14-claim-audit-carbon-fee.md) | 料率 1 件は supported、方法に関する主張 1 件は unsupported で block。承認された 1/3 のブロックだけを修正し、原稿は上書きしない |
| 020 | [research-record：炭素料金の事例の再開＋boya の初心者ウォークスルー](examples/2026-07-14-research-record-boya-onboarding.md) | 材料はポインタのみ保存、決定は pending／confirmed に分け、未知は open のまま。情報が揃っていれば重ねて尋ねない |
| 021 | [experiment-design／experiment-analysis：Nature の AI 科学実験の点検](examples/2026-12-02-experiment-review-robin.md) | 公表された比較の不整合 2 件を検出。「事前登録がなければすべて探索的」という粗すぎるルールを改めた |

## 🧱 設計原則

- **ヒューマン・イン・ザ・ループ（human-in-the-loop）**：ライブラリ全体の最上位原則。ワークフローは次のステップを自動で呼び出しますが、「あなたにしか決められない」関門では必ずハードストップします。これが boya と「全自動論文生成機」の境界であり、以下の原則はすべてこれに仕えます。
- **単一ファイルの skill**：各 skill は `SKILL.md` 1 つ。読めて、直せます。あなたの分野向けに fork して作り替えることを歓迎します。
- **捏造しない**：すべての skill に「見つからなければ明示、不確かなら説明」という鉄則を組み込んでいます。
- **使う・磨く・書く**：各 skill はまず実際の材料で実行し、落とし穴をルールに書き戻してから版を上げます。机上で枠組みを作りません。
- **中国語優先、英語でも利用可、文理両対応**：中国語圏の研究場面（台湾の学術環境における引用と政策の文脈を含む）向けに設計し、2.6.0 から英語で呼び出して英語で出力できます。人文社会系のインタビュー・テキスト・政策研究にも、理工・計算系の実験と評価にも対応する手順があります。
- **事前に固定し、ありのまま報告**：実験は判定ルールをロックしてから本番を走らせ、ロック後の変更は逸脱記録に残し、通らなかった結果もそのまま書きます。
- **軽量な参照層**：`VERIFICATION.md` に実測の証拠をまとめ、`knowledge/` に venue、学術文、大規模言語モデル実験の早見カード、`templates/` に論文と口頭試問の骨組みを置きます。それぞれ `en/` に英語版があります。
- **検証可能なバージョン契約**：`skills-manifest.json` が版番号、26 個の技術 ID、役割、ワークフローの順序を固定し、Desktop、ウェブサイト、書籍原稿の同期確認に使います。
- **重い自動化フレームワークは作らない**：`_shared/` fragments、`manifest.yaml` の分割読み込み、長時間動くマルチ agent オーケストレータは導入しません。ある skill が本当に読めないほど長くなった場合に限り、少量の共有材料を外に出します。

## 💬 ディスカッションに参加

バグ、公開の質問、機能の提案は [GitHub Issues](https://github.com/DylanChiang-Dev/BOYA-skills/issues) をご利用ください。Telegram グループは無料のままです。著者から直接インストール・使い方の質問対応と新版の解説を受けたい方は、[BOYA 著者サポートグループ（年 199 人民元）](https://boya-website.pages.dev/zh-hant/community/)に参加できます。Skills 自体は常に MIT で無料です。

## ⭐ Star の推移

このリポジトリが役に立ったら、スターを付けてください。論文で行き詰まり、身近に相談相手がいない大学院生にもっと届くように。

[![Star History Chart](https://api.star-history.com/svg?repos=DylanChiang-Dev/BOYA-skills&type=Date)](https://star-history.com/#DylanChiang-Dev/BOYA-skills&Date)

## 🏷️ バージョン戦略

| バージョン | 意味 |
|---|---|
| `0.0.X` | 磨き込み：いずれかの skill を実測して改訂するたびに末尾を +1 |
| `0.X.0` | 新しい skill の公開、またはワークフロー構造の調整で中央を +1 |
| `1.0.0` | skill 一式の安定版 |
| `2.0.0` | 平易な技術 ID、boya 単一入口からの引き継ぎ、構造化したモデル回帰、決定的な検索ツール |
| `2.1.0` | 主張の出典照合、任意の研究ファイル、承認後の部分修正、一問ずつの初心者案内。全 17 skill |
| `2.2.0` | 文理両対応：実験設計と事前登録、実験記録と結果判読を追加（Draft）。boya は研究タイプで分岐し、通過チェックリストと独立した確認を導入。大規模言語モデル実験のチェックカード。全 19 skill |
| `2.3.0` | 論文執筆のツール群：査読回答、研究図表、研究コード、新着論文の追跡、システマティックレビュー、論文から特許草稿の 6 skill を追加（Draft）。アウトラインは著者の材料から一節ずつ起草可能。学会原稿の審査、投稿ファイルの点検、全文の整合性、LaTeX の点検などのツール。執筆用の 10 skill がモデル実測を通過。インストーラとプライバシー点検。全 25 skill |
| `2.4.0` | 主張の強さの較正：学術的な推敲が弱すぎる主張と強すぎる主張の双方を点検し、原稿と改稿を比較し、全文を節ごとに棚卸し。査読回答、要旨、自己レビュー、投稿先照合、アウトラインに対応するルールを追加。実験設計のパイプライン較正、結果の帰属の点検、修正用と受け入れ用の審読の分離、照合の層別の結論（いずれも Draft） |
| `2.5.0` | 研究図表テンプレート集：オリジナルの図表テンプレート 36 点（8 点は R 版あり、デモデータとプレビュー付き）、図を選ぶ前のデータ把握、二つの描き方の比較、最終幅での文字サイズ換算、図の一覧との突き合わせ（いずれも Draft）。Best-Paper-Writing-Skill の借用評価を追加 |
| `2.6.0` | 英語での呼び出し：25 個の skill に英語のトリガーフレーズを追加し、共通の前置きに言語ルール（利用者の言語で回答）を追加。英語の固定ラベル対照表、英語テンプレート 17 点、英語のナレッジカードと英語学術文の症状カード。英語のルーティング小テストと skill ごとの英語事例 1 件。四言語の README を揃え、英語の利用ガイドを追加（いずれも Draft） |
| `2.7.0` | Draft／Beta／Stable の検証状態を廃止し、改訂したらそのままバージョンを上げ、実行した内容は検証記録にありのまま記録。投稿先との照合に、LaTeX ソース公開前の整理チェック（隠した段落、著者メモ、古いファイル、`.git`）を追加。研究図表のチェックツールに、図全体のラスター画像、周囲の余白過多、図中の文字がキャプションよりかなり小さい場合の検出を追加 |
| `2.8.0` | 発表後の広報を追加（論文の公開後に SNS 投稿、ブログ、プロジェクトページ、台本、コードの README の草稿を作る。公開時期を先に確認し、論文より強く主張せず、代わりに投稿しない）。全体で 26 個の skill に。任意の ML 学会スタイルパック（執筆チェックと作図スタイル、提案のみ）。主張の照合に長い原稿の段落ごとの照合を追加 |
| `2.9.0` | 成果記録を追加：プログラムで図や表を作ると、コマンド、データとコードのハッシュ、パッケージのバージョンを記した記録が横に残り、後でどのファイルが変わったかを確認できる。提出前チェックを追加：成果記録、数値、図表、引用文と一次資料、文献の実在、出典が主張を支えるかを順に確認する。問題を挙げるだけで、ファイルは変更しない |
| `2.9.1` | 提出前チェックを 2 つのモデルで実際に試した後の修正：チェックの回は一覧だけを渡す、割合は計算式を書いて初めて確認済みとする、検索キャッシュを研究フォルダーに書かない、プログラムで表を作るときは成果記録を残し、利用者が貼ったパスワードを繰り返さない |

各バージョンに git tag を付け、CHANGELOG は [`MEMORY.md`](MEMORY.md#changelog) に記録します。

## 📄 ライセンスと謝辞

**MIT License**（著作権者 Dylan Chiang 蔣濤）：著作権表示を残せば、自由に使用・改変・再配布（商用を含む）できます。

ワークフローの考え方は、以下の公開プロジェクトと研究に触発されました。記して感謝します：

- [**academic-research-skills**](https://github.com/Imbad0202/academic-research-skills)（ARS）：誠実性ゲートと引用確認の方向性
- [**Supervisor-Skills**](https://github.com/HKUSTDial/Supervisor-Skills)（HKUST）：指導教員の判断を skill に書き起こすこと、投稿前の自己審査（模擬査読）の着想
- [**RW Research Skill**](https://github.com/rolandwonglonam/rw-research-skill)（Roland Wayne）：研究状態ファイル、主張の出典照合、ハッシュによる部分修正、一問ずつの初心者案内の着想。Boya は自らのヒューマン・イン・ザ・ループの境界と MIT の規範のもとで独自に書き直し、Apache-2.0 の文章やコードは複製していません
- **The AI Scientist**（Lu et al., 2024, [arXiv:2408.06292](https://arxiv.org/abs/2408.06292), Sakana AI）：全自動研究の失敗の型
- **Zhao et al.（2026）**：幻覚引用に関する大規模な実証
- [**EvoScientist**](https://github.com/EvoScientist/EvoScientist)（Apache-2.0）：「受け入れチェックリストを先に決め、独立した確認者が照合し、やり直しは最大三回」「使った経験から skill 修正の提案をまとめ、人が承認して初めて有効」という二つのやり方の着想。ヒューマン・イン・ザ・ループの境界のもとで独自に書き直し、文章やコードは複製していません
- **Gottweis et al.（2026）**, *Accelerating scientific discovery with Co-Scientist*, Nature, [doi:10.1038/s41586-026-10644-y](https://doi.org/10.1038/s41586-026-10644-y)：候補を二つずつ議論で比べ、順序を入れ替えて位置の偏りを減らすこと、研究者の案も同じ土俵に乗せること、仮説を前提に分けて一つずつ検証するやり方
- **Ghareeb et al.（2026）**, *A multi-agent system for automating scientific discovery*, Nature, [doi:10.1038/s41586-026-10652-y](https://doi.org/10.1038/s41586-026-10652-y)：文献検索を外すと参考文献が大量に捏造されるという対照の証拠、AI が多段階の分析を代行するときの正確さの限界、一般の既製ツールと同じ場で比べるやり方
- **Aygün et al.（2026）**, *An AI system to help scientists write expert-level empirical software*, Nature, [doi:10.1038/s41586-026-10658-6](https://doi.org/10.1038/s41586-026-10658-6)：多数の版を自動探索するときにテストデータを別に残し、採点情報の漏れを排除するやり方
- [**academic-claim-calibration**](https://github.com/Qin-jiahao/academic-claim-calibration)（Qin-jiahao，MIT）とその上流 [**anti-defensive-writing-Skill**](https://github.com/Adkid-Zephyr/anti-defensive-writing-Skill)、[**oral-paper-skill**](https://github.com/Adkid-Zephyr/oral-paper-skill)（Adkid-Zephyr）：主張の強さの双方向較正、文ごとの処理マーク、原稿と改稿の強さの比較の着想。独自に書き直し、上流の選択的報告にあたるやり方は採りません
- **Nam, Yoon, et al.（2026）**, *ScientistTwo: Pioneering the Human Knowledge Frontier with Autonomous AI*, [arXiv:2609.19644](https://arxiv.org/abs/2609.19644)（Google Cloud AI Research）：公開モデルで評価手順を較正すること、向上を汎用の技巧ではなく提案した設計に帰属させること、修正用と受け入れ用の審読を分けること、誠実性監査の層別。全自動の閉ループは Boya のヒューマン・イン・ザ・ループの原則と逆であり、採用しません
- [**vivid-illustration-skill**](https://github.com/yjz211/vivid-illustration-skill)（yjz211）：図を選ぶ前にデータを見る、二つの描き方を先に比べる、統計のレイヤーにはデータの根拠を求める、最終幅で文字サイズを換算する、図の修正は最大三回、構成図は二案を出して著者が選ぶ、といった作図のやり方の着想。先方のライセンスは派生物を禁じているため、Boya は方法だけを借り、すべて独自に書いています
- [**FriendsDontLetFriends**](https://github.com/cxli233/FriendsDontLetFriends)（Chenxin Li，MIT）：「こう描いてはいけない図と、代わりに使うべきもの」の点検の着想。Boya の図表テンプレート集のコード、デモデータ、プレビュー図はすべてオリジナルです
- [**writing-guide**](https://github.com/zlab-princeton-internal/writing-guide) と [**figure-guide**](https://github.com/zlab-princeton-internal/figure-guide)（Zhuang Liu、Princeton）：LaTeX ソース公開前の整理チェック、ベクター出力や図中の文字をキャプションより小さくしないといった作図ルール、任意の ML 学会スタイルパック、発表後の広報の着想。これらのリポジトリにはライセンスファイルがないため、Boya は考え方だけを借り、文章と実装はすべて独自に作成し、本文や例示図は複製していません
- [**Claude Science**](https://www.anthropic.com/news/claude-science-ai-workbench)（Anthropic）：成果の追跡可能性と、提出前に別の目で誤りを探すという考え方の着想元。公式紹介を読んだのみで、Boya の記録スクリプトと確認手順はすべて独自に作成し、問題を挙げるだけで原稿は自動修正しない
- [**彭思達の公開研究ノート**](https://pengsida.notion.site/c1a22465a0fa4b15a12985223916048e)：段落の書き方（主題文を先頭に、逆アウトライン）の着想。考え方だけを借り、ルールと文章は独自に書き直しています

> 借りたのは考え方の方向と問題意識だけで、**プロンプト、構成、事例はすべて独自に作成**しています。内容の言い換えも、prompt の複写も、スクリーンショットの使用もありません。この節度も、このライブラリが守る学術的誠実さです。
