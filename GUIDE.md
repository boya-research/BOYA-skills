# Boya 使用手冊

> 這份手冊給「已安裝 Boya，但不知道下一句該怎麼問」的研究者。若你只是想快速了解這個專案，先看 [README.md](README.md)；若你要讓 agent 判斷該用哪個 skill，看 [ROUTER.md](ROUTER.md)。

## 1. 這套 skill 適合誰

Boya 適合正在做研究的人，文科理科都可以：大學部專題、碩博士論文、期刊投稿前整理、自我審查、口試準備都可以用。人文社科常見的訪談、問卷、文本與政策研究，以及理工與計算研究常見的對照實驗、模型評測與模擬，都有對應流程。

它特別適合三種情況：

- 你知道自己要寫論文，但不知道下一步該做什麼。
- 你手上有資料、文獻或草稿，想請 AI 幫你整理、查核、挑問題。
- 你想用 BOYA Desktop / Codex / Claude Code / OpenCode 協作研究，但不希望 AI 替你編文獻、代寫結論或越過學術倫理紅線。

Boya 不適合用來做這些事：

- 一鍵產生整篇論文。
- 讓 AI 替你決定研究問題、方法選擇或投稿目標。
- 美化不存在的引用、資料或期刊規範。
- 規避學校、期刊或指導教授對 AI 使用的揭露要求。

## 2. 安裝後第一步：先問 boya

如果你不知道該喚哪個 skill，直接從 `boya` 開始。它是唯一推薦入口：第一次呼叫後會依你手上的產物定位、執行下一個 skill，並在每輪保存檢查點。研究問題、框架、方法、論證與取捨等關卡一律停下等你拍板；你回答後會直接續跑，不必再次輸入 `boya`。完整接力需要整套 Boya，缺少下游 skill 時會明確停止並報告缺失 ID。

`boya` 定位時也會判斷兩件事，並在回覆裡說出來讓你更正：

- **研究類型**：你的結論主要靠什麼撐——讀材料詮釋、訪談問卷觀察，還是做實驗或跑程式比結果（可以複選）。它決定研究設計那一關走 `research-design` 還是 `experiment-design`，和你念文科還是理科無關：心理學實驗走實驗設計，資工的文獻綜述不用做實驗。
- **學科慣例**：例如「社會科學：APA、TSSCI」。它只影響期刊對標、論文結構與引用格式。

看得出來就不問；看不出來只問一題。還在磨題時可以先不定，最晚在進研究設計之前確定。

第一次只說「不知道從哪開始」時，`boya` 一次只問一題：先問你手上有什麼，再問這一輪想得到什麼結果。前文已說清就不重問，也不把完整 skill 清單丟給新手自選。

對話內的 `boya_checkpoint` 預設不寫檔。需要跨對話續接時，請明確說「建立研究檔案」以啟用 `research-record`；啟用後才會在人工硬門同步材料指標、決策、未知項與檢查點。

可以這樣問：

```text
我正在寫一篇關於生成式 AI 與大學生學習行為的論文，目前只有一個模糊題目。請用 boya 幫我判斷現在在哪一階段，下一步該用哪個 Boya skill。
```

或：

```text
我已經有初稿和參考文獻清單，想在交給指導教授前自查。請用 boya 幫我排一個投稿前檢查順序。
```

`boya` 的輸出通常會告訴你：

- 你現在最像哪個研究階段。
- 應該先用哪個 skill。
- 進入下一階段前，要交出什麼產出物。
- 哪些判斷不能交給 AI。

### 用英文叫用（2.6.0 起）

每個 skill 都有英文觸發語，使用者用英文提問時會用英文回覆，固定標記照 [knowledge/en/output-glossary.md](knowledge/en/output-glossary.md)。英文範本在 `templates/en/`，英文知識卡在 `knowledge/en/`。規則主檔仍是繁體中文一份，鐵律與硬停不因語言改變。英文使用者請看 [GUIDE.en.md](GUIDE.en.md)。例如：

```text
boya, I'm new to research and don't know where to start. Take me through it.
```

## Boya 2.0 名稱遷移

2.0 不保留舊 skill 目錄，避免舊、新名稱同時被載入。升級前先列出現有安裝目錄，確認沒有自訂修改；有修改先備份，再移除舊副本並複製完整 2.0 `skills/`。不可只把新目錄蓋上去。

