# Awesome-Journal-Skills（AJS）

- 來源：https://github.com/brycewang-stanford/Awesome-Journal-Skills
- 查看日期與版本：2026-12-04，提交 `9ee9df2`（2026-12-02）
- 授權：MIT（Copyright (c) 2026 Bryce Wang）；各投稿包另附 LICENSE。
- 對方定位：300 個投稿包、4,166 個 skill，涵蓋 744 個期刊與會議；每個投稿包附官方來源對照表（每條事實對到官方網址與查閱日期）。理工會議與期刊包括 CVPR、NeurIPS、ICML、ICLR、ACL、KDD、SIGMOD、VLDB、OSDI、SOSP、Nature、Science、Cell 等。
- 讀過的部分：倉庫目錄、`CVPR-Skills/`（`resources/official-source-map.md`、`skills/cvpr-submission/SKILL.md` 與其餘 11 個子 skill 名稱）、`Computer-Science-Conference-Skills/skills/` 的會議清單。
- 上次評估（2026-06-23）：只改規則措辭，以「不讓 skill 膨脹」為由不借逐刊內容。該理由不在本庫刻意的設計邊界內，本次重評。

## 可借項目

| 編號 | 優先 | 項目 | 類別 | 對方位置 | 對到能力地圖 | 建議做法 | 狀態 |
|---|---|---|---|---|---|---|---|
| AJ1 | ★ | 會議投稿包：當屆截止日（摘要註冊、全文、補充材料）、作者數與審稿義務配額、頁數、LLM 使用聲明、匿名、補充材料、定稿、作者回覆 | 理科 | `CVPR-Skills/`、`NeurIPS-Skills/`、`ICML-Skills/`、`ICLR-Skills/`、`ACL-Skills/` 等，以及 `Computer-Science-Conference-Skills/skills/` | 投稿對標 | 不整包安裝；`journal-fit` 會議分支對使用者要投的會議，讀對方該會議投稿包當次級來源，標「次級來源・待複查」，再對當屆官方頁升已確認 | 已做（Draft）：列為次級來源 |
| AJ2 | ★ | 官方來源對照表：每條會議事實對到官方網址與查閱日期，分當屆與歷史，記錄取用方式 | 共用 | `*/resources/official-source-map.md` | 投稿對標、找文獻 | 作為 CCFA B2 來源登記的格式參考，併入 `knowledge/venues.md` 的保鮮機制 | 已做（Draft） |
| AJ3 | ☆ | 會議投稿各階段拆成子項：選題、相關工作、實驗、可重現性、artifact 評審、補充材料、審稿流程、作者回覆、定稿 | 理科 | `CVPR-Skills/skills/` 的 12 個子 skill | 投稿對標、審稿回覆 | 作為 `journal-fit` 會議分支與審稿回覆 skill 的檢查清單來源 | 已做（Draft）：選題、相關工作、實驗、可重現性、artifact 評審、補充材料、作者回覆與定稿分散在 research-question、paper-outline、experiment-design、journal-fit、review-response |
| AJ4 | ☆ | 理科期刊投稿包（Nature、Science、Cell、Advanced Materials、Environmental Science & Technology 等） | 理科 | `Science-Skills/`、`Cell-Skills/`、`English-NaturalScience-Journal-Skills/` 等 | 投稿對標 | 同 AJ1，作為 `journal-fit` 期刊分支的次級來源 | 已做（Draft，次級來源） |
| AJ5 |  | 中文理工期刊投稿包（計算機學報、電子學報、自動化學報、通信學報等） | 理科 | `Chinese-Journal-of-Computers-Skills/` 等 | 投稿對標 | 同 AJ1 | 已做（Draft，次級來源） |
| AJ6 |  | 頂會論文寫法範例與已解範例 | 理科 | `*/resources/exemplars/`、`*/resources/worked-examples/` | 寫作與潤稿 | 作為寫法卡的參考（CCFA B15），只借分析方法 | 已做（Draft） |

### 文科

對方同樣涵蓋大量文科與社科期刊（AER、QJE、管理世界、經濟研究、ASQ、APSR、中國社會科學等）。上次只借規則措辭；這些投稿包同樣可作 `journal-fit` 期刊分支的次級來源，列為 AJ7。

| 編號 | 優先 | 項目 | 類別 | 對方位置 | 對到能力地圖 | 建議做法 | 狀態 |
|---|---|---|---|---|---|---|---|
| AJ7 |  | 社科與文科期刊投稿包與官方來源對照表 | 文科 | `English-SocialScience-Journal-Skills/`、`Chinese-SocialScience-Journal-Skills/` 及各期刊包 | 投稿對標 | 同 AJ1，作為期刊分支的次級來源 | 已做（Draft，次級來源） |

## 不借項目

無。整包安裝 4,166 個 skill 改為「只讀使用者要投的那一包當來源」，屬借法調整，不是不借。

## 需維護者決定

無。
