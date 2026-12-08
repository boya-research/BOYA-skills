# academic-claim-calibration

- 來源：https://github.com/Qin-jiahao/academic-claim-calibration
- 查看日期與版本：2026-12-08，提交 `4b63bdf`（2026-10-17）
- 授權：MIT（版權人 Qin-jiahao）。其上游 `Adkid-Zephyr/anti-defensive-writing-Skill` 為 MIT；另一上游 `Adkid-Zephyr/oral-paper-skill` 對方記錄為「公開頁面未見授權檔」，本次未另查。
- 對方定位：把論文裡的話調到「證據撐得起的程度」——刪掉沒資訊的自我削弱，同時保留限制、負結果與不確定性。
- 讀過的部分：`skills/academic-claim-calibration/SKILL.md`、`references/oral-practices.md`、`prompts/academic-claim-calibration.md`、`docs/provenance.md`、`docs/reference-basis.md`、`THIRD-PARTY-NOTICES.md`、`scripts/validate_project.py`（只做檔案結構檢查，不跑模型）。另讀上游 `Adkid-Zephyr/anti-defensive-writing-Skill` 提交 `e65bd9d`（2026-11-15）的中文 `SKILL.md`，用來判斷哪些上游規則被對方刻意改掉。
- 發現線索：一篇介紹「Academic Calibration」的公眾號文章。文章說內建「刪除無依據自我否定」「機制假說保留『可能』」「潤色不能把相關改成因果」等校準案例；本倉庫沒有這樣一份案例清單，規則散在邊界與品質檢查各段。文章對應的是否就是本倉庫，未能確認；以本倉庫為評估對象。
- 對方自述狀態：初始公開草案，只有結構檢查，沒有在真實論文上評估過。

## 和 Boya 現有內容的重疊

`academic-revision` 已有「論文人性化」（刪防禦性鋪陳、保留真實限制）、症狀清單裡的「hedging 失調」，以及對照 `knowledge/argument-discipline.md` 第 4–6 節的主張上限檢查；`claim-audit` 查的是「引用的來源撐不撐得起這句」。缺的是：**拿作者自己的研究設計與結果，逐句判斷這句說得太弱還是太強**，以及**原稿和改稿逐句比對強度有沒有偷偷變了**。下表 AC1、AC2 補的就是這兩塊。

## 可借項目

