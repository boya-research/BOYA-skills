語言：[繁體中文](README.md) | [简体中文](README.zh-CN.md) | [English](README.en.md) | [日本語](README.ja.md)

> **公開邊界**：本倉庫是 BOYA 官方 Skills 的唯一公開來源。Desktop、Website、Web、API 與產品資產維持在私有的 [BOYA Product](https://github.com/DylanChiang-Dev/BOYA-product) monorepo；Skills 不需要 BOYA 帳號即可下載與安裝。

<div align="center">

# 博雅 Boya

### 文理兼修的 AI 論文與實驗工作流

**不會寫程式，也可以用 BOYA Desktop / Codex / Claude Code / OpenCode，把一篇論文從「模糊題目」一步步推到「可以交出去」。**

<strong>AI 做苦工，你做判斷。</strong><br/>
Boya 幫你磨題、查引用、讀文獻、設計方法與實驗、判讀結果、搭大綱、修初稿、自我審查、準備口試與投稿對標；<br/>
但不替你編文獻、不代寫結論、不挑好看的結果、不幫你隱藏 AI 使用。

*A BOYA Desktop / Codex / Claude Code / OpenCode workflow for researchers in the humanities, social sciences and STEM — from vague idea to pre-registered experiment and submission-ready paper, no coding required.*

<br/>

[![Stars](https://img.shields.io/github/stars/DylanChiang-Dev/BOYA-skills?style=for-the-badge&logo=github&color=ffca28)](https://github.com/DylanChiang-Dev/BOYA-skills/stargazers)
[![Forks](https://img.shields.io/github/forks/DylanChiang-Dev/BOYA-skills?style=for-the-badge&logo=github&color=42a5f5)](https://github.com/DylanChiang-Dev/BOYA-skills/network/members)
[![License: MIT](https://img.shields.io/badge/License-MIT-4caf50?style=for-the-badge)](LICENSE)
[![Skills](https://img.shields.io/badge/skills-26-7e57c2?style=for-the-badge)](#二十六個-skill)
[![version](https://img.shields.io/badge/version-2.9.1-7e57c2?style=for-the-badge)](MEMORY.md)
[![繁體中文](https://img.shields.io/badge/繁體中文-First-e4002b?style=for-the-badge)](#)

</div>

---

如果你正在寫論文，Boya 不是要把你變成工程師，而是把指導教授、研究方法課、投稿前檢查清單裡那些「沒人一次講清楚」的步驟，拆成 agent 可以陪你走的流程。

你可以從這裡開始：

- **題目太大**：把一個模糊想法縮成可研究問題。
- **文獻太亂**：查引用真偽，整理文獻矩陣與綜述線索。
- **要做實驗**：先寫死怎麼判輸贏並鎖定預註冊，再正式跑；跑完照事先的規則如實判讀，沒通過也照寫。
- **初稿要交**：先自我審查、排引用格式、寫 AI 使用揭露，再準備口試或投稿。

简体中文与中国大陆高校使用说明见 [README.zh-CN.md](README.zh-CN.md)。English and Japanese introductions are available in [README.en.md](README.en.md) and [README.ja.md](README.ja.md). 2.6.0 起每個 skill 都能用英文叫用並以英文回覆，見下方「[用英文叫用](#-用英文叫用)」與 [GUIDE.en.md](GUIDE.en.md)。

完整使用手冊見 [GUIDE.md](GUIDE.md)：安裝後從哪裡開始、不同研究階段該用哪個 skill、templates / knowledge / evals 怎麼配合。

一句話講清楚這個倉庫在做什麼：**把指導教授腦子裡那種「看三篇文獻就知道這題能不能做」的判斷，盡量拆成明白的規則與提問，寫成你隨時叫得動的流程。** 它縮小資訊差，但不替你做研究。

## 🧭 核心信念

> ### AI 是副駕駛，不是機長。

Boya 的最高設計原則是**人類在環（human-in-the-loop）**：流程可以自動接力，但每一個「只有你能決定」的關卡都會**硬停下來等你拍板**——這也是它和「全自動論文機」的唯一分界。底下四條，都是這個原則的展開。

- **苦工外包，判斷自留。** skill 處理檢索、查核、格式、模擬提問；研究問題、方法選擇與詮釋，永遠是你的。
- **凡引用必回源。** `reference-check` 只證明文獻存在與書目相符；承重主張要再用 `claim-audit` 定位原文核對，修不修仍由你決定。外部證據：一項 2026 年 Nature 論文的對照實驗裡，把文獻檢索模組換成直接呼叫一般模型（o4-mini）後，15 份實驗提案的參考文獻平均有 44.5% 是編造的（Ghareeb et al., [doi:10.1038/s41586-026-10652-y](https://doi.org/10.1038/s41586-026-10652-y)；作者自評，特定模型下的結果）。
- **透明而非遮掩。** 全部 skill 鼓勵留痕與 AI 使用揭露，目標是品質，不是隱藏協作事實。
- **看研究類型分路，不貼文理標籤。** `boya` 開始時判斷你的結論靠什麼撐（讀材料詮釋／訪談問卷／實驗或計算），能看出來就不問；學科只決定期刊、結構與引用格式的慣例。
- **人類在環，不是一鍵跑完。** 這不是全自動論文機——流程會自己接力喚起下一步，但到「只有你能決定」的關卡就停；每一步 AI 幹活、你握方向盤。

## 🗺️ 工作流地圖

從一個念頭到一篇可以投出去的論文，二十六個 skill 各守一段，`boya` 在最上層導航。研究設計那一關不按文科理科分，而是看結論靠什麼撐：讀材料詮釋、訪談問卷走研究設計；做實驗或跑程式比結果走實驗設計與結果判讀；兩種都有就兩條都走，最後在大綱匯合：

```mermaid
flowchart TD
    Start([💡 一個念頭]) --> S1[磨題目<br/>research-question]
    S1 --> S2[找文獻<br/>literature-search→reference-check]
    S2 --> S3[讀文獻<br/>literature-analysis]
    S3 --> SF[理論框架<br/>theoretical-framework]
    SF --> S4[研究設計<br/>research-design]
    S3 -.實驗型研究.-> SE[實驗設計與預註冊<br/>experiment-design]
    SE --> SR[實驗紀錄與結果判讀<br/>experiment-analysis]
    S4 --> S5[搭骨架<br/>paper-outline]
    SR --> S5
    S5 --> S6[寫初稿<br/>academic-revision]
    S6 --> S7[自我審查<br/>manuscript-review]
    S7 --> SC[承重主張回源<br/>claim-audit]
    SC --> S8[定稿・口試<br/>thesis-defense-prep · citation-format · bilingual-abstract]
    S8 --> S9[投稿對標<br/>journal-fit]
    S9 --> S10[倫理揭露<br/>ai-use-disclosure]
    S10 -.收到審稿意見.-> SRR[審稿回覆<br/>review-response]
    SR -.需要畫圖.-> SFG[科研圖表<br/>research-figure]
    S10 --> End([📄 可投出去的論文])
    RM{{boya<br/>全程導航書脊}} -.隨時定位你在哪.-> S1
    RM -.該喚哪個 skill.-> S5
    RM -.哪些只有你能決定.-> S10
    RR{{research-record<br/>選用專案檔案}} -.啟用後同步檢查點.-> RM
```

## 📦 二十六個 skill

> **一個入口＋二十五個專用 skill＝二十六個**。使用者只需先呼叫 `boya`，它會自動接力；熟練使用者仍可直接呼叫任何專用 skill。1.0 的真實案例證據保留，2.0 新增主張查核、選用研究檔案、批准後局部修訂與逐題新手定位；每個 skill 實際跑過哪些材料，照實記在 [`VERIFICATION.md`](VERIFICATION.md)。

### 核心 · 一階段一個

| skill | 功能 | 階段 |
|---|---|---|
| [`research-question`](skills/research-question) | 蘇格拉底式磨題：問題意識 → 有界發散 → 三問收斂（新／可行／誰在乎）→ 指導教授模擬 → 一頁研究問題簡報；只追問不給答案 | 磨題 |
| [`literature-search`](skills/literature-search) | 文獻探勘：把研究問題拆成檢索策略，用 OpenAlex / Crossref / Semantic Scholar 撈**待核候選清單**、按相關性分層；選用「先讀哪篇」出處提示（回查 CSSCI／TSSCI／北大核心／AMI核心／SSCI／A&HCI 官方名單、標版次年份，查不到標待查），交棒查核與精讀；絕不編造、查無標待人工 | 找文獻 |
| [`reference-check`](skills/reference-check) | 參考文獻查核：以公開 API 核對存在性與書目欄位，抓 DOI 貼錯、拆名與已查來源未找到；查無不判虛構 | 找文獻 |
| [`literature-analysis`](skills/literature-analysis) | 文獻精讀與矩陣：單篇四欄筆記（主張／證據／方法／可挑戰處）、跨篇對照矩陣、綜述對話地圖 | 讀文獻 |
| [`theoretical-framework`](skills/theoretical-framework) | 理論框架定錨：從文獻地圖攤候選框架（解釋什麼／理論代價／庫存支撐）、推薦分層（主框架→中介機制→實證抓手→落點）、硬 GATE 讓你拍板主框架；另有輔助框架嵌入與逆向體檢兩模式。 | 框架 |
| [`research-design`](skills/research-design) | 研究設計：方法地圖、起草訪談大綱／問卷＋人工校準、角色扮演預訪談、編碼建議（詮釋留你）、統計謬誤核驗 | 設計 |
| [`experiment-design`](skills/experiment-design) | 實驗設計與預註冊：把要證明的一句話攤成「結果偏哪邊各說什麼」、核對比的是不是同一件事、固定其他條件、配基線與上限、調與驗分開、自動評分配人工對照、先試跑量費用再鎖定 | 實驗設計 |
| [`experiment-analysis`](skills/experiment-analysis) | 實驗紀錄與結果判讀：每次正式執行一張紀錄卡、鎖定後的改動寫偏離紀錄、照預註冊判定假設、每句結論標確認性／有對照未預註冊／探索性／描述性；不利結果照報 | 實驗判讀 |
| [`paper-outline`](skills/paper-outline) | 論文骨架：選結構模式（IMRaD／綜述／思辨／政策）、長出大綱、段落論證鏈 claim–evidence–warrant（專補推理橋）；依作者材料一次起草一節，每句對到材料、缺的標待核 | 大綱 |
| [`academic-revision`](skills/academic-revision) | 學術潤稿：依舊文校準作者聲音、修改既有段落、診斷套話與空洞結構；選用 sidecar hash 與批准清單保證「只改這幾段」；主張強度校準（不慫也不吹） | 初稿 |
| [`manuscript-review`](skills/manuscript-review) | 自我審查（**模擬審查**）：一桌審稿人（方法論／領域／魔鬼代言人／主編）輪審＋誠信自查＋意見分級（必改／可辯／誤讀） | 自審 |
| [`claim-audit`](skills/claim-audit) | 主張來源查核：優先回源核對數字、因果、比較、趨勢與核心論據；定位原文、留 verdict 與 pass/review/block，不把 DOI 存在當成內容支持 | 主張查核 |
| [`thesis-defense-prep`](skills/thesis-defense-prep) | 口試準備：論文 → 簡報骨架、分層出難題（澄清／方法／理論／貢獻／陷阱）、答詢策略（含英文） | 口試 |
| [`journal-fit`](skills/journal-fit) | 投稿對標：用定稿對上目標期刊的真實作者須知或會議當屆投稿頁（含會議分支），列出 must-fix／should-fix／待補查證；不編 venue 規範與 CCF 等級、不代決定投哪裡 | 投稿 |
| [`research-figure`](skills/research-figure) | 科研圖表：依真實資料用可重跑程式畫論文圖，規劃動機例子、方法總覽、主要結果三類核心圖；交付前檢查重疊、對齊、字級；方法示意圖可用圖像模型生成但須作者逐項核對，數據圖絕不用圖像模型畫 | 圖表 |
| [`review-response`](skills/review-response) | 審稿回覆：每條意見固定編號，對到回應策略與稿件位置，寫會議 rebuttal 或期刊回覆信，最後逐條稽核有沒有漏；不編結果、只承諾作者同意且做得到的修改 | 審稿回覆 |
| [`research-code`](skills/research-code) | 研究程式與訓練：先讀既有專案、重用基線，把方法每個模組對到程式；除錯照重現、根因、最小修補、驗證；先量瓶頸再優化；不改評估與資料切分，沒跑就說沒跑 | 研究程式 |
| [`paper-watch`](skills/paper-watch) | 追新論文：依研究輪廓在叫到時掃描新論文，去重、分高中低相關、標出可能撞題；不自動排程，候選全來自真實查詢 | 追新論文 |
| [`patent-draft`](skills/patent-draft) | 論文轉專利初稿：先提醒公開時點，再把論文整理成技術交底書、權利要求書與說明書初稿；只用作者材料，不給法律意見，交專利代理人審改 | 專利 |
| [`systematic-review`](skills/systematic-review) | 系統性回顧：依 PRISMA 2020 先鎖計畫書，兩個獨立篩選者加研究者裁決，排除用固定代碼，種子研究查漏篩，流程圖數字由紀錄檔算出 | 系統性回顧 |
| [`paper-promotion`](skills/paper-promotion) | 發表後推廣：論文公開或接收後，改寫成社群長串文、部落格或公眾號長文、專案頁、講解影片講稿、程式釋出 README 或政策簡報草稿；先查公開時機，每句對到論文位置、強度不超過論文；不編連結與評價，不代發 | 推廣 |
| [`ai-use-disclosure`](skills/ai-use-disclosure) | AI 使用揭露：盤點使用 → 抄襲／代寫／輔助三分法 → 按目標機構格式生成誠實具體聲明 → 留痕自證 | 揭露 |

### 收尾 · 定稿階段

| skill | 功能 | 階段 |
|---|---|---|
| [`citation-format`](skills/citation-format) | 引用格式整理：APA／Chicago／MLA 轉換與全文統一、隨文引註↔文末清單一一對應（抓孤兒）、缺欄位標註不編造；**只管格式不驗真偽** | 格式 |
| [`bilingual-abstract`](skills/bilingual-abstract) | 中英雙語摘要：從定稿濃縮中文摘要＋英文摘要（按英文慣例重寫、非逐字翻譯）＋中英關鍵詞；只濃縮不新增、數字逐一核對 | 摘要 |

### 導航 · 書脊

| skill | 功能 | 階段 |
|---|---|---|
| [`boya`](skills/boya) | **唯一推薦入口**：第一次呼叫後自動定位、執行下一個 skill、保存檢查點；研究問題、框架、方法與取捨一律硬停等你拍板 | 導航 |
| [`research-record`](skills/research-record) | 研究專案檔案：使用者明確啟用後，保存材料指標、人工決策、未知項與 boya checkpoint；不複製全文、不自動替使用者確認決策 | 全程選用 |

## 🚀 安裝

> Boya 2.0 已更換 14 個技術 ID。從 1.x 升級時不可只覆蓋複製，否則舊目錄會與新 skill 並存、造成重複觸發；請按 [GUIDE.md 的 2.0 遷移表](GUIDE.md#boya-20-名稱遷移) 先確認並移除舊安裝副本。新使用者安裝整套後，只需從 boya 開始。

### 方式一：BOYA Desktop（推薦）

[BOYA Desktop](https://boya-website.pages.dev/zh-hant/desktop/) 是本地優先的第一方研究工作台，已把 Boya 工作流、文件、Notebook、執行紀錄與證據鏈放在同一個介面。安裝後打開研究資料夾，直接從 `boya` 開始；不用另外複製 skill。

目前公開的是 macOS Apple Silicon Preview。Windows、Intel Mac，或偏好既有 agent 的使用者，請用下方手動安裝方式。

### 方式二：請 agent 自動安裝整套 Boya

打開 Codex、Claude Code 或 OpenCode，把這句話貼進去：

```text
幫我從 https://github.com/DylanChiang-Dev/BOYA-skills 安裝全部 26 個 Boya skills，不要只安裝 reference-check。請先判斷目前的 agent 環境與可用的 skills 目錄，說明會寫入哪些路徑，等我確認後再執行。
```

常見目標路徑：

- OpenCode：當前工作區 `.opencode/skills/`
- Codex：全域 `~/.agents/skills/`；專案內 `.agents/skills/`；若使用 Codex 內建 `$skill-installer`，也可能寫入 `$CODEX_HOME/skills/`（預設常見為 `~/.codex/skills/`）
- Claude Code：全域 `~/.claude/skills/`；專案內 `.claude/skills/`

只想安裝單一技能時，才把「全部 Boya skills」改成具體 skill 名，例如 `reference-check`。

### 方式三：用安裝工具（可重複執行、保留你的修改）

部分 skill 會連到倉庫的 `knowledge/`（知識卡）與 `templates/`（範本），只複製 `skills/` 會讓這些連結失效。安裝工具會一起裝好，並在更新時保留你改過的檔案：

```bash
git clone https://github.com/DylanChiang-Dev/BOYA-skills.git
python3 BOYA-skills/scripts/install.py --target ~/.claude/skills --dry-run   # 先看會寫哪些路徑
python3 BOYA-skills/scripts/install.py --target ~/.claude/skills
```

`--target` 換成你的 agent 的 skills 目錄；知識卡與範本會放在它的上一層（例如 `~/.claude/knowledge/`）。你改過的檔案不會被覆蓋，新版另存為 `.boya-new`；新版已刪除、你也沒改過的檔案才會清掉。常見目錄（Cursor 與 Gemini CLI 依社群工具 `skills` CLI 1.10.1 的設定，2026-12-04 查）：

| Agent | 全域 | 專案內 |
|---|---|---|
| Claude Code | `~/.claude/skills` | `.claude/skills` |
| Codex | `~/.agents/skills` 或 `${CODEX_HOME:-~/.codex}/skills` | `.agents/skills` |
| OpenCode | — | `.opencode/skills` |
| Cursor | `~/.cursor/skills` | `.agents/skills` |
| Gemini CLI | `~/.gemini/skills` | `.agents/skills` |

其他支援「以 `SKILL.md` 為入口的資料夾」的 agent，把 `--target` 指到它文件寫的 skills 目錄即可。也可用社群工具 `npx skills add DylanChiang-Dev/BOYA-skills --agent <agent> --skill '*'`（2026-12-04 已確認能列出全部 skill），但它只複製 skill 目錄，知識卡與範本要另外照上面的方式補。

### 方式四：手動複製整套 skills

每個 skill 目錄只要包含 `SKILL.md` 就能被辨識。手動複製時，也把倉庫的 `knowledge/` 與 `templates/` 複製到 skills 目錄的上一層（例如 `~/.claude/knowledge/`），否則 skill 裡連到知識卡與範本的連結會失效。

**OpenCode 工作區安裝**

```bash
git clone https://github.com/DylanChiang-Dev/BOYA-skills.git

mkdir -p .opencode/skills
cp -r BOYA-skills/skills/* .opencode/skills/
```

安裝後應看到全部 26 個 Boya skills，並從 `boya` 開始。若所在環境另有全自動研究 agent，不要用它取代 Boya 的人工決策硬門。

**Codex 全域安裝（所有專案可用）**

```bash
git clone https://github.com/DylanChiang-Dev/BOYA-skills.git

mkdir -p ~/.agents/skills
cp -r BOYA-skills/skills/* ~/.agents/skills/
```

若你的 Codex 明確使用 `$CODEX_HOME/skills/` 載入技能，改用：

```bash
mkdir -p "${CODEX_HOME:-$HOME/.codex}/skills"
cp -r BOYA-skills/skills/* "${CODEX_HOME:-$HOME/.codex}/skills/"
```

**Codex 專案安裝（只給當前專案用）**

```bash
mkdir -p .agents/skills
cp -r BOYA-skills/skills/* .agents/skills/
```

裝好後在 Codex 裡可用 `$reference-check` 這類明確呼叫，也可以直接用自然語言觸發，例如：「幫我查核這份參考文獻的真偽」。

**Claude Code 全域安裝（所有專案可用）**

```bash
mkdir -p ~/.claude/skills
cp -r BOYA-skills/skills/* ~/.claude/skills/
```

**Claude Code 專案安裝（只給當前專案用）**

```bash
mkdir -p .claude/skills
cp -r BOYA-skills/skills/* .claude/skills/
```

裝好後在 Claude Code 裡直接用自然語言觸發，例如：「幫我查核這份參考文獻的真偽」。

## 🌐 用英文叫用

2.6.0 起，英文使用者不必懂中文就能用整套 Boya（實測範圍見 [`VERIFICATION.md`](VERIFICATION.md) 2026-12-13 一列）。

- **用英文叫得動**：每個 skill 的說明都有英文觸發語，例如 "check my references"、"review my paper"、"take me through my research"；`ROUTER.md` 同步列出。
- **用英文回覆**：共同前置新增語言規則，使用者用什麼語言問，就用什麼語言答；必改／可辯／誤讀、已核實／待補這類固定標記，照 [`knowledge/en/output-glossary.md`](knowledge/en/output-glossary.md) 的英文寫法。
- **英文範本與知識卡**：[`templates/en/`](templates/en) 有 17 份英文範本，[`knowledge/en/`](knowledge/en) 有英文知識卡與英文學術寫作症狀卡。
- **沒有變的**：給 agent 讀的規則主檔（`SKILL.md`、`references/`）仍只有繁體中文一份，鐵律、硬停與留痕要求在任何語言下都一樣；skill 附帶腳本的終端輸出仍是中文，由 agent 轉成英文回報。

英文說明見 [README.en.md](README.en.md) 與 [GUIDE.en.md](GUIDE.en.md)。

## 🔬 實測案例

1.0 的工作流都拿**真實研究材料**跑過、把暴露的坑寫回規則——多數用在作者自己那本碩士論文上，是一條工作流全鏈的真實示範。

Boya 不替 skill 標 Draft／Beta／Stable，改版就升版（2026-12-18 起）。之後新增的 skill 與功能跑過哪些材料、哪些還沒跑，照實記在 [`VERIFICATION.md`](VERIFICATION.md)。

| # | 案例 | 一句話戰果 |
|---|---|---|
| 001 | [reference-check 查作者碩論](examples/2026-06-12-master-thesis-case.md) | 47 筆全量查核，抓到 **3 筆 DOI 貼錯**、1 筆拆名、11 筆出處不全，附公開勘誤表 |
| 002 | [literature-analysis 整理碩論文獻](examples/2026-06-13-litmatrix-thesis-litreview.md) | 5 篇異質文獻分群做矩陣；暴露「引用語境≠主題／異質語料分群」 |
| 003 | [manuscript-review 審教學稿](examples/2026-06-13-selfreview-teaching-chapter.md) | 暴露「文稿類型錯配／證據-宣稱規模不相稱／絕對宣稱」 |
| 004 | [thesis-defense-prep 模擬碩論口試](examples/2026-06-14-defenseprep-thesis.md) | 分層出真考題；暴露「論文階段誤判／漏質性可推論性」 |
| 005 | [research-question 磨「兩岸關係」題](examples/2026-06-14-topicrefine-cross-strait.md) | 在「日台非官方安全」踩出可行性紅燈（資料閉門），示範換做法保住問題 |
| 006 | [research-design 檢視碩論設計](examples/2026-06-14-methoddesign-thesis.md) | 暴露「對象分層要想清楚／AI 扮受訪者太乖」 |
| 007 | [paper-outline 檢視碩論骨架](examples/2026-06-14-outlinebuilder-thesis.md) | 暴露「完整性幻覺（齊全≠論證線）／warrant 缺席」 |
| 008 | [academic-revision 掃碩論 AI 腔](examples/2026-06-14-styletune-thesis.md) | 一本談 GenAI 的論文緒論本身讀起來像 AI 生成；暴露「AI 腔的專業偽裝」 |
| 009 | [ai-use-disclosure 處理重度 AI 協作聲明](examples/2026-06-14-aidisclosure-heavy-ai-use.md) | 暴露「重度使用時 AI 不敢說」 |
| 010 | [bilingual-abstract 生碩論中英摘要](examples/2026-06-14-abstractbilingual-thesis.md) | 抓到「官方關鍵詞中英本身不對齊／『顯著』是統計詞別照搬」 |
| 011 | [citation-format 排碩論參考文獻](examples/2026-06-14-citeformat-thesis.md) | 坐實「先驗後排——未查核清單＝錯資料的漂亮包裝」 |
| 012 | [boya（原 research-roadmap）導航完整研究工作流](examples/2026-06-14-researchroadmap-workflow.md) | 抓到最大退化「目錄朗讀機」——要依產出物倒推、非按線性順序 |
| 013 | [journal-fit 對標作者碩論與《公共行政學報》](examples/2026-06-18-venuefit-thesis-jpa.md) | 坐實「不編作者須知」與「學位論文轉期刊先判文稿類型」，作為 journal-fit 首輪實測 |
| 014 | [theoretical-framework 定錨日台半導體框架](examples/2026-06-21-framework-jasm.md) | 固化理論框架定錨：不堆框架沙拉、不編承重文獻、硬 GATE 讓研究者拍板主框架 |
| 015 | [paper-outline 搭 silicon sampling 思辨型大綱](examples/2026-06-27-outlinebuilder-silicon-sampling.md) | 正向搭骨架實測 topic-sentence 前置，撞出思辨型兩坑：讓步句冒充主題句、段主題句覆讀章論點 |
| 016 | [literature-search 中文題全鏈探勘](examples/2026-06-30-litdiscovery-genai-assessment-taiwan.md) | 中文精準題名反查命中真實 DOI，補齊「中文題探勘→候選分層→venue 待查」全鏈 |
| 017 | [theoretical-framework 台灣碳費政策分析框架](examples/2026-06-30-framework-carbon-fee-policy.md) | 補足政策分析型分流：政策問題、分析維度、評估準則、政策代價與 GATE 全跑通 |
| 018 | [journal-fit 對標 JALT 英文高教評量稿](examples/2026-06-30-venuefit-jalt-genai-assessment.md) | 核 JALT submissions page，坐實文章頁不等於作者須知、AI 揭露與 APA 7 必須回真實來源 |
| 019 | [claim-audit 查台灣碳費主張＋批准後局部修訂](examples/2026-07-14-claim-audit-carbon-fee.md) | 一筆費率 supported、一筆方法宣稱 unsupported 直接 block；只改批准的 1/3 區塊，原稿不覆蓋 |
| 020 | [research-record 續接碳費政策案例＋boya 新手走查](examples/2026-07-14-research-record-boya-onboarding.md) | 材料只存指標、決策分 pending/confirmed、未知仍 open；新手資訊已齊時不重問 |
| 021 | [experiment-design／experiment-analysis 體檢 Nature 的 AI 科研實驗](examples/2026-12-02-experiment-review-robin.md) | 抓到「提示詞相同但一邊看過前一輪實驗結果」與「提示為評分任務專寫」兩處不對齊；改寫「沒預註冊就全標探索性」過粗的規則 |

## 🧱 設計原則

- **人類在環（human-in-the-loop）**：全庫最高原則——流程會自動接力喚起下一步，但每個「只有你能決定」的關卡都硬停下來等你拍板。這是 boya 與「全自動論文機」的分界，底下其餘原則都服務於它。
- **單文件 skill**：每個 skill 一個 `SKILL.md`，看得懂、改得動，歡迎 fork 改造成你的領域版本。
- **不編造**：所有 skill 內建「查無即標註、不確定即說明」的硬規則。
- **用—磨—寫**：每個 skill 都先拿真實材料跑、把坑寫回規則，才升版號——不閉門造框架。
- **中文優先、英文可用、文理兼修**：為華語研究場景設計（含台灣學術環境的引用與政策語境），2.6.0 起可用英文叫用並以英文產出；人文社科的訪談、文本與政策研究，和理工、計算研究的實驗與評測，都有對應流程。
- **事先寫死、如實報告**：實驗先鎖定判定規則再正式跑，鎖定後的改動留偏離紀錄，沒通過的結果照寫。
- **輕量參考層**：`VERIFICATION.md` 彙總實測證據，`knowledge/` 放 venue、中文學術寫作與大型語言模型實驗的速查卡，`templates/` 放可填空論文與口試骨架；兩者各有 `en/` 英文版。
- **可驗證版本契約**：`skills-manifest.json` 固定版號、26 個技術 ID、角色與工作流順序，供 Desktop、網站與書稿同步檢查。
- **不做重型自動化框架**：不引入 `_shared/` fragments、`manifest.yaml` 分片載入、多 agent 長跑 orchestrator；除非某個 skill 真的長到不可讀，才把少量共用材料外移。

## 💬 加入討論

Bug、公開問題與功能建議請使用 [GitHub Issues](https://github.com/DylanChiang-Dev/BOYA-skills/issues)。Telegram 群維持免費交流；需要作者直接提供安裝、使用答疑與版本更新導讀，可加入 [BOYA 作者答疑群（¥199／年）](https://boya-website.pages.dev/zh-hant/community/)。Skills 本身始終依 MIT 免費提供。

## ⭐ Star 趨勢

如果這個倉庫幫到你，按顆星——讓更多卡在論文裡、身邊沒有人可商量的研究生看到它。

[![Star History Chart](https://api.star-history.com/svg?repos=DylanChiang-Dev/BOYA-skills&type=Date)](https://star-history.com/#DylanChiang-Dev/BOYA-skills&Date)

## 🏷️ 版本策略

| 版號 | 意義 |
|---|---|
| `0.0.X` | 打磨輪——任何 skill 經實測修訂一輪，尾號 +1 |
| `0.X.0` | 新 skill 發布或工作流結構調整，中號 +1 |
| `1.0.0` | 全套 skill 穩定版 |
| `2.0.0` | 直白技術 ID、博雅單入口接力、結構化模型回歸與確定性查詢工具 |
| `2.1.0` | 主張回源查核、選用研究檔案、批准後局部修訂與逐題新手路由；全套增至 17 個 skill |
| `2.2.0` | 文理兼修：新增實驗設計與預註冊、實驗紀錄與結果判讀（Draft）；博雅按研究類型分路、過關清單與獨立核對；大型語言模型實驗檢查卡；全套增至 19 個 skill |
| `2.3.0` | 寫論文工具鏈：新增審稿回覆、科研圖表、研究程式、追新論文、系統性回顧、論文轉專利初稿六個 skill（Draft）；大綱可依作者材料一次起草一節；會議稿審查、投稿檔檢查、全文一致性與 LaTeX 檢查等工具；寫論文用的 10 個 skill 通過模型實測；安裝工具與隱私檢查；全套增至 25 個 skill |
| `2.4.0` | 主張強度校準：學術潤稿可雙向檢查說太弱與說過頭、比對原稿與改稿、全文逐節盤點；審稿回覆、雙語摘要、自我審查、投稿對標與大綱補相應規則；實驗設計管線校準、結果歸因檢查、修稿與驗收分開、查核分層結論（皆 Draft） |
| `2.5.0` | 科研圖表範本庫：36 個原創圖表範本（8 個另有 R 版，附示範資料與預覽）、選圖前先摸清資料、兩種畫法比較、最終寬度字級換算與圖集清單對帳（皆 Draft）；新增 Best-Paper-Writing-Skill 借鑑評估 |
| `2.6.0` | 英文叫用：25 個 skill 加英文觸發語，共同前置新增語言規則（使用者用什麼語言就用什麼語言回覆）；新增英文固定標記對照、17 份英文範本、英文知識卡與英文學術寫作症狀卡；英文路由小測驗與每個 skill 一個英文案例；四語 README 對齊、新增英文使用手冊（皆 Draft） |
| `2.7.0` | 取消 Draft／Beta／Stable 驗證狀態，改版就升版，跑過什麼照實記在驗證紀錄；投稿對標新增公開 LaTeX 原始檔前清理檢查（藏起來的段落、作者批註、舊檔、`.git`）；科研圖表的檢查工具加查整張點陣圖、四周空白與圖中字比圖說小太多 |
| `2.8.0` | 新增發表後推廣（論文公開後起草社群貼文、部落格、專案頁、講稿與程式說明，先查公開時機、主張不超過論文、不代發），全套增至 26 個 skill；選用的 ML 會議風格包（寫作檢查與作圖樣式，只給建議）；主張查核加長稿逐段查核 |
| `2.9.0` | 新增成果紀錄：用程式畫圖、做表時，旁邊自動留一份紀錄，記下指令、資料與程式的雜湊、套件版本，之後可核對哪個檔案變過；新增交付前查錯：依序核對成果紀錄、數字、圖表、引文與原始材料、引用真偽、來源是否支持主張，只列問題、不改檔案 |
| `2.9.1` | 用兩個模型實跑交付前查錯後的修正：查錯一輪只交清單、百分比要寫出算式才算核對、查詢快取不再寫進研究資料夾、跑程式做表時會自動留成果紀錄且不重複使用者貼出的密碼 |

每個版本打 git tag，CHANGELOG 記在 [`MEMORY.md`](MEMORY.md#changelog)。

## 📄 授權與致謝

**MIT License**（版權人 Dylan Chiang 蔣濤）——可自由使用、修改、再發布（含商用），保留版權聲明即可。

工作流思路受以下公開項目與研究啟發，特此致謝：

- [**academic-research-skills**](https://github.com/Imbad0202/academic-research-skills)（ARS）—— 誠信閘門與引用核驗的理念方向
- [**Supervisor-Skills**](https://github.com/HKUSTDial/Supervisor-Skills)（HKUST）—— 把導師判斷編碼成 skill、投稿前自審（模擬審查）的立意
- [**RW Research Skill**](https://github.com/rolandwonglonam/rw-research-skill)（Roland Wayne）—— 研究狀態檔案、主張回源查核、hash 局部修訂與逐題新手路由的理念啟發；Boya 依自身人類在環邊界與 MIT 規範原創重寫，未複製其 Apache-2.0 文字或程式
- **The AI Scientist**（Lu et al., 2024, [arXiv:2408.06292](https://arxiv.org/abs/2408.06292), Sakana AI）—— 全自動化研究的失敗模式
- **Zhao et al.（2026）** —— 對幻覺引用的大規模實證
- [**EvoScientist**](https://github.com/EvoScientist/EvoScientist)（Apache-2.0）—— 「先定驗收清單、由獨立檢查者核對、最多重做三輪」與「從用過的經驗整理技能修改提案、人批准才生效」兩個做法的理念啟發；Boya 依人類在環邊界原創重寫，未複製其文字或程式
- **Gottweis et al.（2026）**, *Accelerating scientific discovery with Co-Scientist*, Nature, [doi:10.1038/s41586-026-10644-y](https://doi.org/10.1038/s41586-026-10644-y) —— 候選兩兩辯論比較並交換順序以減少位置偏差、研究者的想法一起參賽，以及把假設拆成前提逐條驗證的做法
- **Ghareeb et al.（2026）**, *A multi-agent system for automating scientific discovery*, Nature, [doi:10.1038/s41586-026-10652-y](https://doi.org/10.1038/s41586-026-10652-y) —— 拿掉文獻檢索後參考文獻大量編造的對照證據、AI 代跑多步分析的正確率限制，以及與一般現成工具同場比較的做法
- **Aygün et al.（2026）**, *An AI system to help scientists write expert-level empirical software*, Nature, [doi:10.1038/s41586-026-10658-6](https://doi.org/10.1038/s41586-026-10658-6) —— 大量自動搜尋版本時另留測試資料、排除評分資訊洩漏的做法
- [**academic-claim-calibration**](https://github.com/Qin-jiahao/academic-claim-calibration)（Qin-jiahao，MIT）與其上游 [**anti-defensive-writing-Skill**](https://github.com/Adkid-Zephyr/anti-defensive-writing-Skill)、[**oral-paper-skill**](https://github.com/Adkid-Zephyr/oral-paper-skill)（Adkid-Zephyr）—— 主張強度雙向校準、逐句處理標記、原稿／改稿強度比對的理念啟發；Boya 原創重寫，不採上游「換評價維度、不說輸」等選擇性報告做法
- **Nam, Yoon, et al.（2026）**, *ScientistTwo: Pioneering the Human Knowledge Frontier with Autonomous AI*, [arXiv:2609.19644](https://arxiv.org/abs/2609.19644)（Google Cloud AI Research）—— 用公開模型校準評估流程、提升要歸到提出的設計而非通用技巧、修稿用與驗收用的審讀分開、完整性稽核分層的做法；其全自動閉環流程與 Boya 的人類在環原則相反，不採用
- [**vivid-illustration-skill**](https://github.com/yjz211/vivid-illustration-skill)（yjz211）—— 選圖前先看資料、先比兩種畫法、統計圖層要有資料依據、以最終寬度換算字級、修圖最多三輪、架構圖出兩個候選交作者選等繪圖做法的理念啟發；對方授權禁止衍生作品，Boya 只借方法、原創撰寫，未複製、翻譯或改寫其文字、程式、範本、色板與素材
- [**FriendsDontLetFriends**](https://github.com/cxli233/FriendsDontLetFriends)（Chenxin Li，MIT）—— 「哪些圖不要這樣畫、該改用什麼」的選圖檢查（平均差不要只用長條、小樣本不畫小提琴、單向資料不用發散色階、熱圖要重排並查極端值、少用圓餅圖）的理念啟發；Boya 圖表範本庫的程式、示範資料與預覽圖皆為原創
- [**writing-guide**](https://github.com/zlab-princeton-internal/writing-guide) 與 [**figure-guide**](https://github.com/zlab-princeton-internal/figure-guide)（Zhuang Liu，Princeton）—— 公開 LaTeX 原始檔前的清理檢查、向量圖與圖中字不小於圖說等畫圖規則、選用的 ML 會議風格包，以及發表後推廣的理念啟發；對方無授權檔，Boya 只借思路、原創撰寫與實作，未複製其文字與範例圖
- [**Claude Science**](https://www.anthropic.com/news/claude-science-ai-workbench)（Anthropic）—— 成果可追溯、交付前由另一雙眼睛查錯的理念啟發；只讀過官方介紹，Boya 的紀錄腳本與查錯順序表皆為原創，且只列問題、不自動改稿
- [**彭思達公開研究筆記**](https://pengsida.notion.site/c1a22465a0fa4b15a12985223916048e) —— 論文段落寫作方法（主題句前置、反向大綱）的理念啟發；僅借鑑方法理念，規則與行文原創重寫

> 僅借鑑理念方向與問題意識，**提示語、結構、案例全部原創自製**——零內容轉述、不抄 prompt、不用截圖。這份分寸，也是本庫堅持的學術誠信。
