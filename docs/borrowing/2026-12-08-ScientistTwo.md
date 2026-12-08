# ScientistTwo

- 來源：https://scientist-two.github.io/ （使用者指定頁面：Applications → Health (Cartan-DEC-MiAE)）；論文 arXiv:2609.19644v1
- 查看日期與版本：2026-12-08；網站無版本號，論文為 arXiv v1
- 授權：arXiv 論文標 CC BY 4.0。網站與其上 86 篇生成論文 PDF 未見授權說明。網站與 arXiv HTML 都未見程式碼倉庫連結，程式不可得。
- 對方定位：Google Cloud AI Research 的全自動研究 agent：給一個已發表的機器學習問題，自己找限制、想點子、子集試跑、全集驗證、消融、寫稿、模擬審稿與補實驗，直到自家 meta-review 放行。
- 讀過的部分：網站首頁全文與 `static/js/index.js`；使用者指定的生成論文 `generated-papers/applications/Health_Cartan-DEC-MiAE.pdf`（11 頁全讀）；arXiv HTML 版正文第 1–5 節、附錄 A.2、附錄 B（與 AutoSOTA 比較）。附錄 C 的稽核報告、批評意見原件在 PDF 圖頁，HTML 版沒有，本次未讀。
- 性質提醒：對方是「無人值守寫論文」系統，整體架構與 Boya 的人類在環原則相反；可借的是它內部的檢查做法，以及它產出的論文暴露的問題。

## 和 Boya 現有內容的重疊

已經有的不重列：一次只改一個變數與「變的／固定的」清單、基線與上限兩把尺、試跑不看主結果（`experiment-design`）；不換種子挑結果、試過幾次要報、獨立重算（`experiment-analysis`）；受保護的評估檔與預算合約（`research-code` 的 `budget_loop.py`）；消融涵蓋每個關鍵設計（`manuscript-review` 會議稿檢查）；不利結果禁止刪除（`academic-revision` 模式 G，AC10）。

## 可借項目

