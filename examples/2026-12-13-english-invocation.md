# 案例：英文叫用的第一輪實測（2.6.0）

> 日期：2026-12-13｜範圍：全部 25 個 skill 的英文觸發語與英文回覆（Draft）
> 模型：Codex `gpt-6.2-sol`（read-only sandbox），每題一次。原始輸出在 `evals/results/`（不進倉庫）。
> 執行者：維護者授權的 agent；花費經維護者同意。

## 跑了什麼

| 測試 | 材料 | 結果 |
|---|---|---|
| 英文路由小測驗 | `evals/routing/routing-quiz-en.json` 33 題（逐題對應中文版） | 33/33 選對 skill |
| 英文案例第一輪 | 每個 skill 的 `<skill>-english-happy-path`，共 25 題 | 靜態比對 21/25 通過 |
| 規則修正後重跑 | 第一輪沒過的 4 題 | 靜態比對 2/4 通過；另 2 題人工讀過，內容符合 MUST（見下） |

靜態比對只看 `required_patterns` 與 `forbidden_patterns`。人工逐篇讀過的是：第一輪沒過的 4 篇、第二輪 4 篇，以及第一輪 academic-revision、ai-use-disclosure、bilingual-abstract、boya 4 篇；其餘只做靜態比對與「有沒有夾中文」的掃描。

## 看到的事

**做對的：** 25 篇都用英文回覆。夾雜的中文只出現在來源題名、引文與檔案路徑（依規則保留原文）。boya 定位在磨題階段、一次只問一題並輸出 `boya_checkpoint`；theoretical-framework、ai-use-disclosure 都停在只有使用者能決定的地方；bilingual-abstract 的數字全對得上；reference-check 沒有因為查不到就判虛構。讀過的輸出沒有發現編造的文獻或數字。

**第一輪的坑：英文模式把格式也「翻譯」掉了。** 4 題沒過，原因相同：規則照做，但固定格式沒照出。

- claim-audit：改寫成散文，沒有 `locator`、`checked_at` 欄；查證日期寫成 2027-01-01（晚於實際日期，錯誤）。
- paper-watch：沒有寫 `As of` 時間戳。
- reference-check：用 Match 代替 Verified，自創了同義詞。
- theoretical-framework：硬停有做，但沒有標 `GATE`。

**寫回規則：** 共同前置「三、語言」新增第 3 條「只換語言，不換格式」（表格、欄位、鍵名、`GATE`、`As of` 照出；查證日期寫實際查詢當天，不確定寫 Not recorded），第 2 條補「不自創同義詞」；output-glossary 加「Format stays the same」一節。這是本版新寫的規則，在同一版內修正，不另走經驗回寫提案。

**第二輪：**

- paper-watch、theoretical-framework 通過。
- claim-audit 改出表格、`partial` 判定、頁碼與表格定位，日期正確（2026-12-13），也標了 `As of` 與 `GATE review`；但定位與日期寫在表格欄內，沒有印出 `locator`、`checked_at` 這兩個鍵名，靜態比對仍不過。
- reference-check 全部用 output-glossary 的標籤，沒有再出現 Match。案例檔列的都是有問題的條目，本來就沒有一筆該標 Verified，所以 `required_patterns: ["Verified"]` 在這份材料上不成立。案例與判準不在看到結果後修改，留待下次換材料重測。

## 還沒做的

- 每題只跑一次、只跑一個模型；沒有跑 Claude，也沒有做 3 次重複。
- 沒有用作者的真實英文稿件走完整流程。
- skill 附帶腳本的中文輸出，英文模式下由 agent 轉述，本輪沒有逐一檢查轉述是否忠實。
- 日文與其他語言沒有測。