| 1.x 舊 ID | 2.0 新 ID |
|---|---|
| `topic-refine` | `research-question` |
| `lit-discovery` | `literature-search` |
| `citation-verify` | `reference-check` |
| `lit-matrix` | `literature-analysis` |
| `framework-build` | `theoretical-framework` |
| `method-design` | `research-design` |
| `outline-builder` | `paper-outline` |
| `style-tune` | `academic-revision` |
| `self-review` | `manuscript-review` |
| `defense-prep` | `thesis-defense-prep` |
| `venue-fit` | `journal-fit` |
| `cite-format` | `citation-format` |
| `abstract-bilingual` | `bilingual-abstract` |
| `ai-disclosure` | `ai-use-disclosure` |

`boya` 的技術 ID 不變，2.0 展示名改為「博雅研究助手」。`claim-audit` 與 `research-record` 是 2.0 新增、沒有 1.x 舊 ID 的能力。完成遷移後應只看到 17 個目錄；之後新增的 `experiment-design`、`experiment-analysis` 沒有舊 ID，裝好整套共 19 個。

## 3. 從研究階段選 skill

如果你已經知道自己卡在哪裡，可以直接選對應 skill。

| 你現在想做什麼 | 優先使用 |
|---|---|
| 題目太大、太散、不知道能不能做 | `research-question` |
| 有題目、還沒文獻清單，要先找該讀哪些 paper | `literature-search` |
| 檢查參考文獻是不是真的存在 | `reference-check` |
| 核對某句數字、因果或核心論據是否被原文支持 | `claim-audit` |
| 讀幾篇文獻、整理共識與分歧 | `literature-analysis` |
| 文獻讀完，要把理論透鏡／主框架定下來 | `theoretical-framework` |
| 想研究方法、訪談大綱、問卷或資料設計 | `research-design` |
| 要做對照實驗、計算實驗、模型評測或模擬，想在正式跑之前把設計寫死 | `experiment-design` |
| 實驗跑完要整理結果、記錄中途改動、判斷結論能說到哪裡 | `experiment-analysis` |
| 搭論文章節、整理段落論證鏈 | `paper-outline` |
| 潤段落、去 AI 腔、校準成自己的文風、檢查主張說太弱或說過頭 | `academic-revision` |
| 交出去前模擬審查、找漏洞 | `manuscript-review` |
| 口試前壓簡報、練問題 | `thesis-defense-prep` |
| 寫 AI 使用揭露聲明 | `ai-use-disclosure` |
| 統一 APA / Chicago / MLA 等引用格式 | `citation-format` |
| 從定稿濃縮中英摘要與關鍵詞 | `bilingual-abstract` |
| 不確定下一步 | `boya` |
| 保存專案材料、人工決策與檢查點，以便跨對話繼續 | `research-record` |
| 投稿前對標目標期刊作者須知或會議投稿頁 | `journal-fit` |
| 依真實資料畫論文圖、方法架構圖 | `research-figure` |
| 回審稿意見、寫 rebuttal 或修改後重投回覆信 | `review-response` |
| 在研究程式專案實作方法、除錯、加速訓練 | `research-code` |
| 掃描新論文、檢查有沒有人做了一樣的題目 | `paper-watch` |
| 把論文整理成技術交底書或專利申請初稿 | `patent-draft` |
| 做系統性回顧、PRISMA 篩選或統合分析 | `systematic-review` |
| 論文公開或接收後，寫推文、部落格、專案頁或講解影片講稿 | `paper-promotion` |

若你要讓 agent 自己判斷，請它先讀 [ROUTER.md](ROUTER.md)。

## 4. 一條完整工作流怎麼跑

典型順序不是硬規定，但可以作為起點：

```text
research-question
→ literature-search
→ reference-check
→ literature-analysis
→ theoretical-framework
→ research-design（實驗型研究改走 experiment-design → experiment-analysis）
→ paper-outline
→ academic-revision
→ manuscript-review
→ claim-audit
→ citation-format / bilingual-abstract
→ ai-use-disclosure
→ thesis-defense-prep
```

如果你是從一份已經寫好的草稿開始，不需要回到第一步。可以直接從 `manuscript-review`、`claim-audit`、`citation-format`、`bilingual-abstract` 或 `ai-use-disclosure` 開始。

如果你是準備投稿，建議先跑：

```text
manuscript-review
→ reference-check
→ claim-audit
→ citation-format
→ ai-use-disclosure
→ bilingual-abstract
→ journal-fit
```

