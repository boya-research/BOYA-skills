# 能力地圖：文科、理科、共用

> 一張表看清每個研究階段，文科、理科、共用各有什麼 skill、還缺什麼。借鑑外部倉庫時，每個可借項目都要指到這裡的某一列（見 [借鑑規則](borrowing/README.md)）。
> 狀態以 [VERIFICATION.md](../VERIFICATION.md) 與 `skills/` 為準；本表只做導覽，不另立標準。更新日期：2026-12-04。

## 1. 對照表

| 階段 | 共用 | 文科偏重 | 理科偏重 | 缺口 |
|---|---|---|---|---|
| 磨題 | `research-question` | — | — | 理科：想法的新穎性、機制與可做性評審（目前只靠 `research-question` 的通用檢查） |
| 找文獻 | `literature-search`、`reference-check` | 出處提示已收 CSSCI／TSSCI／SSCI 等 | 會議分級（CCF）只有來源說明，未收名單 | 理科：arXiv／OpenReview／DBLP 等會議與預印本檢索路徑 |
| 追新論文 | — | — | — | 共用（理科最急）：定期追蹤新論文與撞題監控 |
| 讀文獻 | `literature-analysis` | — | — | — |
| 理論或方法定錨 | — | `theoretical-framework` | — | 理科：方法設計的近鄰比較與機制論證 |
| 研究設計 | — | `research-design` | `experiment-design`（Draft） | — |
| 執行 | — | 訪談、編碼建議在 `research-design` | — | 理科：研究程式與訓練（重用現成程式與基線、先量瓶頸） |
| 結果判讀 | — | — | `experiment-analysis`（Draft） | — |
| 圖表 | — | — | — | 共用（理科最急）：用真實資料、可重跑的程式畫數據圖，保留來源檔 |
| 大綱 | `paper-outline` | 思辨、政策結構 | IMRaD | — |
| 寫作與潤稿 | `academic-revision` | — | — | 共用：從使用者指定範文提煉寫法（不抄句子）、結果留空的初稿；理科：壓到會議頁數限制 |
| 自我審查 | `manuscript-review`、`claim-audit` | — | — | 共用：數字與引用的全文一致性、desk reject 檢查、獨立審讀、改版前後兩張分數（進步多少／離投稿多遠）、問題固定編號跨輪追蹤 |
| 格式 | `citation-format`、`bilingual-abstract` | APA／Chicago／MLA 有內建細則 | IEEE／ACM 只依使用者給的官方規範 | 理科：BibTeX 與 IEEE／ACM 引用規範 |
| 投稿對標 | `journal-fit` | 期刊 | 會議分支（Draft，2026-12-04 加入） | 理科：LaTeX 投稿檔自動檢查（頁數、匿名、模板版本） |
| 審稿回覆 | — | — | — | 共用：rebuttal／response letter 與修改紀錄 |
| 口試與揭露 | `thesis-defense-prep`、`ai-use-disclosure` | — | — | — |
| 全程 | `boya`、`research-record` | — | — | 共用：選「文科包／理科包／全套」的安裝組合 |

## 2. 理科缺口的優先順序

依「投 CCF-A 等理工會議」的實際需要排序：

1. 投稿對標的會議分支：已加入 `journal-fit`（Draft），待用真實會議投稿跑一次再升級。
2. 審稿回覆與修改紀錄。
3. 壓到頁數限制。
4. 數字與引用的全文一致性、desk reject 檢查。
5. 數據圖與方法架構圖。
6. 結果留空的初稿。
7. LaTeX 投稿檔檢查。
8. BibTeX 與 IEEE／ACM 引用規範。
9. 新論文追蹤與撞題監控。
10. 研究程式與訓練。
11. 想法的新穎性與機制評審。

各項的借鑑來源見 [CCFA-Skills 登記](borrowing/2026-12-04-CCFA-Skills.md)。

文科的缺口同樣登記在第 1 節；有對應的借鑑來源時照同一規則排入。

## 3. 維護

- 新增或升級 skill、或某個缺口補上時，更新對應列與第 2 節。
- 缺口補上前，不在 README 宣稱已支援。
