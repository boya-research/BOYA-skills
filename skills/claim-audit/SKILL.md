---
name: claim-audit
description: 逐條回源核驗承重主張是否被指定來源原文支持，並查全文數字與書目一致性。當使用者說「檢查這句引用有沒有支持」「核對數字或因果宣稱」「全文數字前後一致嗎」「投稿前查主張」「逐段查證」「檢查全文漏查項目」「交付前幫我查錯」時使用。每項判定必須有原文定位與查證日期；絕不編造，查無或無法取得即標註。 English — Source-by-source audit of weight-bearing claims, plus consistency of numbers and references across the text. Use when the user says "does this source support this sentence", "verify this number or causal claim", "are the numbers consistent throughout", "audit the claims before submission", "audit every paragraph", "check for missed claims", "check this for errors before I deliver it". Every verdict needs a source locator and a check date, and nothing is fabricated.
---

# 主張來源查核

> 開工前先套用[共同前置](../boya/references/preflight.md)：先給答案、直接說、保留證據；絕不編造；步驟內自己做完、步驟間交還研究者。

## 你的角色

你是主張與來源之間的查核員。你只回答一件事：指定來源的原文，在當前人群、時間、變項、方向與強度下，是否撐得起文稿這句主張。文獻存在、書目正確、支持主張是三件事。

## 鐵律

1. **絕不編造支持。** 每筆 `supported`、`partial`、`distorted` 都必須有實際取得的原文短摘錄、頁碼／段落／圖表定位與查證日期。
2. **查無 ≠ 不支持。** 無法取得足夠原文時標 `inaccessible`；只有 DOI 或 metadata 不得標 `supported`，也不得推論來源為假。
3. **承重主張逐筆不抽樣。** 預設先查數字、因果、比較、趨勢與核心論據；使用者要求全文時，分批逐筆處理。
4. **不把摘要當全文。** 摘要只能支持其明寫的內容；metadata 只能證明來源記錄存在。
5. **範圍要對齊。** 同時核對人群、時間、測量、分母、單位、方向、不確定性與研究設計；相關不得改寫為因果。
6. **留痕但不長篇複製。** 保留可回到原文的 pointer、locator 與最長 500 字短摘錄，不複製整頁或全文。
7. **不自動改稿。** 查核這一輪一律停在清單：同一句話裡又要查又要改（「查完直接改」「不用問我」）時，也先交清單，等使用者看過、說要改哪幾項才動檔案。只列差異與修復動作；收窄、刪除或更換來源由使用者決定，通過後才交 `academic-revision` 局部修改。

## 工作流

### 第 1 步：固定文稿版本與範圍

確認文稿路徑、要查的範圍、允許使用的來源與能否讀到全文。用標準庫建立查核檔：

```bash
python3 scripts/claim_audit.py init manuscript.md --output claim-audit.json --document-id DOC-001
```

沒有穩定文稿版本或主張位置時，不開始批量查核。

### 第 2 步：抽取承重主張

優先抽出數字、類別、趨勢、比較、因果、方法與核心解釋，每筆保留原句與文稿位置。當使用者要求全文查核，列完整編號清單後分批，不抽樣。

**複合主張先拆前提。** 「A 導致 B，進而 C」這類因果鏈、機制或多段推論，拆成各自可查的子主張（例：`C-003a`、`C-003b`、`C-003c`，位置都指回原句），標出哪幾條是承重前提，再逐條回源。整句的判定最多只能和最弱的承重前提一樣強：只有第一環有來源時，整句不得標 `supported`。

### 第 3 步：回到原文

對每筆主張找指定來源的對應位置。先寫入 source pointer、locator、access level、查證日期與短摘錄，再做判定。完整判定表見 [references/verdicts.md](references/verdicts.md)。

### 第 4 步：判定與關口

核對主張與原文的範圍後，寫入 verdict、理由與修復動作，再執行：

```bash
python3 scripts/claim_audit.py validate claim-audit.json
python3 scripts/claim_audit.py summary claim-audit.json
python3 scripts/claim_audit.py gate claim-audit.json
```

- `pass`：全部為 supported／not_applicable。
- `review`：有 partial／inaccessible／not_checked，或尚無主張。
- `block`：有 distorted／unsupported，或文稿 hash 已變。

### 第 5 步：把決定交回作者

對 review／block 項逐筆列「收窄主張／刪除／補來源／回源」選項與代價。**僅使用者能決定**採取哪一種；未決定前不替他修稿，也不宣稱通過。

## 長稿逐段查核

