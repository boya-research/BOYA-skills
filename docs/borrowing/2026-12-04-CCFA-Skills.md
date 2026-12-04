# CCFA-Skills

- 來源：https://github.com/mikubaka88/CCFA-Skills
- 查看日期與版本：2026-12-04，v0.13.0，提交 `1789695`（2026-11-28）
- 授權：MIT（Copyright (c) 2026 Chaoyue Li）；倉庫內附的會議 LaTeX 模板與論文 PDF 各有原授權，不在 MIT 範圍內
- 對方定位：服務 CCF-A 等電腦科學頂尖會議投稿的 18 個 skill，從想法、文獻、實驗、寫作、畫圖到審稿回覆與投稿檢查。
- 讀過的部分：18 個 `SKILL.md`、`ccf-common/` 規則與腳本、寫作／審稿／投稿／實驗／畫圖的 `references/`、`scripts/` 與測試、`evaluation/`、`tools/`、安裝文件。未執行對方的流程。
- 評估依據：[借鑑規則](README.md)，以及 2026-12-04 釐清的原則「步驟內自己做完，步驟間交還研究者」（見 [AGENTS.md](../../AGENTS.md)）。

## 可借項目

優先欄：★＝使用者投 CCF-A 馬上用得到；☆＝重要但可稍後；空白＝之後再排。