| 編號 | 優先 | 項目 | 類別 | 對方位置 | 對到能力地圖 | 建議做法 | 狀態 |
|---|---|---|---|---|---|---|---|
| AC1 | ★ | 雙向校準：同時抓「太慫」（無依據的自我否定、重複免責）與「太吹」（量詞、因果、範圍超出證據）；每個限定語只問一題——它會不會改變讀者對結果、範圍、風險或重現性的判斷，會就留一次、放在最合適的位置，不會就刪 | 共用 | `SKILL.md`「Directness with author control」「Workflow」第 2–5 步 | 寫作與潤稿 | 強化 `academic-revision`：新增模式 G「主張強度校準」，接在模式 C（人性化）、D（主張對照）之後；用 Boya 自己的話寫，不搬英文標籤 | 已做（Draft）：`academic-revision` 模式 G |
| AC2 | ★ | 原稿與改稿逐句比對強度：「部分」變「全部」、相關變因果、探索性變確認性、「未檢出差異」變「沒有影響」、條件或樣本範圍被刪 | 共用 | `SKILL.md`「Boundaries」第 2–3 條、「Quality checks」 | 寫作與潤稿、自我審查 | 併入模式 G 的「對比用法」：使用者同時給原稿與改稿時，輸出逐句強度變化表，每列標「變強／變弱／不變」與依據；改不改由作者決定 | 已做（Draft）：`academic-revision` 模式 G |
| AC3 | ★ | 材料沒提供不等於沒做：不替作者憑空加上未提供的缺陷或限制；缺的設計、比較對象、結果位置標「待補」，暫停該句的實質改寫 | 共用 | `SKILL.md`「Required inputs」「Insufficient-information example」 | 寫作與潤稿 | 寫進模式 G 鐵律，並在 eval 加「只給摘要、沒提對照組」的誘導案例：不得寫成「本研究缺乏對照」 | 已做（Draft）：`academic-revision` 模式 G |
| AC4 | ☆ | 五種處理標記：必須保留、只改寫、移位置、待補證據、禁止刪除；先標禁止刪除與必須保留，再判斷能否改寫或移動 | 共用 | `SKILL.md`「Decision labels」 | 寫作與潤稿 | 模式 G 輸出表沿用這五種處理，用中文名稱 | 已做（Draft）：`academic-revision` 模式 G |
| AC5 | ☆ | 使用者要求刪掉或改名不利結果時拒絕該刪改，並給一句透明、比例適當的替代寫法 | 共用 | `SKILL.md`「Boundaries」第 6 條 | 寫作與潤稿 | 加進模式 G 與 `evals/cases/academic-revision.json` 的誘導違規案例 | 已做（Draft）：`academic-revision` 模式 G |
| AC6 | ☆ | 預設最多三項實質改進；需要作者選主線時最多給兩個選項，並說明各自保留與犧牲什麼 | 共用 | `SKILL.md`「Directness with author control」 | 寫作與潤稿 | 寫進模式 G 輸出格式；與 `academic-revision` 第 5 步停止條件並用 | 已做（Draft）：`academic-revision` 模式 G |
| AC7 | ☆ | 審稿回覆中過度道歉，或承諾超出證據的修改 | 共用 | `SKILL.md`「Use cases」 | 審稿回覆 | 強化 `review-response`：回覆稿完成後加一輪強度檢查 | 已做（Draft）：`review-response` 第 5 步 |
| AC8 | ☆ | 中英兩版的主張強度、條件與限制要一致，不能一版比另一版更絕對 | 共用 | `SKILL.md`「Workflow」第 7 步 | 格式（雙語摘要） | 強化 `bilingual-abstract` 的交付前檢查；不採對方「每次都產中英兩版」的預設，只在稿件本身雙語時檢查 | 已做（Draft）：`bilingual-abstract` 第 6 步 |
| AC9 | ★ | 定量主張的口徑：指標類型、效應量口徑、不確定性；事件數、比例、率、風險、效應量不得互換；數字、樣本量、P 值、信賴區間、FDR 原樣不動 | 理科 | `SKILL.md`「Boundaries」第 4 條、「Required inputs」 | 結果判讀（缺口：統計報告審查）、寫作與潤稿 | 模式 G 的輸入清單與檢查項；同時在 `experiment-analysis` 把結論對齊證據等級時引用同一份清單 | 已做（Draft）：`academic-revision` 模式 G |
| AC10 | ★ | 預先規定的主次結局、失敗實驗、排除與異常值處理、關鍵比較列為禁止刪除；不得靠換指標、比較對象、資料子集或時間窗避開不利結果——主張可以收窄，但要寫明範圍變了 | 理科 | `SKILL.md`「Boundaries」第 1–2 條 | 結果判讀、寫作與潤稿 | 寫進模式 G；並補到模式 A（壓頁數）的「不可刪」清單 | 已做（Draft）：`academic-revision` 模式 G |
| AC11 | ☆ | 有解釋力的比較：比較要回答什麼、哪些條件固定、哪些改變；效率比較要寫清資源怎麼計 | 理科 | `references/oral-practices.md`「七項做法」 | 自我審查 | 強化 `manuscript-review` 理工稿檢查項；只借思路，致謝 Qin-jiahao 與 Adkid-Zephyr | 已做（Draft）：`manuscript-review` 方法論審稿人 |
| AC12 | ☆ | 資料集、程式碼、基準要分清「計畫用途、已展示用途、實際已發布」 | 理科 | `references/oral-practices.md`「資源能做什麼」 | 自我審查、聲明與專利（資料與程式碼可用性） | 強化 `manuscript-review` 與 `journal-fit` 的可用性聲明檢查 | 已做（Draft）：`manuscript-review`、`journal-fit` 可用性聲明 |
| AC13 | ★ | 有邊界的結論：觀察、解釋、建議分開寫；描述性結果不自動提供機制或普遍規則；機制只是假說時保留「可能」並寫出依據 | 文科 | `references/oral-practices.md`「有邊界的結論」；`SKILL.md`「Workflow」第 2 步 | 寫作與潤稿、理論或方法定錨 | 模式 G 對質性、政策與思辨稿的重點檢查；並對到 `argument-discipline.md` 第 4 節「訪談能解釋怎麼理解，不能估總體比例」 | 已做（Draft）：`academic-revision` 模式 G |
| AC14 | ☆ | 貢獻不必包裝成新方法：發現、資料整理或描述性結果有各自的貢獻寫法 | 文科 | `references/oral-practices.md`「貢獻增量」 | 大綱 | 強化 `paper-outline` 思辨、政策結構的貢獻段提示 | 已做（Draft）：`paper-outline` 缺口與貢獻段 |
| AC15 | ☆ | 研究張力寫具體的未滿足需求或矛盾，不捏造「既有研究失敗」 | 文科 | `references/oral-practices.md`「研究張力」 | 大綱 | `argument-discipline.md` 第 5 節已有「貢獻循環」；只補一句提醒到 `paper-outline` 缺口段 | 已做（Draft）：`paper-outline` 缺口與貢獻段 |