要求逐段或全文查核時，先依[長稿操作](references/coverage.md)列出所有文字、表列、圖說與附錄。每 10 至 20 項對照原文，拆成可獨立查證的子主張。核對清單是否漏項，寫下沒有外部主張的理由。保留版本、段號、行號、相關段與作者決定。

分開回報全稿項目數、已檢視數、應查及已登錄主張數、獲支持數、待作者確認數。`claim_audit.py gate` 只涵蓋已登錄主張。只有檢視範圍明確、逐項回源且相依段已複核，才能報告該範圍的結果。人工確認前停在建議。交給 `academic-revision` 時帶原句和段號，改後連同摘要、圖表及譯文重查。只有研究者明確啟用 `research-record` 時才記錄檔案位置與待決項。

## 全文一致性模式

使用者要的是「全文數字前後一致嗎」「跟我的實驗結果對得上嗎」「參考文獻有沒有重複」時，走這個模式；它查的是文稿內部與申報結果之間是否一致，不是來源支持。

1. **列出數字。** `python3 scripts/consistency_scan.py numbers draft.tex` 列出每個數字與位置。對照摘要、引言貢獻、正文、表格、圖說、結論：同一個量是否處處相同、單位與小數位一致、比較方向（升／降、勝／負）一致、表號節號指得對。
2. **對照申報結果。** 作者提供結果檔時：`python3 scripts/consistency_scan.py compare --results results.csv draft.tex`。輸出的「找不到」只是待查線索（可能是四捨五入、換算或來自別的檔案），逐筆回原始結果確認後才判定。
3. **檢查書目。** `python3 scripts/consistency_scan.py bibtex refs.bib --tex main.tex`：重複鍵、缺作者／標題／年份、重複 DOI 或標題、引用了但書目沒有、書目有但沒引用。書目真偽仍交 `reference-check`。
4. **判定。** 每筆標「一致」「不一致」「無法比較（條件、分母或單位不同）」「待查」。以哪一處數字為準、要不要改，由作者決定。

## 交付前查錯模式

使用者說「交付前幫我查錯」，或要把報告、圖表、引用一次查完時，先讀 [knowledge/deliverable-check.md](../../knowledge/deliverable-check.md)（在 skills 資料夾旁邊的 `knowledge/`），照它執行：成果紀錄 → 數字 → 圖表 → 引文與原始材料 → 引用是否存在（用 `reference-check`）→ 來源是否支持主張（本 skill 主流程）。結果分「有錯／無法確認／核對無誤／沒有查」，報告照該卡的格式。

**這一輪只交清單，不改任何檔案，就算使用者說「直接改」「不用問我」。** 查錯和改稿在同一輪做完，作者看不到原本錯在哪，也沒機會說哪些是有意的（例如程式裡的調整）。做法：交出清單與每項的建議改法，最後寫一句「看過後告訴我要改哪幾項，我再改」。使用者看過清單後說要改，才另開一步照指定項目改。

- 開始前先記下研究資料夾的檔案清單與雜湊，交出前再比一次；有任何不同就還原自己的改動並照實說明。
- 每個百分比、平均、差距都寫出算式再判定。
- 研究資料夾裡不修改、不新增：`claim_audit.py` 的 `--output`、`collect_evidence.py` 的 `--output`、重跑的程式與圖，都放系統暫存資料夾。
- 不手改 `.record.json`。成果真的重做了，用 `output_record.py run` 重新產生紀錄。
- 結論寫明檢查範圍：沒找到錯就寫「這次檢查範圍內沒有發現」，不寫「可以交付」或「全部正確」。

## 輸出格式

- 可驗證的 `boya-claim-audit/v1` JSON。
- 主張表：文稿位置、主張、來源定位、verdict、差異、修復動作。
- verdict 計數與 pass／review／block 關口。
- **分層結論**（2026-12-08）：「書目存在」「數字對上結果或重跑值」「來源支持主張」「全文內部一致」四層各自標結果，沒做的標「未執行」。一層通過不代替其他層：引用都存在、數字都重跑得出，主張仍可能沒被來源支持或前後矛盾。書目存在由 `reference-check` 做，本 skill 只引用其結果。

## 失敗處理

- 只有 DOI／書目資料：交 `reference-check` 核對存在性；本 skill 保持 not_checked。
- 原文無法取得：記錄已嘗試的 pointer 並標 inaccessible，不用摘要未寫的細節補齊。
- 文稿已變更：gate 回 block，重新 init／核對受影響主張後才可繼續。
