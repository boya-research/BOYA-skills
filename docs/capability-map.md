# 能力地圖：文科、理科、共用

> 一張表看清每個研究階段，文科、理科、共用各有什麼 skill、還缺什麼。借鑑外部倉庫時，每個可借項目都要指到這裡的某一列（見 [借鑑規則](borrowing/README.md)）。
> 狀態以 [VERIFICATION.md](../VERIFICATION.md) 與 `skills/` 為準；本表只做導覽，不另立標準。更新日期：2026-12-29（含 Claude Science、 8 個舊倉庫重評、academic-claim-calibration、ScientistTwo、vivid-illustration-skill、FriendsDontLetFriends 與 zlab 寫作／畫圖指南借鑑）。

## 1. 對照表

| 階段 | 共用 | 文科偏重 | 理科偏重 | 缺口 |
|---|---|---|---|---|
| 磨題 | `research-question` | — | `research-question` 理工想法評審 | — |
| 找文獻 | `literature-search`、`reference-check` | 出處提示已收 CSSCI／TSSCI／SSCI 等 | 會議分級（CCF）只有來源說明，未收名單 | 理科：arXiv／OpenReview／DBLP 等會議與預印本檢索路徑 |
| 追新論文 | `paper-watch` | — | — | — |
| 讀文獻 | `literature-analysis` | — | — | 共用：單篇精讀（還原設計動機、公式小例、證據能撐多遠）、中英對照閱讀 |
| 理論或方法定錨 | — | `theoretical-framework` | — | 理科：方法設計的近鄰比較與機制論證 |
| 研究設計 | — | `research-design` | `experiment-design` | — |
| 執行 | — | 訪談、編碼建議在 `research-design` | `research-code` | — |
| 結果判讀 | — | — | `experiment-analysis` | 共用：統計報告審查；理科：階段反思檢查點、實驗報告範本、可重現性報告 |
| 圖表 | `research-figure`（含成果紀錄，2026-12-29 加入） | 問卷量表、編碼頻次、行政區地圖與研究技術路線圖的選圖規則 | 空間與三維資料圖規則 | 共用：範本庫已有 36 個原創範本（其中 8 個另有 R 版），尚未用真實論文實跑；可編輯圖重建工具；理科：方法架構圖匯出原生可編輯 PPTX |
| 大綱 | `paper-outline` | 思辨、政策結構 | IMRaD | — |
| 寫作與潤稿 | `academic-revision`（含主張強度校準） | — | 選用 ML 會議風格包（`knowledge/ml-conference-style.md`，2026-12-18 加入） | 共用：從使用者指定範文提煉寫法（不抄句子）、結果留空的初稿；理科：壓到會議頁數限制 |
| 自我審查 | `manuscript-review`、`claim-audit`（含交付前查錯，2026-12-29 加入） | — | — | 共用：數字與引用的全文一致性、desk reject 檢查、獨立審讀、改版前後兩張分數（進步多少／離投稿多遠）、問題固定編號跨輪追蹤 |
| 格式 | `citation-format`、`bilingual-abstract` | APA／Chicago／MLA 有內建細則 | BibTeX 整理；IEEE／ACM 只依使用者給的官方規範 | 共用：Markdown 轉合規 Word／LaTeX 已有工具，待真實學校規定實跑 |
| 投稿對標 | `journal-fit` | 期刊 | 會議分支（2026-12-04 加入）；公開 LaTeX 原始檔前清理檢查（2026-12-18 加入） | 理科：LaTeX 投稿檔自動檢查（頁數、匿名、模板版本）、OpenReview／arXiv 摘要去 LaTeX 殘留 |
| 審稿回覆 | `review-response` | — | — | 共用：回覆包一致性腳本、LaTeX 回覆模板 |
| 系統性回顧 | `systematic-review` | — | — | — |
| 聲明與專利 | `ai-use-disclosure` | — | `patent-draft` | 資料與程式碼可用性聲明已併入 `journal-fit` |
| 口試與揭露 | `thesis-defense-prep`、`ai-use-disclosure` | — | — | — |
| 發表與推廣 | `paper-promotion`（2026-12-18 加入） | 公眾號或部落格長文、媒體投書、政策簡報 | 社群長串文、專案頁、講解影片講稿、程式釋出 README | — |
| 全程 | `boya`、`research-record` | — | — | 共用：選「文科包／理科包／全套」的安裝組合 |

## 2. 理科缺口的優先順序

依「投 CCF-A 等理工會議」的實際需要排序：

1. 投稿對標的會議分支：已加入 `journal-fit`，尚未用真實會議投稿跑過。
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

各項的借鑑來源（登記編號）：

| 項目 | 來源 |
|---|---|
| 審稿回覆與修改紀錄 | CCFA B5、nature-skills NS2、Supervisor SV5、ARS AR3、ScientistTwo ST8 |
| 壓到頁數限制 | CCFA B19 |
| 數字與引用一致性、desk reject | CCFA B18／B20、nature-skills NS4、ARS AR1、ScientistTwo ST4／ST10（P1–P4 可做 eval）、zlab WG9–WG11 |
| 數據圖與方法架構圖 | CCFA B6／B29、nature-skills NS1、Supervisor SV2／SV8、RPWS RP7、vivid-illustration-skill VI1–VI14、FriendsDontLetFriends FD1–FD3、BPWS BP11／BP12、zlab FG1–FG14 |
| 會議論文寫法（引言、方法、實驗、相關工作） | RPWS RP1–RP5、Supervisor SV3／SV4／SV7、nature-skills NS5、CCFA B24、BPWS BP1–BP5 |
| 會議投稿對標的來源 | Awesome-Journal-Skills AJ1–AJ3、CCFA B27、paper-quality-filter PQ1 |
| 投稿前審查（LaTeX、圖、文法） | Supervisor SV1、RPWS RP4、CCFA B3、BPWS BP13、zlab WG12–WG15 |
| 研究程式與實驗執行 | CCFA B8、EvoScientist EV1–EV7、ScientistTwo ST1–ST6 |
| 想法的新穎性與機制評審 | ScientistTwo ST7 |
| 新論文追蹤 | CCFA B7、frontier-tracker FT1–FT5、nature-skills NS19 |
| 發表與推廣、程式釋出 | zlab WG18／WG19 |

登記檔都在 [borrowing/](borrowing/README.md)。

文科的缺口同樣登記在第 1 節；有對應的借鑑來源時照同一規則排入。

## 3. 維護

- 新增或升級 skill、或某個缺口補上時，更新對應列與第 2 節。
- 缺口補上前，不在 README 宣稱已支援。