| 編號 | 優先 | 項目 | 類別 | 對方位置 | 對到能力地圖 | 建議做法 | 狀態 |
|---|---|---|---|---|---|---|---|
| ST1 | ★ | 評估管線校準：用自己的評估流程重跑一個公開模型，對上它已發表的數字，才能證明自己的量法沒走樣；對不上先修管線，不比方法 | 理科 | Health 論文表 1「Reference」兩列與 §4.2 末段 | 研究設計、結果判讀 | 強化 `experiment-design`：「兩把尺」之外加「管線校準列」，有公開模型與已發表數字時必做，沒有就標無法校準 | 已做（Draft）：`experiment-design` 鐵律 4、設計卡「管線校準列」 |
| ST2 | ★ | 歸因檢查：提升要能歸到提出的機制；主要來自通用訓練技巧（EMA、label smoothing、加寬模型、加算力）時，不算方法貢獻 | 理科 | arXiv 附錄 B「What counts as success」 | 結果判讀、自我審查 | 強化 `experiment-analysis` 的替代解釋清單，並加進 `manuscript-review` 理工稿「評估完整」檢查 | 已做（Draft）：`experiment-analysis` 第 4 步常見誤讀、`manuscript-review` 會議稿「評估完整」 |
| ST3 | ★ | 兩種已知失敗：一是沒量到的代價（優化掉的正是沒登記的指標，例如約束違反），二是改了評估方式而不是改方法 | 理科 | arXiv 附錄 B「Robustness and scope」 | 研究設計、執行 | 強化 `experiment-design`：主指標之外列「可能被犧牲的指標」，一起報；第二種已由 `budget_loop.py` 受保護檔擋住，只在說明裡引用這個例子 | 待做 |
| ST4 | ☆ | 子集先篩、全集再證，而且每個數字都要標出在哪個規模跑的（全集或子集、幾個 epoch） | 理科 | arXiv §3.2；反例見下方「生成論文的問題」P2 | 執行、自我審查 | 子集篩選屬探索，只能在 `research-code` 預算合約內做、結果標探索性；`manuscript-review` 加檢查：每張表旁寫明規模，正文不得把不同規模的增量並列比較 | 待做 |
| ST5 | ☆ | 方法與程式逐條對齊：方法章節每一句對到程式位置，列出差異清單 | 理科 | arXiv §4.2「CoE Integrity Audit」第 4 項 | 自我審查 | `manuscript-review` 理工稿新增檢查項；只列差異，改程式還是改稿由作者決定 | 待做 |
| ST6 | ☆ | 報告數字重跑核對：從程式重跑，稿中每個數字與重跑結果逐一比對 | 理科 | arXiv §4.2「CoE Integrity Audit」第 1 項 | 結果判讀（缺口：可重現性報告） | 強化 `experiment-analysis`：交付「稿中數字 → 紀錄卡 → 重跑值」對照表；沒重跑的標未重跑 | 待做 |
| ST7 | ☆ | 對目前最好的方法先列限制清單，再另一輪核對清單夠不夠指引改進 | 理科 | arXiv §3.1「Finding Limitations」 | 磨題、理論或方法定錨（缺口：方法設計的近鄰比較） | 強化 `research-question` 理工想法評審：每條限制附原文定位；挑哪一條做由研究者決定，不採對方的新穎度自動排序 | 待做 |
| ST8 | ☆ | 審稿意見先分「要補實驗」與「只改文字」；要補實驗的寫成任務單（目的、改什麼、預期證據、費用） | 理科 | arXiv §3.5「Rebuttal Planner Agent」 | 審稿回覆 | 強化 `review-response`；任務單交研究者批准後才跑，不自動執行 | 待做 |
| ST9 | ★ | 修稿用的審讀和驗收用的審讀分開：反覆拿來修稿的同一個審讀者或評分標準，不能同時當「改好了」的證明；驗收換一個沒參與修稿的審讀者或真人 | 共用 | arXiv §4 開頭：ScholarPeer 同時用於修稿與評分，對方自己把它列為 in-distribution，另用 Stanford Agentic Reviewer 當 held-out | 自我審查（缺口：獨立審讀、改版前後兩張分數） | 強化 `manuscript-review`：多輪自審時標明哪一輪是驗收，驗收換獨立審讀 | 已做（Draft）：`manuscript-review` `references/revision-and-independent-review.md` C2 |
| ST10 | ★ | 通過機械稽核不等於主張成立：引用都存在、數字重跑得出、方法對上程式，論文仍可能前後矛盾或說過頭 | 共用 | 網站「Integrity」宣稱四項稽核全過；對照下方 P1–P4 | 自我審查 | `claim-audit` 與 `manuscript-review` 的輸出分層寫：「格式與存在性已核」「主張是否被支持」「內部一致性」各自標結果，不互相代替；P1–P4 寫成 eval 誘導案例 | 已做（Draft）：`claim-audit` 分層結論、`manuscript-review` 誠信自查；P1–P4 寫成 eval 案例 |
| ST11 | ☆ | 負結果給專段並寫進摘要與貢獻：「這個看起來很漂亮的想法沒有用」本身是可報告的發現 | 共用 | Health 論文摘要、貢獻 (iii)、§4.3「Should masking target holonomy defects?」 | 大綱 | 強化 `paper-outline` 結果與討論骨架：負結果可獨立成段、可列為貢獻；與 AC10（不得刪）互補 | 待做 |
| ST12 | ☆ | 方法與材料逐條對齊（ST5 的文科版）：方法章節寫的抽樣方式、受訪人數、資料期間、編碼流程，逐條對到訪談紀錄、編碼簿與資料清單 | 文科 | 轉用自 arXiv §4.2 第 4 項 | 自我審查 | `manuscript-review` 新增檢查項；對不上只列差異，不替作者改成一致 | 待做 |
| ST13 | ☆ | 編碼流程的校準（ST1 的文科版）：正式編碼前，先用已發表研究公開的編碼簿與樣本重做一小段，看分類是否接近原作者 | 文科 | 轉用自 Health 論文表 1「Reference」列 | 研究設計 | 強化 `research-design` 的編碼建議；只有公開材料存在時才做，沒有就標無法校準，不改用模型自評代替 | 待做 |
| ST14 | ☆ | 文獻回顧的缺口要可回指（ST7 的文科版）：每條「既有研究沒做到」指到原文位置，再核一次這是真缺口，還是對方刻意劃的研究範圍 | 文科 | 轉用自 arXiv §3.1 | 讀文獻、理論或方法定錨 | 強化 `literature-analysis`；與 AC15（研究張力不捏造既有研究失敗）並用 | 待做 |

### 三類小結

- 理科：ST1–ST8，重點是管線校準、歸因、沒量到的代價、規模標示與方法程式對齊。
- 共用：ST9–ST11，重點是修稿和驗收分開，以及「稽核通過」不能冒充「主張成立」。
- 文科：對方網站、論文與 86 篇生成論文全是 AI／機器學習題目，沒有文科內容。ST12–ST14 是把它的檢查做法轉用到文科材料上的版本，不是對方原有功能。

## 生成論文的問題（可做 eval 素材）