這裡的原則是：先確認論文本身、引用與揭露沒有硬傷，再拿定稿對標目標刊。不要反過來先問「這本刊要什麼」，再讓 AI 猜一份投稿規範。

## 5. templates / knowledge / evals 怎麼用

### templates/

`templates/` 是可填空骨架，不是範文。你可以把它們複製到自己的研究專案裡填寫，例如：

- `templates/paper-imrad.md`：量化或實證論文常用骨架。
- `templates/paper-思辨.md`：人文思辨型論文骨架。
- `templates/paper-政策.md`：政策分析型論文骨架。
- `templates/defense-slides.md`：口試簡報骨架。
- `templates/journal-fit-checklist.md`：投稿對標表。
- `templates/preregistration.md`：實驗預註冊骨架（含前提假設、各層加權、鎖定前檢查）。
- `templates/experiment-log.md`：實驗紀錄卡、偏離紀錄、獨立重算與更正紀錄。
- `templates/skill-lesson-proposal.md`：維護者用的經驗回寫提案。

使用模板時，請把空格填成你的真實材料；查不到的資料保留「待補」，不要請 AI 猜。每份範本在 `templates/en/` 有英文版（`paper-思辨` 對應 `paper-argument`，`paper-政策` 對應 `paper-policy`）。

### knowledge/

`knowledge/` 是輕量參考卡，用來提醒你該查什麼、怎麼分辨，而不是資料庫。

- `knowledge/venues.md`：選刊方法與帶來源、查證日期的策展期刊事實表；它不是即時完整資料庫，待補／待複查項承重前仍須回官網。
- `knowledge/zh-academic-style.md`：中文學術寫作常見問題與修法。
- `knowledge/ai-experiments.md`：用大型語言模型做評測、模擬、標註時的檢查卡（模型設定、失敗處理、模型當標註員、可能看過答案、費用額度、常見誤讀）。
- `knowledge/deliverable-check.md`：交付前查錯的順序、四類結果與報告格式，由 `claim-audit` 執行。
- `knowledge/en/`：上述知識卡的英文版、英文學術寫作症狀卡（`en-academic-style.md`）與英文固定標記對照（`output-glossary.md`）。期刊事實表只留 `knowledge/venues.md` 一份，英文卡說明怎麼讀。

### evals/

`evals/` 是給維護者和進階使用者看的回歸斷言。它回答的是：「這個 skill 之後改版時，哪些行為絕對不能退化？」

一般研究者不必先讀 `evals/` 才能使用 Boya；但如果你想 fork 這套 skill，請先讀對應 eval。

## 6. 驗證紀錄

Boya 不替 skill 標 Draft／Beta／Stable 等驗證狀態，改版就升版（2026-12-18 起）。每個 skill 實際跑過哪些材料與核對，照實記在 [VERIFICATION.md](VERIFICATION.md)；1.0 工作流的真實案例與 evidence ledger 全部保留。

其中 `journal-fit` 仍有三條特別重要的限制：

- 不憑記憶生成期刊清單、影響因子、排名、接受率或作者須知；策展資料也必須有來源與查證日期。
- 目標刊規範必須來自你提供或實際取得的原始來源；查不到就標「待補」。
- 它只指出差距，不替你決定投不投，也不代寫修改稿。

模型矩陣由維護者顯式執行，用來找回歸問題，不當作升版門檻。CI 只跑靜態契約、案例結構與離線工具測試，不自動消耗模型額度。

## 7. 誠信紅線

Boya 的底線很簡單：AI 是副駕駛，不是機長。

你可以請 AI 做：

- 查核引用是否存在。
- 整理文獻之間的主張、證據與方法。
- 幫你把訪談題、問卷題或章節骨架整理成可討論版本。
- 模擬審稿人或口試委員提出問題。
- 幫你把已存在的材料收斂成摘要、聲明或檢查清單。

你不應該請 AI 做：

- 編造不存在的文獻、資料、作者須知或期刊規範。
- 替你決定研究問題與方法選擇。
- 替你下結論，或把你沒有證據的說法寫得像已證實。
- 把 AI 使用藏起來。

凡是查不到、沒有來源、你自己也不確定的內容，都應該標「待補」或「需人工確認」。

### AI 輔助研究：工具怎麼選（2026-12-04）

借鑑 Supervisor-Skills 的 AI 輔助研究行為規則（只借方法）。Boya 不推薦特定商業產品；依工作類型選工具，並記得所有 AI 產出都要你本人核對：

