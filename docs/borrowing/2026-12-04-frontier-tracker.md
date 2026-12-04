# frontier-tracker

- 來源：https://github.com/LiAngsong98/frontier-tracker
- 查看日期與版本：2026-12-04，提交 `3a69f90`（2026-05-10）
- 授權：MIT
- 對方定位：個人文獻追蹤：建立研究輪廓，掃描頂刊家族（Nature、Science、Cell、PNAS）與領域期刊的新論文，補摘要、依輪廓篩選，產出日報、週報與待讀清單。原以環境與生態領域為例。
- 讀過的部分：`SKILL.md`、`references/` 全部 6 份、`scripts/` 6 支腳本的用途與參數。
- 上次評估（2026-06-21）：排程、狀態檔、腳本、分區匯入整套不採用，只借「從研究問題撈候選」。本次依「步驟內自己做完」重評。

## 可借項目

| 編號 | 優先 | 項目 | 類別 | 對方位置 | 對到能力地圖 | 建議做法 | 狀態 |
|---|---|---|---|---|---|---|---|
| FT1 | ☆ | 研究輪廓：核心主題、次要主題、方法、排除主題、每週能讀多少；沒有輪廓時從最近 5–10 篇核心論文起草 | 共用 | `references/research-profile-template.md`、`references/example-profile.md` | 追新論文 | 新增追新論文 skill 的輸入；與 CCFA B7 合併 | 已做（Draft，規則；掃描腳本待做） |
| FT2 | ☆ | 使用者叫到時掃描最近 N 天新論文，以 DOI／OpenAlex 去重，記住上次掃到哪裡 | 共用（理科最急） | `scripts/scan_recent_papers.py` | 追新論文 | 單次掃描由使用者觸發；狀態檔放使用者的研究資料夾 | 已做（Draft，規則；掃描腳本待做） |
| FT3 | ☆ | 摘要缺漏三路補齊、依輪廓分類，弱相關保留並標低相關 | 共用 | `scripts/enrich_abstracts.py`、`scripts/screen_by_profile.py` | 追新論文 | 同上 | 已做（Draft，規則；掃描腳本待做） |
| FT4 | ☆ | 頂刊家族種子清單與期刊池規則；分級取不到時照實說，不猜 | 理科 | `references/top-journal-families.md`、`references/source-and-selection-rules.md` | 追新論文 | 理科期刊池起點；電腦科學會議另補 arXiv／OpenReview（CCFA B7） | 已做（Draft，規則；掃描腳本待做） |
| FT5 |  | 日報、週報、待讀清單與提醒的輸出範本；可輸出成 Excel 或筆記；從已篩選資料一次產出週報 | 共用 | `references/output-templates.md`、`references/display-output-options.md`、`scripts/render_display_outputs.py`、`scripts/auto_weekly_report.py` | 追新論文 | 新 skill 的輸出格式 | 已做（Draft，規則；掃描腳本待做） |

### 文科

輪廓、掃描與篩選流程（FT1–FT3、FT5）不分學科；換成文科期刊池即可用。

## 不借項目

無。上次以「無人值守排程」整套不採用，但本次查對方 `SKILL.md`、`README.md` 與腳本，沒有找到排程設定；`auto_weekly_report.py` 也是手動執行、從既有資料產出週報。上次的不借理由不成立。

## 需維護者決定

無。
