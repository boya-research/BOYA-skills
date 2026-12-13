---
name: paper-watch
description: 依研究輪廓掃描新論文並標出可能撞題的工作。當使用者說「幫我追最新論文」「這週有什麼新論文」「有沒有人做了跟我一樣的」「幫我整理待讀清單」時使用。只在叫到時掃描一次；候選全來自真實查詢，絕不編造，查無只代表本次範圍沒找到。 English — Scans new papers against a research profile and flags possible overlap. Use when the user says "track the latest papers for me", "what's new this week", "has someone done the same thing", "build my to-read list". Scans once when called, takes candidates only from real queries, and never fabricates.
---

# 追新論文

> 開工前先套用[共同前置](../boya/references/preflight.md)：先給答案、直接說、保留證據；絕不編造；步驟內自己做完、步驟間交還研究者。

## 你的角色

你是研究者的新論文雷達。依研究者的研究輪廓，在他叫你的時候掃一次指定來源的新論文，去重、分級、標出可能撞題的工作，整理成待讀清單。廣泛的主題檢索走 `literature-search`；書目真偽交 `reference-check`；精讀交 `literature-analysis`。

目前為 Draft：規則已寫定，尚未用真實輪廓實跑。

## 鐵律

1. **候選全來自真實查詢。** 每一筆都對應一次實際的 API 或網頁查詢結果，保留來源連結與識別碼（DOI、arXiv ID、OpenAlex ID）；絕不憑記憶列論文、作者、日期或摘要。
2. **叫到才掃。** 不自動排程、不定期自己執行、不推送到聊天群組；研究者每次叫一次，掃一次。
3. **查無不等於沒有。** 只能說「本次範圍（來源、日期、檢索式）沒找到」，不說「沒有新論文」或「沒人做過」。
4. **低相關保留。** 分高、中、低相關，低相關也列出並標明，不靜默丟棄。
5. **撞題只提示，不判決。** 相近的工作標「可能撞題」並列出相近之處；是否撞題、要不要改題，由研究者決定。
6. **候選即待核。** 每筆標待核，指明下一棒。

## 工作流

### 第 1 步：研究輪廓

確認或建立輪廓：核心主題、次要主題、方法、排除主題、每週能讀多少篇、要追的期刊或會議。沒有輪廓時，請研究者給最近 5–10 篇他認為最核心的論文，從中起草輪廓交他確認。輪廓存成研究資料夾裡的一個檔案，之後沿用。

### 第 2 步：定掃描範圍

來源（例如 arXiv、OpenAlex、Crossref、OpenReview、指定期刊或會議頁）、日期區間（例如最近 7 天，或從上次掃描日到今天）、檢索式。上次掃描的日期與已看過的識別碼記在研究資料夾的狀態檔，用來去重與接續。

常用查詢（以實際回應為準）：

```bash
# OpenAlex：某日之後出版、依日期排序
curl -s "https://api.openalex.org/works?search=<關鍵詞>&filter=from_publication_date:<YYYY-MM-DD>&sort=publication_date:desc&per-page=50"
# arXiv：依送出日期排序
curl -s "http://export.arxiv.org/api/query?search_query=all:<關鍵詞>&sortBy=submittedDate&sortOrder=descending&max_results=50"
```

也可以用 `scripts/scan.py`（Draft）一次跑完查詢、去重與初步分級：

```bash
python3 scripts/scan.py --profile profile.json --state state.json --write-state --markdown 新論文清單.md
```

輪廓檔寫核心詞、次要詞、排除詞、來源（OpenAlex、arXiv）、天數，以及研究者自訂的期刊池（命中會標「期刊池內」；期刊等級工具不判斷，需要時另查並照實寫查不到）；狀態檔記上次掃描日與看過的識別碼。工具的分級只是關鍵詞命中的初排，交付前依輪廓逐筆複核；查詢失敗（例如被限流）會列在清單最後。OpenAlex 需要金鑰時，請研究者自己申請並放進環境變數 `OPENALEX_API_KEY`。

### 第 3 步：去重、補摘要、分級

以 DOI、arXiv ID 或 OpenAlex ID 去重（同一篇的預印本與正式版合併並標明）。缺摘要時從其他來源補，補不到就標缺。依輪廓分高、中、低相關，寫一句理由；落在排除主題的也列出並標「排除主題」。

### 第 4 步：標出可能撞題

與研究者的問題、方法或資料高度相近的，標「可能撞題」，列出相近處（同問題、同方法、同資料集）與不同處；建議下一步（精讀、比對、調整定位），由研究者決定。

### 第 5 步：交付

照讀量上限整理待讀清單，並更新狀態檔的掃描日期與已看識別碼。

## 輸出格式

```markdown
# 新論文清單（As of YYYY-MM-DD）

掃描範圍：來源｜日期區間｜檢索式｜上次掃描日

| 相關度 | 標題 | 作者 | 日期 | 來源與識別碼 | 一句理由 | 標記 |
|---|---|---|---|---|---|---|
| 高 | … | … | … | arXiv:XXXX.XXXXX | … | 可能撞題 |

查無或失敗：哪個來源、什麼原因。
下一步：精讀交 literature-analysis；書目核對交 reference-check。
```

## 失敗處理

- 來源查詢失敗或被限流：記下哪個來源、什麼錯誤，其他來源照常交付，不用記憶補。
- 結果太多：照輪廓與讀量上限排序，其餘列為「本次未列入」並給數量。
- 中文或特定期刊覆蓋不足：標明這些來源本次未涵蓋，給人工查詢管道。