| 工作 | 適合的工具類型 | Boya 對應 | 你要親自做的事 |
|---|---|---|---|
| 寫程式、除錯、跑實驗 | 程式編輯器內的 AI 助手、命令列 agent | `research-code` | 讀過並測過每段程式；實驗範圍與預算由你定 |
| 數據圖 | 可重跑的繪圖程式（Python、R） | `research-figure` | 確認資料與比較條件正確 |
| 示意圖、架構圖 | 向量繪圖軟體、Draw.io；圖像模型只當草稿 | `research-figure` | 逐項核對每個方塊與箭頭 |
| 潤稿 | 對話式模型、文法檢查器 | `academic-revision` | 逐句對照實際研究；主張不被加強或削弱 |
| 排版 | LaTeX 編輯器、Pandoc | `citation-format`、`academic-revision` | 對照學校或期刊書面規定 |
| 文獻 | 學術資料庫、OpenAlex、arXiv | `literature-search`、`reference-check` | 讀過才引用 |

收尾時照 `ai-use-disclosure` 的工作階段收尾核對，把「AI 能自己查的」和「只有你能確認的」分開。

## 8. 常見情境範例

### 我只有一個模糊題目

```text
請用 research-question 幫我把「AI 對大學生學習的影響」縮成 3 個可研究題目。不要替我決定最後題目，只追問並指出每個題目的可行性風險。
```

### 我有一份參考文獻清單

```text
請用 reference-check 檢查這份參考文獻是否真實存在。查不到的不要直接判定偽造，請標成待人工確認，並說明你查了哪些來源。
```

### 我想知道引用是否真的支持這句話

```text
請用 claim-audit 先查這份稿的數字、因果、比較與核心論據。每筆要回到指定來源的頁碼、段落或圖表；只有 DOI 或摘要不足時不要標 supported。
```

### 我有五篇文獻想整理

```text
請用 literature-analysis 幫我把這五篇文獻整理成主張、證據、方法、可挑戰處四欄，最後做一張共識與分歧表。
```

### 我已經有初稿

```text
請用 manuscript-review 模擬方法論審稿人、領域審稿人、魔鬼代言人與主編，幫我挑出這篇初稿最需要修的問題。請分成必改、可辯、誤讀。
```

### 我要做一個實驗，想先把設計定下來

```text
我想證明：<一句話>。我手上有 <資料／模型／儀器>。請用 experiment-design 幫我寫結論對照表和設計卡，先試跑量費用，再起草預註冊；假設、主要指標、門檻和預算由我決定。
```

### 實驗跑完了，要整理結果

```text
預註冊已鎖定，正式實驗跑完了，中間改過 <什麼>。請用 experiment-analysis 照預註冊逐條判定，把改動寫進偏離紀錄，每句結論標確認性／有對照未預註冊／探索性／描述性，不要刪任何組。
```

### 我要跨對話保存進度

```text
請用 research-record 為這個研究專案建立檔案，只保存材料指標、已由我確認的決策、未知項與最新 boya_checkpoint，不要複製論文全文。
```

### 我要投稿前檢查

```text
我已經有定稿和目標刊作者須知。請用 journal-fit 幫我做投稿對標，只列 must-fix、should-fix、待補查證，不要替我改稿，也不要補任何我沒提供的期刊規範。
```

## 9. 維護者入口

如果你要修改或新增 skill，請先讀：

- [AGENTS.md](AGENTS.md)：倉庫定位、版本策略、版權模式。
- [CONVENTIONS.md](CONVENTIONS.md)：skill 寫作公約。
- [RULES.md](RULES.md)：誠信鐵律。
- [VERIFICATION.md](VERIFICATION.md)：驗證紀錄與 evidence ledger。
- [evals/README.md](evals/README.md)：回歸斷言格式。

新增 skill 的基本節奏：

1. 先寫 `evals/<skill>.md`，定義 MUST / MUST NOT。
2. 再寫 `skills/<skill>/SKILL.md`。
3. 若需要可填空骨架，新增 `templates/<name>.md`。
4. 接入 `ROUTER.md`。
5. 改完就照版本策略升版；不需要先實跑，也不標 Draft／Beta／Stable。實際跑過哪些核對，照實記在 VERIFICATION.md。

用真實材料跑完後想改 skill，先用 [templates/skill-lesson-proposal.md](templates/skill-lesson-proposal.md) 寫經驗回寫提案，維護者批准後才動 `SKILL.md`（見 [CONVENTIONS.md](CONVENTIONS.md) §11）。
