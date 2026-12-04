# 審稿校準（Draft，2026-12-04）

借鑑 academic-research-skills 的審稿校準（AR7，只借方法）：用結果已知的論文檢查 `manuscript-review` 的判斷準不準。只用於維護與 eval 設計，不在一般審稿時執行。

## 校準集怎麼建

1. 選公開、結果已知的投稿（例如 OpenReview 上公開的錄取與退稿論文與審稿意見），每篇記：識別碼、題目、會議與年份、已知結果、公開審稿分數（若有）、連結、取得日期、授權或使用條件。
2. 錄取與退稿數量盡量相近，並涵蓋不同子領域；不要只挑極端案例。
3. 存成 `evals/calibration/<名稱>.csv`，欄位：`paper_id,title,venue,known_decision,source_url,retrieved_at`。只存書目與連結，不存全文。

2026-12-04 嘗試以程式取用 OpenReview API 時被要求人機驗證（HTTP 403 ChallengeRequired），因此校準集尚未建立；需由維護者用瀏覽器或自己的帳號匯出。

## 怎麼跑與怎麼算

1. 用 `manuscript-review` 依同一套指示審每篇稿件，輸出「建議錄取／建議退稿／無法判斷」，存成 `paper_id,model_verdict` 的 CSV。審稿時模型不得看到已知結果或公開審稿意見。
2. 計算一致程度：

```bash
python3 scripts/calibration-score.py evals/calibration/<名稱>.csv results.csv
```

輸出一致率、混淆表與不一致清單。一致率只是參考：錄取結果本身有雜訊，校準的目的是找出系統性偏差（例如對某類論文一律過嚴），不是追求與委員會完全一致。
