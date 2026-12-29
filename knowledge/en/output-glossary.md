# Output glossary: fixed labels in English

> Shared by every Boya skill. The rule files (`SKILL.md`, `references/`) are written in Traditional Chinese; when the user writes in English, reply in English and use the labels below so that output stays consistent across skills. Source of each Chinese label: the skill named in the section heading. Added 2026-12-13 (tested with the English routing quiz and sample cases recorded in `VERIFICATION.md`, not yet by a full English manuscript run).

## What never gets translated

- Skill IDs and file names (`reference-check`, `templates/en/preregistration.md`).
- Machine-readable keys and codes: `boya_checkpoint`, `GATE`, `source_id`, `locator`, `checked_at`, `pointer`, `confirmed_by`, `pending`, `confirmed`, `unknowns`, `supported`, `partial`, `distorted`, `unsupported`, `inaccessible`, `not_checked`, `not_applicable`, `pass`, `review`, `block`, `must-fix`, `should-fix`, `full_text`, `abstract`, `metadata`, comment numbers such as `R1-C1`.
- Severity levels: CRITICAL, MAJOR, MINOR.
- Fixed markers that skills print as they are: `GATE`, `As of`, `boya_checkpoint`.

## Format stays the same

Switching to English changes the words, not the output format. Tables, record fields, keys such as `locator` and `checked_at`, the `GATE` marker, and the `As of` line still appear exactly where the skill requires them. Use the labels below word for word; do not replace them with near synonyms (for example, write Verified, not Match). A check date is the actual date of the query; if it is not known, write Not recorded.
- Quotations, titles, and names from the user's material and from sources. Keep them in the original language; add a translation in square brackets only when the user needs it, and mark it as a translation.
- Output printed by bundled scripts. Report the result in English using this glossary; do not edit the script output itself.

## General status words

| Chinese | English |
|---|---|
| 待補 | To be supplied |
| 待核 | To verify |
| 待查 | To check |
| 待確認 | Awaiting confirmation |
| 需人工確認 | Needs human confirmation |
| 待複查 | Due for recheck |
| 未記錄 | Not recorded |
| 不適用 | Not applicable |
| 需作者補 | Author to supply |
| 僅使用者能決定 | Only you can decide |
| 硬停 | Hard stop |
| 過關清單 | Pass checklist |

## Inline draft tags (`paper-outline`, `academic-revision`)

| Chinese | English |
|---|---|
| 【待填】 | [TO FILL] |
| 【待核】 | [TO VERIFY] |
| 【待查文獻】 | [CITATION NEEDED] |
| 【預期・待實驗】 | [EXPECTED, PENDING EXPERIMENT] |
| AI 起草，待作者逐句確認 | AI draft, to be confirmed by the author sentence by sentence |

## Work-trace table (CONVENTIONS §9)

The five marks are defined once, in `CONVENTIONS.md` §9. This table only gives their English wording.

| Chinese | English |
|---|---|
| 🧍 你判斷 | 🧍 Your judgment |
| 🤖 AI待核 | 🤖 AI, to verify |
| ✅ 已查證 | ✅ Verified |
| ❓ 待查 | ❓ To check |
| 🗑 捨棄 | 🗑 Discarded |
| 內容（一句話）／標記／來源／原因／日期 | Content (one sentence) / Mark / Source or reason / Date |

## `reference-check`

| Chinese | English |
|---|---|
| ✅ 已核實 | ✅ Verified |
| ⚠️ 元資料不符 | ⚠️ Metadata mismatch |
| 🔎 已查來源未找到 | 🔎 Not found in the sources checked |
| ❓ 需人工回源 | ❓ Needs manual tracing |

## `literature-search`, `paper-watch`, `literature-analysis`

| Chinese | English |
|---|---|
| 🤖 待核（候選） | 🤖 To verify (candidate) |
| 高／中／低相關 | High / Medium / Low relevance |
| 可能撞題 | Possible overlap |
| 待讀清單 | To-read list |
| 全文 | Full text |
| 僅摘要級 | Abstract-level only |
| （原文未明確） | (Not stated in the source) |
| 讀者註記 | Reader's note |
| 共識／分歧／缺口 | Agreement / Disagreement / Gap |

## `manuscript-review`, `review-response`

| Chinese | English |
|---|---|
| 必改 | Must fix |
| 可辯 | Debatable |
| 誤讀 | Misreading |
| 方法論審稿人 | Methods reviewer |
| 領域審稿人 | Field reviewer |
| 魔鬼代言人 | Devil's advocate |
| 主編 | Editor |
| 誠信自查 | Integrity self-check |
| 一句話總評 | One-sentence verdict |
| 修改紀錄 | Revision ledger |
| 狀態：已完成／進行中／未開始 | Status: Done / In progress / Not started |

## `experiment-design`, `experiment-analysis`

| Chinese | English |
|---|---|
| 通過 | Passed |
| 沒通過 | Not passed |
| 無法判定 | Undetermined |
| 確認性 | Confirmatory |
| 有對照未預註冊 | Controlled, not preregistered |
| 探索性 | Exploratory |
| 描述性 | Descriptive |
| 預註冊 | Preregistration |
| 偏離紀錄 | Deviation record |
| 紀錄卡 | Run card |
| 試跑 | Trial run |

## `journal-fit`

| Chinese | English |
|---|---|
| 待補查證 | To be verified and supplied |
| 建議檢查 | Suggested check |
| 差距清單 | Gap list |
| 來源表 | Source table |

## Pre-delivery check and output record (`claim-audit`, `research-figure`)

| Chinese | English |
|---|---|
| 有錯 | Error found |
| 無法確認 | Cannot confirm |
| 核對無誤 | Checked, no error found |
| 沒有查 | Not checked |
| 成果紀錄 | Output record |
| 執行時記錄 | Recorded with the run |
| 事後補記 | Recorded afterward |
| 未變／已變／找不到 | Unchanged / Changed / Missing |

## `theoretical-framework`, `research-question`, `research-design`

| Chinese | English |
|---|---|
| 主框架 | Main framework |
| 補充理論 | Supplementary theory |
| 理論裝飾檢查 | Decorative-theory check |
| 三問（有人答過嗎／答得動嗎／誰在乎） | Three questions (Has someone answered it? / Can I answer it? / Who cares?) |
| 研究問題簡報 | Research question brief |
| 證據地圖 | Evidence map |
| 分析維度 | Dimensions of analysis |

## `ai-use-disclosure`

| Chinese | English |
|---|---|
| 抄襲／代寫／輔助 | Plagiarism / Ghostwriting / Assistance |
| AI 使用聲明 | AI use statement |
| AI 使用紀錄 | AI use record |

A label that is not in this glossary: translate it plainly, use the same wording every time in that conversation, and keep the Chinese original in parentheses the first time it appears.
