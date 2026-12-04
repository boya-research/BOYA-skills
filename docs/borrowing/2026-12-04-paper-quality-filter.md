# paper-quality-filter

- 來源：https://github.com/yilaai/paper-quality-filter
- 查看日期與版本：2026-12-04，提交 `679cdf3`（2026-06-24）
- 授權：程式 MIT；README 提醒資料集再散布與商用前需另看資料來源限制。
- 對方定位：用本地資料表（JCR 分區與影響因子、中科院分區、CCF 會議等級、EI、中文核心期刊）幫論文清單排「先讀順序」，附排序腳本。
- 讀過的部分：`SKILL.md`、`docs/data-schema.md`、`references/` 四份資料表的結構與筆數、`scripts/rank_papers.py` 與測試、`examples/`。
- 上次評估（2026-06-30）：以「理工本位分區撞本庫設計邊界」整套不採用，只借 venue 證據概念。本次重評。

## 可借項目

| 編號 | 優先 | 項目 | 類別 | 對方位置 | 對到能力地圖 | 建議做法 | 狀態 |
|---|---|---|---|---|---|---|---|
| PQ1 | ★ | CCF 會議等級對照表（971 筆，會議縮寫對應 A／B／C） | 理科 | `references/ccf_conferences.json` | 找文獻、投稿對標 | 收進 `knowledge/` 作次級來源，標「無版次日期・待複查」；用 CCF 官方目錄核出版次後才升已確認 | 已做（Draft）：knowledge/ccf-conferences.json，含已知問題 |
| PQ2 | ☆ | 從 BibTeX、RIS、CSV、JSON、Markdown 抽出 venue 欄位並正規化比對的腳本與測試 | 共用 | `scripts/rank_papers.py`、`scripts/test_rank_papers.py`、`docs/data-schema.md` | 找文獻 | 強化 `literature-search` 的出處提示，改成讀 Boya 自己帶來源與日期的名單 | 已做（Draft） |
| PQ3 | ☆ | 分級只代表先讀順序、不代表品質；只有標題時比對有限；未命中不代表論文差 | 共用 | `SKILL.md`「Core Principle」 | 找文獻 | 已有同類規則，補上「只有標題」的提醒 | 已做（Draft） |
| PQ4 | ☆ | 先讀分層：強烈推薦／值得保留／可作補充／依據不足，每層附證據 | 共用 | `SKILL.md`「Recommendation Tiers」 | 找文獻 | 強化 `literature-search` 出處提示的呈現；門檻由使用者確認後才用 | 已做（Draft） |
| PQ5 |  | EI 收錄來源名單、中文核心期刊標記（北大核心、CSSCI、AMI、科技核心） | 共用 | `references/eiiRankingName.json`、`references/chinese_journal_tags.json` | 找文獻 | 作為次級來源比對線索，標「無版次日期・待複查」，承重前回官方名單 | 已做（Draft） |
| PQ6 | ☆ | JCR 分區與影響因子、中科院分區資料表（22,496 筆） | 共用（理科為主） | `references/journal_scores.json` | 找文獻 | 維護者 2026-12-04 決定要借。守法做法：不把資料檔放進 Boya 公開倉庫；提供小工具讓使用者從對方 GitHub 下載到自己電腦的資料夾，比對時讀本機檔。每筆結果標「次級來源（paper-quality-filter，未標版次年份）・待複查」，影響因子與分區不寫成已確認；承重前回 JCR／中科院官方核對 | 已做（Draft） |

### 文科

`chinese_journal_tags.json` 的 CSSCI、北大核心、AMI 標記對文科直接有用（PQ5），與 `knowledge/venues.md` 既有文科名單互相比對。

## 不借項目

無。原列不借的 JCR／中科院分區資料表，2026-12-04 經維護者決定改借（PQ6），以「不在公開倉庫轉發、使用者本機下載」的方式處理版權風險，以「標次級來源・待複查」處理缺來源日期。

## 需維護者決定

無。
