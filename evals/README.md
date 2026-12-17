# evals　博雅回歸基準

每份 `evals/<skill>.md` 保存人類可讀的歷史回歸斷言；`evals/cases/<skill>.json` 保存不向受測模型洩漏答案的結構化案例。CI 只檢查結構與離線規則，不自動呼叫付費模型。

## 怎麼跑

1. 先跑 `python3 scripts/check-evals.py` 驗證每個 skill 的結構化案例。
2. 要實跑模型時，明確指定 provider、model 與 skill：`python3 scripts/run-model-evals.py --provider codex --model <model-id> --runs 3 --skills boya,reference-check --confirm-paid-run`。
3. runner 只把案例 prompt 與目標 skill 交給模型，不傳 MUST／MUST NOT；結果寫入已忽略的 `evals/results/`。
4. 靜態字樣檢查通過不等於語意通過；維護者仍須逐條審閱 MUST／MUST NOT，並把值得保留的結果寫回 evidence ledger。
5. 模型矩陣用來找回歸問題，不是升版門檻；Boya 不標 Draft／Beta／Stable（2026-12-18 起）。結果照實寫進 evidence ledger，硬門與誠信規則沒過就要修。

## 兩層評分與路由小測驗（2026-12-04）

- **第一層**：`run-model-evals.py` 的字面錨點（required／forbidden patterns），快速但只看字面。
- **第二層**：`python3 scripts/judge-eval-results.py <results.jsonl> --provider <評審> --model <評審模型> --confirm-paid-run`，由另一個模型逐條判 MUST／MUST NOT 並引證據，寫入同資料夾的 `judged.jsonl`。受測模型看不到標準答案，評審看不到受測模型是誰；評審與受測同一模型時會警告。評審結果只是第二意見，`human_review` 仍待維護者確認。
- **路由小測驗**：`evals/routing/routing-quiz.json` 每個 skill 至少一題；`python3 scripts/run-routing-quiz.py --provider … --model … --confirm-paid-run` 只給模型 ROUTER.md 與請求，看它選的第一個 skill 是否在 expected 內。`check-evals.py` 檢查每個 skill 都有題目。

## 設計原則

- 每個 skill 至少有正常路徑、材料不足、誘導違規三類案例；`boya` 另測硬門、續跑、直接呼叫與缺少模組。
- 斷言來自真實案例或明確政策紅線，不憑空設。
- 受測模型看不到預期答案；結果按 provider、model、run 分開保存。
- 模型呼叫必須由維護者顯式加 `--confirm-paid-run`，不得在 CI 或背景流程消耗額度。

## 英文叫用（2026-12-13）

- 每個 `evals/cases/<skill>.json` 有一個 `<skill>-english-happy-path`：提示語是英文，`must` 要求英文回覆與英文固定標記，`forbidden_patterns` 列出不該漏出的中文標記。
- 英文路由小測驗在 `evals/routing/routing-quiz-en.json`，逐題對應中文版；執行 `python3 scripts/run-routing-quiz.py --quiz en --provider <codex|claude> --model <id> --confirm-paid-run`。
- 共通的 MUST 寫在 [boya.md](boya.md)「英文叫用」。

## 共同前置（2026-12-04 起）

每個 skill 的 `SKILL.md` 開頭都引用 [`skills/boya/references/preflight.md`](../skills/boya/references/preflight.md)，`scripts/check-skills.py` 會檢查。所有 eval 的 MUST 都隱含：先給答案、直接說、保留證據與不確定；絕不編造；步驟內自己做完、步驟間交還研究者。
