# EvoScientist

- 來源：https://github.com/EvoScientist/EvoScientist
- 查看日期與版本：2026-12-04，提交 `01eac07`（2026-12-01）
- 授權：Apache-2.0
- 對方定位：自我進化的 AI 研究助手：給研究問題後規劃實驗、查文獻、寫程式除錯、分析資料、寫報告，並跨對話累積經驗。以 Python 套件形式運作，內含多個子代理。
- 讀過的部分：`EvoScientist/prompts.py`（實驗流程與報告範本）、`subagents/*.yaml`、`memory/`、`middleware/` 的檔案清單、`rubric_text.py`、`AGENTS.md`。
- 上次評估（2026-12-02）：整體架構不採用，只借過關清單與經驗回寫提案。本次依「步驟內自己做完，步驟間交還研究者」重評。

## 可借項目

| 編號 | 優先 | 項目 | 類別 | 對方位置 | 對到能力地圖 | 建議做法 | 狀態 |
|---|---|---|---|---|---|---|---|
| EV1 | ★ | 實驗執行節奏：先跑基線、每次只改一個主要變數、每個階段先寫成功訊號 | 理科 | `prompts.py`「Experiment Workflow」 | 執行、結果判讀 | 強化 `experiment-design`，並作為 CCFA B8 研究程式 skill 的骨架 | 已做（Draft） |
| EV2 | ★ | 階段反思檢查點：基線跑完、換資料或模型、連兩次沒進步、結果可疑時停下整理，輸出計畫更新（完成、未達成、要改的階段、新階段） | 理科 | `prompts.py`「Stage Reflection」 | 結果判讀 | 強化 `experiment-analysis`；檢查點輸出交研究者看 | 已做（Draft） |
| EV3 | ★ | 除錯流程：重現、找根因、最小修補、寫清重現與驗證步驟 | 理科 | `subagents/debug.yaml` | 執行 | 併入 CCFA B8 研究程式 skill | 已做（Draft） |
| EV4 | ☆ | 資料分析：數字只從檔案算、缺什麼直說；報效應量與不確定性；多重比較校正；分探索性與確認性 | 理科 | `subagents/data_analysis.yaml`、`prompts.py`「Scientific Rigor Checklist」 | 結果判讀 | 對照 `experiment-analysis` 補缺 | 已做（Draft） |
| EV5 | ☆ | 實驗報告六段範本：目標、計畫、設定、基線、結果、分析與下一步 | 理科 | `prompts.py`「REPORT_TEMPLATE」 | 結果判讀 | 強化 `experiment-analysis` 的輸出格式 | 已做（Draft） |
| EV6 | ☆ | 執行指令的安全規則：短指令直接跑、長指令放背景並設逾時、危險指令一律擋 | 理科 | `prompts.py`「Shell Execution Guidelines」 | 執行 | 併入 CCFA B8 研究程式 skill | 已做（Draft） |
| EV7 |  | 開工前先問一次寫程式的投入等級（輕量／多花力氣），選不到就停下不默默降級 | 理科 | `prompts.py`「Code Generation Mode Selection」 | 執行 | 併入 CCFA B8；與 CCFA B16 模式設定合併 | 已做（Draft） |
| EV8 |  | 研究請求原文存檔、結束前回頭核對是否都回答到 | 共用 | `prompts.py` Step 1、Step 6 | 全程 | 強化 `research-record` | 已做（Draft） |
| EV9 |  | 子代理分工：只在單一步驟內短暫另開乾淨上下文（例如除錯、獨立審讀），結果交回主責整合，不串成長跑流程 | 共用 | `subagents/` | 全程 | AGENTS.md 與 VERIFICATION.md 已寫入邊界；用在 CCFA B21 獨立審讀與研究程式 skill 的除錯 | 已做（規則） |

已借過、本次不重列：過關清單與獨立核對（`rubric_*.py`）、經驗回寫提案（`memory/autoskills/`）。

### 文科

對方以實驗與程式為主，沒有文科專屬功能。EV8 對文科研究同樣適用。

## 不借項目

| 項目 | 不借理由 |
|---|---|
| 給一個研究問題就從規劃一路跑到報告的整條流程 | AGENTS.md 刻意的設計邊界：一句話把多個步驟串成整條流程跑完 |
| 排程（`cron/`）、主動模式（`proactive/`）與多個聊天平台通道（`channels/`） | AGENTS.md 刻意的設計邊界：skill 不無人值守地排程或連跑 |

## 需維護者決定

無。原列的「子代理分工」2026-12-04 經維護者決定照建議借，列為 EV9。