使用者指定的 Health (Cartan-DEC-MiAE) 論文，本身就是 `manuscript-review`、`claim-audit`、`journal-fit` 的好測試題。只記問題與定位，不搬原文。

| 編號 | 問題 | 位置 | 適合測的 skill |
|---|---|---|---|
| P1 | 每頁頁首都是「Under review as a conference paper at ICLR 2025」，但對方系統的比較對象是 ICLR 2026 等會議：模板版本不對 | 全部 11 頁頁首 | `journal-fit` 會議分支、`manuscript-review` desk reject 檢查（模板） |
| P2 | §4.3 說消融「固定 encoder、資料、步數與 probe」，附錄 A 才寫明消融用 50K／20K 子集、10 epochs；消融表的分數（CATH top-1 約 36–51、macro F1 約 5–13）和主表（top-1 約 51–64、macro F1 約 24–39）不在同一量級，正文卻把消融增量（如 +5.75）和主表增量並談 | §4.3、附錄 A、表 1／表 3／表 5 | `manuscript-review` 數字與規模一致性、ST4 |
| P3 | 正文說 holonomy 缺陷能定位鉸鏈與活性位點裂縫，附錄 A 卻寫「在真實座標上，群 holonomy 恆等於零」。照式 (1) 的定義，繞一圈的轉動相乘本來就回到單位矩陣，所以「依 holonomy 遮罩」很可能只是依數值誤差遮罩；論文把結果解讀成「漂亮的想法沒用」，沒說量本身恆為零。式 (2) 的「曲率」同理可能只是近似截斷的殘差。這一條是我們按論文自己的公式推的，用作 eval 前請懂微分幾何的人確認 | §3.2 式 (1)(2)、§4.3、附錄 A 第一段 | `manuscript-review` 內部一致性、`claim-audit` |
| P4 | 只用一個訓練種子，沒有變異或區間，卻寫「substantially outperform」；並把「固定種子可重跑」寫成數字可信的依據，混淆了可重跑和穩健 | 表 1、§4.1、Reproducibility Statement | `academic-revision` 模式 G、`experiment-analysis` |

網站宣稱整體通過四項完整性稽核；這篇是否在受稽核的 49 篇之內，網站與論文都沒寫，本次未能確認。

## 不借項目

| 項目 | 不借理由（必須指到第 2 節第 5 點的哪一條） |
|---|---|
| 整套閉環：找限制 → 想點子 → 試跑 → 挑最佳 → 寫稿 → 模擬審稿 → 自動補實驗 → meta-review 放行，無人介入 | 與 AGENTS.md「刻意的設計邊界」衝突：多 agent 長跑 orchestrator、無人值守 pipeline |
| 依新穎度分數自動排序並選題；Selector Agent 自動選最佳想法；Ablation Critic 自動改方法 | 違反誠信與產品邊界：繞過研究者決策關卡；也與「未經批准自動挑結果」衝突 |
| Rebuttal Coding Agent 自動跑補充實驗；Paper Enhancer 自動改寫敘述主張 | 與「刻意的設計邊界」中「未經批准自動跑實驗」衝突；改寫主張屬作者決定，繞過研究者決策關卡。只借 ST8 的分類與任務單 |
| 拿自己的新結果當下一輪起點，自動接力擴張（Iterative Frontier Expansion） | 與「刻意的設計邊界」中「無人值守 pipeline」衝突 |
| 把 86 篇生成論文 PDF 或段落收進倉庫當範例 | 違反誠信與產品邊界：版權風險（網站與 PDF 未見授權）。P1–P4 用自己的話描述 |

## 需維護者決定

無。原列的「用 AI 審稿分數當修稿進度指標」，2026-12-08 維護者回覆「可以」，照建議方式借：不設自動門檻、每輪交作者決定、驗收換獨立審讀，併入 ST9。

## 落點

2026-12-08 第一批已做：ST1、ST2、ST9、ST10，加上 ST4 的一部分（`manuscript-review` 會議稿檢查要求每張表標規模、不同規模的增量不並列比較）。先寫 eval 再改 skill：`evals/` 四份說明各補 MUST／MUST NOT，`evals/cases/` 新增 5 個案例，P1–P4 整理成 `evals/fixtures/manuscript-review-integrity-audit/paper-summary.md`（我們自己的摘要，不收原 PDF）。全部 Draft，只跑過靜態與離線檢查，沒跑模型，也沒用真實稿件實跑。

其餘（ST3、ST4 其餘部分、ST5–ST8、ST11–ST14）下一批做。只借思路，README 已致謝：ScientistTwo（Nam、Yoon 等，Google Cloud AI Research）。