| 編號 | 優先 | 項目 | 類別 | 對方位置 | 對到能力地圖 | 建議做法 | 狀態 |
|---|---|---|---|---|---|---|---|
| B1 | ★ | 會議投稿對標：屆次、年份、階段、頁數、匿名、模板 | 理科 | `ccf-submission-checker/`、`ccf-paper-writer/references/venue-guides/` | 投稿對標 | 強化 `journal-fit`，加會議分支 | 已做（Draft） |
| B5 | ★ | 審稿回覆與修改紀錄：意見固定編號、對應修改位置與狀態、只承諾做得到的修改；含期刊修改後重投的回覆信 | 共用 | `ccf-rebuttal-writer/`（`references/revision-ledger.md`、`response-strategy.md`） | 審稿回覆 | 新增 skill | 已做（Draft） |
| B19 | ★ | 壓到頁數限制：先確認當屆計頁規則，依刪減順序先刪重複動機與泛泛背景，保護主張、數字與證據 | 理科 | `ccf-paper-writer/references/compression-rules.md`、`length-budget-policy.md` | 寫作與潤稿 | 強化 `academic-revision` | 已做（Draft） |
| B18 | ★ | 數字與引用的全文一致性：摘要、正文、表格、圖說、結論的數字與單位是否一致，BibTeX 重複鍵與欄位 | 共用 | `ccf-integrity-auditor/`（numeric-audit、citation-audit） | 自我審查 | 強化 `claim-audit` | 已做（Draft） |
| B6 | ★ | 用真實資料、可重跑的 Python 畫數據圖，保留程式與資料規格；表格排版規則 | 共用（理科最急） | `ccf-visual-composer/resources/python/`、`references/python-plot-recipes.md`、`ccf-paper-writer/references/table-style-guide.md` | 圖表 | 新增 skill；叫到才畫，畫完交作者看，不行再改 | 已做（Draft，檢查腳本待做） |
| B20 | ★ | 投稿前 desk reject 檢查：篇幅、主題契合、匿名、格式等會直接被退的項目 | 共用 | `ccf-paper-reviewer/references/desk-checks.md` | 自我審查、投稿對標 | 強化 `manuscript-review` 與 `journal-fit` | 已做（Draft） |
| B22 | ★ | 結果留空的初稿：實驗未完成時先寫好其他部分，結果位置清楚標「待填」；成稿後對照摘要、正文、表格、結論做一致性檢查 | 共用 | `ccf-paper-writer/`（README「結果待填的初稿」）、`references/materials-to-manuscript.md` | 寫作與潤稿 | 強化 `academic-revision` 或 `paper-outline`；要寫預期結果時見 B33 | 已做（Draft） |
| B3 | ☆ | 投稿規定寫成可機器檢查的檔案，腳本對照 LaTeX 投稿檔 | 理科 | `ccf-submission-checker/references/venue-profiles/*.json`、`scripts/check_venue_profile.py` | 投稿對標（LaTeX 投稿檔檢查） | 新增工具，掛在 `journal-fit` 下 | 已做（Draft） |
| B4 | ☆ | 改版審稿兩張分數：進步多少／離投稿多遠；問題固定編號跨輪追蹤 | 共用 | `ccf-paper-reviewer/references/version-comparison.md` | 自我審查 | 強化 `manuscript-review` | 已做（Draft） |
| B21 | ☆ | 獨立審讀：另開一個乾淨的上下文，不帶主審意見先讀稿，再由主審合併 | 共用 | `ccf-paper-reviewer/references/plain-expert-review.md`、`scripts/prepare_expert_review.py` | 自我審查 | 強化 `manuscript-review` | 已做（Draft） |
| B24 | ☆ | 電腦科學會議論文的故事線與段落模組：問題、難點、關鍵想法、方法、證據 | 理科 | `ccf-paper-writer/references/storyline-blueprint.md`、`section-modules.md`、`research-writing-patterns.md` | 大綱 | 強化 `paper-outline`，加會議論文結構 | 已做（Draft） |
| B27 | ☆ | 111 份會議指南（官方連結、查證日期、CCF 等級、模板路徑） | 理科 | `ccf-paper-writer/references/venue-guides/` | 投稿對標 | 作為次級來源：只取使用者要投的會議，標「次級來源・待複查」，對當屆官方頁核對後才升已確認 | 已做（Draft）：列為次級來源 |
| B2 | ☆ | 官方規定加查證日期與過期天數，程式自動提醒過期 | 共用 | `ccf-common/references/source-registry.yaml`、`scripts/check_sources.py` | 投稿對標、找文獻 | 強化 `knowledge/venues.md`，加檢查腳本進 CI | 已做（Draft） |
| B25 | ☆ | 各領域的證據組合：AI／CV／NLP 等常見的基線、消融、穩健性與結果表 | 理科 | `ccf-experiment-designer/references/evidence-design.md`、`result-templates.md` | 研究設計 | 強化 `experiment-design`，做成 `knowledge/` 參考卡 | 已做（Draft） |
| B26 | ☆ | 檢索資料集、benchmark 與公開基線 | 理科 | `ccf-literature-searcher/references/search-and-scoring.md` | 找文獻 | 強化 `literature-search`，加理科檢索路徑 | 已做（Draft） |
| B23 | ☆ | 刪掉防禦性與空洞套話：先找出句子要說的科學內容再改；附英文套話定位腳本（只標位置、不改檔） | 共用 | `ccf-humanization/references/humanization-policy.md`、`ccf-paper-writer/scripts/check_prose_quality.py` | 寫作與潤稿 | 強化 `academic-revision`；名稱見 B35 | 已做（Draft） |
| B29 | ☆ | 方法架構圖：讀文章與參考圖整理提示詞，用圖像模型生成，再用同一提示詞微調 | 共用 | `ccf-visual-composer/references/architecture-diagram-generation.md` | 圖表 | 併入 B6 的畫圖 skill；圖像模型要花錢時先問；交付時標明是生成圖，作者核對每個方塊與箭頭 | 已做（Draft） |
| B7 |  | 新論文追蹤與撞題監控，附日期與相對上次掃描的變化 | 共用（理科最急） | `ccf-literature-monitor/` | 追新論文 | 新增 skill | 已做（Draft） |
| B8 |  | 研究程式與訓練：先看既有專案、重用基線、先量瓶頸 | 理科 | `ccf-research-engineer/` | 執行 | 新增 skill | 已做（Draft） |
| B9 |  | 想法評審與發展：問題價值、新穎性、機制，預設不評實驗；把模糊方向發展成問題與證據路徑 | 理科 | `ccf-idea-reviewer/`、`ccf-idea-optimizer/` | 磨題 | 強化 `research-question` 或新增 skill | 已做（Draft） |
| B10 |  | 實驗次數上限、失敗也算一次、原始紀錄不偷偷重跑 | 理科 | `ccf-pipeline-orchestrator/references/autonomous-research.md` | 結果判讀 | 強化 `experiment-analysis` | 已做（Draft） |
| B28 |  | LaTeX 論文專案初始化：目錄、模板、工作檔位置，不覆蓋既有檔 | 理科 | `ccf-project-scaffolder/` | 投稿對標 | 新增工具或併入 `research-record` | 已做（Draft） |
| B14 |  | 交接時要帶的欄位；「查無」交接後不能變成「不存在」；長任務走偏時先對實際檔案再續 | 共用 | `ccf-common/references/handoff-modes.md`、`continuity.md` | 全程 | 強化 `boya`、`research-record` | 已做（Draft）：寫入共同前置 |
| B32 |  | 工作檔固定放一個任務目錄、原地更新、只清理本次產生且確認可丟的檔案 | 共用 | `ccf-common/references/artifact-contracts.md` | 全程 | 強化 `research-record` | 已做（Draft）：寫入共同前置 |
| B15 |  | 從使用者指定範文提煉寫法卡，保留原文位置，不抄句子 | 共用 | `ccf-paper-to-exemplar/` | 寫作與潤稿 | 強化 `academic-revision`；全文收錄見 B34 | 已做（Draft） |
| B11 |  | 考「選對 skill」的路由小測驗 | 共用 | `evaluation/behavioral/tasks-routing.json` | 全程 | 新增 eval 題組 | 已做（Draft） |
| B30 |  | 行為測試分兩層：程式只核對字面錨點，語意由獨立讀者評 | 共用 | `evaluation/behavioral/evaluate_outputs.py`、`README.md` | 全程 | 強化 `scripts/run-model-evals.py` 的判讀 | 已做（Draft） |
| B12 |  | 安裝器保留使用者修改、清理淘汰檔 | 共用 | `tools/install_release.py` | 全程 | 新增安裝工具 | 已做（Draft） |
| B13 |  | 公開前的隱私路徑檢查 | 共用 | `ccf-common/scripts/check_path_privacy.py` | 全程 | 新增 CI 檢查 | 已做（Draft） |
| B31 |  | Cursor、Gemini CLI 等更多 agent 的安裝說明 | 共用 | `docs/getting-started/` | 全程 | 補 `GUIDE.md` | 已做（Draft） |
| B16 |  | 輕量／深入等模式，讓使用者決定多做幾輪複核 | 共用 | `ccf-common/scripts/preferences.py` | 全程 | 先放 Desktop 設定評估 | 已做（Draft，寫入共同前置；Desktop 設定待評估） |
| B17 |  | 一篇公開論文從頭跑到尾的展示 | 共用 | `demo/attention-is-all-you-need/` | 全程 | 新增範例 | 部分已做（Draft）：公開論文的投稿前工具鏈實跑；模型逐 skill 全流程展示待做 |
| B33 | ★ | 寫有預期結果的初稿：實驗未完成時，結果段先寫成「預期／假設」 | 共用 | `ccf-paper-writer/`（README「結果待填的初稿」紅色開關） | 寫作與潤稿 | 與 B22 同一個模式，預設關閉，使用者當次明說才開。守法：每句預期都標【預期・待實驗】，不寫成已觀察到；不寫具體實測數值；成稿後一致性檢查列出全部預期段；投稿前必須換成實測結果或刪除，未清完不得判定可投稿；實測與預期相反時照實改寫 | 已做（Draft） |
| B34 |  | 範文論文全文收進範文庫 | 共用 | `ccf-paper-writer/references/exemplars/papers/`、`paper_ref/` | 寫作與潤稿 | 併入 B15。守法：公開倉庫只收授權允許再散布的論文（如 CC BY），每篇記授權與來源；其他論文只收書目、連結與寫法卡，全文由使用者下載到自己的個人範文庫，不進公開倉庫 | 已做（Draft，全文只放使用者本機） |
| B35 |  | 「論文人性化」這個名稱 | 共用 | `ccf-humanization/` | 寫作與潤稿 | 併入 B23，作為 `academic-revision` 的模式名與觸發語。守法：說明寫明目標是清楚、直接、保留證據，不是降低 AI 率或躲偵測；`RULES.md` 第 1 條照舊適用 | 已做（Draft） |
| B36 |  | 每個 skill 開工前先套用共同前置：表達基線（同 B23）與共用規則（誠信、留痕、交接、工作檔） | 共用 | `ccf-humanization/SKILL.md`、`ccf-common/SKILL.md` | 全程 | 新增一份一頁內的共同前置檔，19 個 `SKILL.md` 各加一行引用，`check-skills.py` 檢查每個 skill 都有引用；不拆成多份片段、不做分片載入 | 已做（Draft） |

