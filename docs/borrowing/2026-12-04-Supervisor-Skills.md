# Supervisor-Skills

- 來源：https://github.com/HKUSTDial/Supervisor-Skills
- 查看日期與版本：2026-12-04，提交 `364d962`（2026-11-23）
- 授權：CC BY-NC-SA 4.0（Copyright (c) 2026 Yuyu Luo and contributors）；`others/drawio-reconstruction/` 另為 MIT。主體是「非商業、相同方式分享」授權，與 Boya 的 MIT 及商業產品不相容，**主體只借方法、全部原創重寫並具名致謝，不照搬文字**；`drawio-reconstruction` 可依 MIT 照搬。
- 對方定位：香港科大團隊把博導的科研經驗寫成 skill，從想點子、寫論文、畫圖到投稿前審查，以電腦科學技術論文為主。
- 讀過的部分：10 個 `skills/` 與 2 個 `others/` 的 `SKILL.md` 說明與 `references/` 清單；`handbook/` 目錄結構與三篇頂會論文寫作剖析的標題。
- 上次評估（2026-06）：只在 README 致謝「把導師判斷寫成 skill」的立意，未逐項評估。本次為第一次完整評估。

## 可借項目

| 編號 | 優先 | 項目 | 類別 | 對方位置 | 對到能力地圖 | 建議做法 | 狀態 |
|---|---|---|---|---|---|---|---|
| SV1 | ★ | 投稿前審查五面向：宏觀邏輯、寫作細節、英文文法、LaTeX 格式、圖的品質；嚴重度分 CRITICAL／MAJOR／MINOR；禁用句式清單 | 理科 | `skills/pre-submission-reviewer/`（`latex-rules.md`、`logic-and-structure.md`、`forbidden-patterns.md`） | 自我審查 | 強化 `manuscript-review`；LaTeX 規則併入 CCFA B3 | 已做（Draft） |
| SV2 | ★ | 論文三張核心圖的設計：動機例子（圖 1）、方法總覽、實驗結果；版面、標注與工具選擇 | 理科 | `skills/figure-designer/` | 圖表 | 併入 NS1 畫圖 skill | 已做（Draft） |
| SV3 | ★ | 技術論文骨架：背景、限制、關鍵想法、挑戰、方法模組、貢獻；先判斷是「新技術」還是「新問題／新設定」；四點一致性檢查 | 理科 | `skills/tech-paper-template/` | 大綱 | 強化 `paper-outline`；與 RP1 合併 | 已做（Draft） |
| SV4 | ★ | 引言六段流程：背景與貫穿例子、現有限制、問題本質與目標、關鍵挑戰、方法概覽、貢獻 | 理科 | `skills/intro-drafter/` | 大綱、寫作與潤稿 | 併入 RP1 | 已做（Draft） |
| SV5 | ★ | 審稿回覆策略：先判斷審稿人心態，再選回應策略，附關注點分類與回覆範本；只給策略不代寫全文 | 共用 | `others/rebuttal-guidance/` | 審稿回覆 | 併入 CCFA B5 與 NS2 的審稿回覆 skill | 已做（Draft） |
| SV6 | ☆ | 想法評估：更高、更快、更強、更便宜、更廣五面向；想法生命週期與學生能力匹配；典範轉移試探；致命缺陷檢查；非理工想法改走別的框架 | 理科 | `skills/idea-evaluator/` | 磨題 | 與 CCFA B9 合併 | 已做（Draft） |
| SV7 | ☆ | Benchmark／評測類論文五支柱：研究缺口、建構流程、評估框架、實證發現、附帶方法 | 理科 | `skills/benchmark-paper-template/` | 大綱 | 強化 `paper-outline`，加 benchmark 論文模式 | 已做（Draft） |
| SV8 | ☆ | 參考圖重建成可編輯的 Draw.io 檔（MIT，可照搬） | 共用 | `others/drawio-reconstruction/` | 圖表 | 併入畫圖 skill，作為「改既有圖」路徑 | 部分已做（Draft）：規則；重建工具待做 |
| SV9 | ☆ | 依證據強度調整語氣、去 AI 腔、中翻英投稿品質 | 共用 | `skills/paper-polish/`（`ai-tone-guardrails.md`） | 寫作與潤稿 | 併入 CCFA B23／B35 的人性化模式 | 已做（Draft） |
| SV10 |  | 從自己的材料起草論文：每個事實回指使用者輸入、查證來源或領域常識；引用逐級核對 | 共用 | `skills/paper-writer/`（`verification-ladder.md`、`evidence-discipline.md`） | 寫作與潤稿 | 強化 `academic-revision` 與 `claim-audit` | 已做（Draft） |
| SV11 |  | 綜述級深度調研：先凍結研究問題、多角度對抗搜尋、逐筆核對引用、MECE 分類 | 共用 | `skills/deep-research/` | 找文獻、讀文獻 | 強化 `literature-search` 與 `literature-analysis` | 已做（Draft） |
| SV12 |  | AI 輔助研究的行為規則：寫程式、畫圖、寫作三條子流程，研究判斷留在人手上 | 共用 | `skills/vibe-research-workflow/` | 全程 | 對照 `boya` 的人類在環規則補強 | 部分已做（Draft）：收尾核對；工具推薦待做 |
| SV13 |  | 頂會論文寫作剖析範例（ICML、ICLR、VLDB） | 理科 | `handbook/06_Case_Studies/` | 寫作與潤稿 | 作為寫法卡的分析方法參考（CCFA B15） | 已做（Draft） |

### 文科

對方以電腦科學技術論文為主，沒有文科專屬功能（`idea-evaluator` 對非理工想法只做轉介）。共用項 SV5 審稿回覆、SV9 潤色、SV10 起草紀律、SV11 深度調研對文科同樣適用。

## 不借項目

無。授權限制（非商業、相同方式分享）只影響「照搬文字」，不影響借方法；已在授權欄寫明做法。

## 需維護者決定

無。