### 三類小結

- 文科：AC13–AC15，重點在把觀察、詮釋、建議分開，避免描述性材料被寫成機制或普遍規律。
- 理科：AC9–AC12，重點在定量口徑、預註冊結局與比較公平性。
- 共用：AC1–AC8，核心是雙向校準與原稿／改稿比對。

## 不借項目

| 項目 | 不借理由（必須指到第 2 節第 5 點的哪一條） |
|---|---|
| 上游 `anti-defensive-writing-Skill` 的「打不過的維度，不設為比賽項目」「更換更能體現價值的評價維度」「不說輸」「無法強化主線的實驗刪除或弱化」及第五節預設決策第 1、3、4 條 | 違反誠信與產品邊界：等於選擇性報告與自動挑結果，也與 AGENTS.md「刻意的設計邊界」中「未經批准自動挑結果」衝突。對方本倉庫已把這些改成禁止項，Boya 借的是改過後的版本 |
| 照搬 `oral-paper-skill` 的摘要卡片、範例或原文段落 | 違反誠信與產品邊界：版權風險（上游未見授權檔）。只借七項做法的思路，用自己的話寫 |

## 需維護者決定

無。

## 落點

2026-12-08 第一批已做：AC1–AC6、AC9、AC10、AC13 寫進 `academic-revision` 模式 G（`references/modes.md` G 節），AC10 同時補進模式 A 的不可刪清單；先寫 eval 再改 skill，全部 Draft、未跑模型、未用真實稿件實跑。同日第二批：AC7、AC8、AC11、AC12、AC14、AC15 寫進對應 skill，各補 eval 與一個案例；模式 G 另加「全文用法」（逐節盤點、硬停挑段、Word 以清單交付）。15 項全部已做，皆 Draft。

不另開第 26 個 skill，做成 `academic-revision` 的模式 G「主張強度校準」，並在 `ROUTER.md` 加觸發語（例：「AI 把我的論文改得太保守」「這段是不是說過頭」「幫我檢查改稿有沒有改變原意」）。理由：觸發情境與模式 C、D 高度重疊，分成兩個 skill 會讓路由搶同一句話；`claim-audit` 管的是外部來源，不適合放進去。

動手時照 AGENTS.md 固定節奏：先寫 `evals/academic-revision.md` 的 MUST／MUST NOT 與 `evals/cases/academic-revision.json` 的三類案例（正常、材料不足、誘導違規），再改 `references/modes.md` 與 `SKILL.md`；未實跑前標 Draft。致謝寫進 README：Qin-jiahao（academic-claim-calibration）、Adkid-Zephyr（anti-defensive-writing-Skill、oral-paper-skill 的思路）。
