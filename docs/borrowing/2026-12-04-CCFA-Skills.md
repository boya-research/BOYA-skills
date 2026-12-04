# CCFA-Skills

- 來源：https://github.com/mikubaka88/CCFA-Skills
- 查看日期與版本：2026-12-04，v0.13.0，提交 `1789695`
- 授權：MIT（Copyright (c) 2026 Chaoyue Li）
- 對方定位：服務 CCF-A 等電腦科學頂尖會議投稿的 18 個 skill，從想法、文獻、實驗、寫作、畫圖到審稿回覆與投稿檢查。

## 可借項目

| 編號 | 項目 | 類別 | 對方位置 | 對到能力地圖 | 建議做法 | 狀態 |
|---|---|---|---|---|---|---|
| B1 | 會議投稿對標：屆次、年份、階段（審稿／定稿）、頁數、匿名、模板 | 理科 | `ccf-submission-checker/`、`ccf-paper-writer/references/venue-guides/` | 投稿對標 | 強化 `journal-fit`，加會議分支 | 已做（Draft，2026-12-04） |
| B2 | 官方規定加查證日期與過期天數，程式自動提醒過期 | 共用 | `ccf-common/references/source-registry.yaml`、`ccf-common/scripts/check_sources.py` | 投稿對標、找文獻 | 強化 `knowledge/venues.md`，加檢查腳本進 CI | 待做 |
| B3 | 投稿規定寫成可機器檢查的檔案，腳本對照 LaTeX 投稿檔 | 理科 | `ccf-submission-checker/references/venue-profiles/*.json`、`scripts/check_venue_profile.py` | 投稿對標（LaTeX 投稿檔檢查） | 新增工具，掛在 `journal-fit` 下 | 待做 |
| B4 | 改版審稿兩張分數：進步多少／離投稿多遠；問題固定編號跨輪追蹤 | 共用 | `ccf-paper-reviewer/references/version-comparison.md` | 自我審查 | 強化 `manuscript-review` | 待做 |
| B5 | 審稿回覆與修改紀錄 | 共用 | `ccf-rebuttal-writer/` | 審稿回覆 | 新增 skill | 待做 |
| B6 | 用真實資料、可重跑的 Python 畫數據圖，保留程式與資料規格 | 共用（理科最急） | `ccf-visual-composer/resources/python/`、`references/python-plot-recipes.md` | 圖表 | 新增 skill；使用者叫到才畫，畫完交作者看，不行再改 | 待做 |
| B7 | 新論文追蹤與撞題監控，附日期與相對上次掃描的變化 | 共用（理科最急） | `ccf-literature-monitor/` | 追新論文 | 新增 skill | 待做 |
| B8 | 研究程式與訓練：先看既有專案、重用基線、先量瓶頸 | 理科 | `ccf-research-engineer/` | 執行 | 新增 skill | 待做 |
| B9 | 想法評審：問題價值、新穎性、機制，預設不評實驗 | 理科 | `ccf-idea-reviewer/` | 磨題 | 強化 `research-question` 或新增 skill | 待做 |
| B10 | 實驗次數上限、失敗也算一次、原始紀錄不偷偷重跑 | 理科 | `ccf-pipeline-orchestrator/references/autonomous-research.md` | 結果判讀 | 強化 `experiment-analysis`；只借紀錄紀律 | 待做 |
| B11 | 考「選對 skill」的路由小測驗 | 共用 | `evaluation/behavioral/tasks-routing.json` | 全程 | 新增 eval 題組 | 待做 |
| B12 | 安裝器保留使用者修改、清理淘汰檔 | 共用 | `tools/install_release.py` | 全程 | 新增安裝工具 | 待做 |
| B13 | 公開前的隱私路徑檢查 | 共用 | `ccf-common/scripts/check_path_privacy.py` | 全程 | 新增 CI 檢查 | 待做 |
| B14 | 交接時要帶的欄位；「查無」交接後不能變成「不存在」 | 共用 | `ccf-common/references/handoff-modes.md` | 全程 | 強化 `boya`、`research-record` | 待做 |
| B15 | 從使用者指定範文提煉寫法卡，保留原文位置，不抄句子 | 共用 | `ccf-paper-to-exemplar/` | 寫作與潤稿 | 強化 `academic-revision` | 待做 |
| B16 | 輕量／深入等模式，讓使用者決定多做幾輪複核 | 共用 | `ccf-common/scripts/preferences.py` | 全程 | 先放 Desktop 設定評估 | 待做 |
| B17 | 一篇公開論文從頭跑到尾的展示 | 共用 | `demo/attention-is-all-you-need/` | 全程 | 新增範例 | 待做 |

文科專屬項目：對方定位在電腦科學會議，沒有文科專屬功能；共用項目 B2、B4、B5、B7、B11–B17 文科同樣受益。

## 不借項目

| 項目 | 不借理由 |
|---|---|
| 「結果待填成稿」開關（實驗未完成先寫成稿，對方自承可能出現幻覺） | 違反誠信：捏造結果 |
| 自主科研迴圈由 agent 決定保留或放棄研究路線 | AGENTS.md 刻意的設計邊界：無人值守 pipeline、未經批准自動跑實驗或自動挑結果（紀錄紀律另見 B10） |
| 倉庫內附整篇論文 PDF 作範文 | 版權風險 |
| 「論文人性化」的名稱與定位 | 遮掩 AI 使用或規避偵測的誤讀風險；刪空洞套話已由 `academic-revision` 涵蓋 |
| 每個任務強制先跑兩個前置 skill | VERIFICATION.md 刻意不採用：`_shared/` 大型共用 fragments 與分片載入 |

## 需維護者決定

| 項目 | 碰到哪一條 | 借的話怎麼改才守得住 |
|---|---|---|
| 方法架構圖用圖像模型生成 | VERIFICATION.md「自動產圖」；圖像模型可能畫錯方法結構 | 只做使用者逐次要求的草圖，標明是生成圖、須作者核對每個方塊與箭頭，不當成數據圖 |