### 文科

對方只服務電腦科學會議，沒有文科專屬功能（看過全部 18 個 skill 與其 `references/`）。以下共用項目對文科同樣直接有用：B5（期刊修改後重投的回覆信與修改紀錄）、B4 與 B21（自我審查）、B18（數字與引用一致性）、B20（desk reject 檢查同樣適用期刊）、B23（刪套話）、B15（範文寫法卡）、B2（官方規定過期提醒），以及 B11–B14、B30–B32 等維護項目。

## 不借項目

| 項目 | 不借理由 |
|---|---|
| 一句話啟動整條自主科研，由 agent 從想法一路做到論文 | AGENTS.md 刻意的設計邊界：一句話把多個步驟串成整條流程跑完 |

## 需維護者決定

> 2026-12-04：維護者決定照建議借實驗迭代工具，已做（Draft）：`skills/research-code/scripts/budget_loop.py`，原創重寫。模板打包仍不借，改記官方連結。

| 項目 | 碰到哪一條 | 借的話怎麼改才守得住 |
|---|---|---|
| 有預算的實驗迭代工具：先凍結可改的檔案與次數、時間上限，agent 提出假設、改程式、跑實驗、依結果保留或還原，全部留原始紀錄（`ccf-pipeline-orchestrator/scripts/research_loop.py`、`campaign_budget.py`） | AGENTS.md「未經批准自動跑實驗或自動挑結果」 | 建議借，屬「步驟內自己做完」：使用者先定預算、可改檔案與評估腳本；失敗也算次數、全部紀錄保留；結果一律標探索性，交出最佳候選與全部紀錄；正式結論仍走 `experiment-analysis` 與預註冊 |
| 打包 142 個會議 LaTeX 模板（`ccf-latex-templates/`） | 版權風險（各模板授權不同，不在對方 MIT 範圍）；打包的模板會過期，與 `journal-fit`「只用當屆官方」衝突 | 不打包模板本身；在 `knowledge/venues.md` 或投稿規定檔記官方下載連結、版本與檔案雜湊，檢查時比對使用者手上的模板 |

## 更正紀錄

- 2026-12-04 第二輪：依「步驟內自己做完，步驟間交還研究者」重評。方法架構圖由「需維護者決定」改為可借（B29）；「論文人性化」與「結果待填成稿」拆開，內容可借（B23、B22），只不借名稱與寫預期結果的部分；實驗迭代工具列為需維護者決定並建議借；新增 B18–B32。
- 2026-12-04 第三輪：維護者決定，原「不借」五項中，除「一句話啟動整條自主科研」外全部改借（B33–B36）。各項守法做法寫在建議做法欄；`VERIFICATION.md`「刻意不採用」同步改為只排除多份片段拼裝與分片載入。
