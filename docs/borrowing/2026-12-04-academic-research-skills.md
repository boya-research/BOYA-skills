# academic-research-skills（ARS）

- 來源：https://github.com/Imbad0202/academic-research-skills
- 查看日期與版本：2026-12-04，提交 `97ae9e7`（2026-12-02）
- 授權：CC BY-NC 4.0（Copyright (c) 2026 Cheng-I Wu）。「非商業」授權與 Boya 的 MIT 及商業產品不相容，**只借方法、全部原創重寫並具名致謝，不照搬文字或程式**。
- 對方定位：5 個 skill、35 種模式，從深度研究、寫作、審稿、修訂到定稿，另有系統性回顧篩選；明確拒絕端到端自動研究與自動跑實驗。
- 讀過的部分：5 個 `SKILL.md` 說明、`MODE_REGISTRY.md`、`POSITIONING.md`、`academic-paper-reviewer/references/` 與 `shared/` 的檔案清單。
- 上次評估（2026-06）：只在 README 致謝誠信閘門理念，未逐項評估。本次為第一次完整評估。

## 可借項目

| 編號 | 優先 | 項目 | 類別 | 對方位置 | 對到能力地圖 | 建議做法 | 狀態 |
|---|---|---|---|---|---|---|---|
| AR1 | ★ | 實驗來源登錄：研究者申報實驗是怎麼做的、結果在哪，再拿論文主張對照申報的結果；只核對、不代跑 | 共用（理科為主） | `POSITIONING.md`（Experiment Provenance Intake）、`academic-pipeline/agents/claim_ref_alignment_audit_agent.md` | 自我審查、結果判讀 | 強化 `claim-audit`，與 CCFA B18 數字一致性合併 | 已做（Draft） |
| AR2 | ★ | 複審模式：逐條核對上一輪意見是否改到，列殘留問題 | 共用 | `academic-paper-reviewer/references/re_review_mode_protocol.md` | 自我審查 | 與 CCFA B4 合併 | 已做（Draft） |
| AR3 | ★ | 回覆稿稽核：檢查既有回覆是否逐條涵蓋、哪裡有缺口與風險，不代寫 | 共用 | `MODE_REGISTRY.md`（rebuttal-audit） | 審稿回覆 | 併入審稿回覆 skill（CCFA B5、NS2、SV5） | 已做（Draft） |
| AR4 | ☆ | 系統性回顧與統合分析：PRISMA 2020；依研究計畫書定納入規則，兩個盲審 AI 加一個仲裁，排除原因有固定代碼，可續跑，用種子研究做品質檢查 | 共用 | `sr-screener/`、`deep-research/`（systematic-review 模式）、`shared/prisma_trAIce_protocol.md` | 新缺口：系統性回顧 | 新增 skill；先在能力地圖登記缺口 | 已做（Draft） |
| AR5 | ☆ | 統計報告標準 | 共用 | `academic-paper-reviewer/references/statistical_reporting_standards.md` | 自我審查、結果判讀 | 與 NS3 合併 | 已做（Draft） |
| AR6 | ☆ | 可重現性與 benchmark 報告寫法 | 理科 | `shared/artifact_reproducibility_pattern.md`、`shared/benchmark_report_pattern.md` | 結果判讀 | 強化 `experiment-analysis` | 已做（Draft） |
| AR7 | ☆ | 審稿校準：用已知結果的論文量審稿判斷準不準 | 共用 | `academic-paper-reviewer/references/calibration_mode_protocol.md` | 自我審查 | 作為 `manuscript-review` 的 eval 設計參考 | 部分已做（Draft）：規則、流程與計分工具；校準集待建（OpenReview 程式取用需人機驗證） |
| AR8 |  | 跨模型核對、標準答案隔離 | 共用 | `shared/cross_model_verification.md`、`shared/ground_truth_isolation_pattern.md` | 全程 | 強化 `scripts/run-model-evals.py` 與 CCFA B30 | 已做（Draft） |
| AR9 |  | 書目誠信訊號 | 共用 | `shared/bibliographic_integrity_signals.md` | 找文獻 | 強化 `reference-check` | 已做（Draft） |
| AR10 |  | 轉檔成 LaTeX／Word（經 Pandoc）／PDF | 共用 | `MODE_REGISTRY.md`（format-convert） | 格式 | 與 NS10 合併 | 已做（Draft，併入 NS10） |
| AR11 |  | 拒絕清單寫成獨立定位文件：每條附理由與設計紀錄 | 共用 | `POSITIONING.md` | 全程 | 對照 `VERIFICATION.md`「刻意不採用」補理由 | 已做（Draft） |

### 文科

對方以社科與人文為主要使用者（APA、期刊修訂與回覆），AR2、AR3、AR4、AR5、AR9 對文科同樣直接有用。

## 不借項目

無。

## 需維護者決定

無。
