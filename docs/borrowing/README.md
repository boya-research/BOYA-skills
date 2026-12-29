# 借鑑外部倉庫：評估規則與登記

> 維護者拿外部 skill 倉庫、論文或工具來給 Boya 借鑑時，照本文評估與登記。能力缺口與優先順序看 [能力地圖](../capability-map.md)。

## 1. 前提：文理同等重要

Boya 是文理兼修的技能庫。某一類技能目前較少，代表那邊還有缺口，不代表產品偏向另一類。評估時不得用「我們偏某一科」來減少任何一類的可借項目。

## 2. 評估步驟

1. **先讀實物。** 讀對方的檔案、腳本、測試與授權，不只看 README 宣傳。記下查看日期、提交或版本。
2. **逐項分類。** 每個可借項目標一個類別：
   - `文科`：主要服務讀材料詮釋、訪談問卷、政策與思辨研究。
   - `理科`：主要服務實驗、計算、程式、會議投稿。
   - `共用`：兩邊都用得到（例如查引用、審稿回覆、AI 揭露）。
3. **三類都要列。** 報告裡文科、理科、共用三類各自列出可借項目；某一類真的沒有，要寫「看過哪些部分、為什麼沒有」，不能直接空著。
4. **對到能力地圖。** 每個可借項目指到 [能力地圖](../capability-map.md) 的某一格：補缺口、強化現有 skill，或新增 skill。
5. **只有兩種理由可以不借。**
   - 違反誠信與產品邊界：捏造結果或來源、繞過研究者決策關卡、遮掩 AI 使用或規避偵測、版權風險（例如把整篇論文 PDF 放進公開倉庫）。
   - 與 [AGENTS.md](../../AGENTS.md)「刻意的設計邊界」或 [VERIFICATION.md](../../VERIFICATION.md)「刻意不採用的重型設計」衝突。
   不借時必須寫明是哪一條。以下**不是**不借的理由，只能用來說明這是缺口：「我們偏某一科」「現有 skill 用不到」「目前沒有這一塊」「工程量大」。
6. **有用但碰到原則的，交給維護者。** 標為「需維護者決定」，寫出碰到哪一條、借的話要怎麼改才守得住，不自行刪掉。
7. **授權與署名。** 記下對方授權；照搬程式或文字時，依授權保留出處，並在 README 致謝具名。只借思路時也具名致謝。

## 3. 登記格式

每次評估存成 `docs/borrowing/YYYY-MM-DD-<倉庫名>.md`，至少包含：

```markdown
# <倉庫名>

- 來源：<URL>
- 查看日期與版本：YYYY-MM-DD，<提交或 tag>
- 授權：<授權名稱>
- 對方定位：一句話

## 可借項目

| 編號 | 項目 | 類別 | 對方位置 | 對到能力地圖 | 建議做法 | 狀態 |
|---|---|---|---|---|---|---|
| B1 | | 文科／理科／共用 | 檔案路徑 | 地圖列名 | 補缺口／強化／新增 | 待做／進行中／已做／需維護者決定 |

## 不借項目

| 項目 | 不借理由（必須指到第 2 節第 5 點的哪一條） |
|---|---|

## 需維護者決定

| 項目 | 碰到哪一條 | 借的話怎麼改才守得住 |
|---|---|---|
```

狀態改變時更新同一份登記，不另開新檔。實際動手改 skill 時，仍照 [AGENTS.md](../../AGENTS.md)「新增或修改 skill 的固定節奏」：先寫 eval，再改 skill。

## 4. 待重評

2026-12-04 以前評估過、當時可能因「偏文科」判斷刷掉理科內容的 8 個倉庫，已於 2026-12-04 全部重評完，登記見第 5 節。

不列入重評：`brycewang-stanford/Auto-Empirical-Research-Skills`（對方自述為 8 個社會科學學科的實證研究，不是理科缺口的來源；舊紀錄稱其「STEM 取向」有誤）、`stanford-oval/storm`（通用報告生成，無學科側重）、`ozrwayne/rw-research-skill`（原 `rolandwonglonam`，2.0 已依通用內容借鑑）。這三個仍可照第 2 節另行評估。

## 5. 已登記

| 日期 | 倉庫 | 登記 |
|---|---|---|
| 2026-12-04 | mikubaka88/CCFA-Skills | [2026-12-04-CCFA-Skills.md](2026-12-04-CCFA-Skills.md) |
| 2026-12-04（重評） | Master-cai/Research-Paper-Writing-Skills | [2026-12-04-Research-Paper-Writing-Skills.md](2026-12-04-Research-Paper-Writing-Skills.md) |
| 2026-12-04（重評） | Yuan1z0825/nature-skills | [2026-12-04-nature-skills.md](2026-12-04-nature-skills.md) |
| 2026-12-04（首次完整評估） | HKUSTDial/Supervisor-Skills | [2026-12-04-Supervisor-Skills.md](2026-12-04-Supervisor-Skills.md) |
| 2026-12-04（重評） | yilaai/paper-quality-filter | [2026-12-04-paper-quality-filter.md](2026-12-04-paper-quality-filter.md) |
| 2026-12-04（重評） | EvoScientist/EvoScientist | [2026-12-04-EvoScientist.md](2026-12-04-EvoScientist.md) |
| 2026-12-04（重評） | brycewang-stanford/Awesome-Journal-Skills | [2026-12-04-Awesome-Journal-Skills.md](2026-12-04-Awesome-Journal-Skills.md) |
| 2026-12-04（重評） | LiAngsong98/frontier-tracker | [2026-12-04-frontier-tracker.md](2026-12-04-frontier-tracker.md) |
| 2026-12-04（首次完整評估） | Imbad0202/academic-research-skills | [2026-12-04-academic-research-skills.md](2026-12-04-academic-research-skills.md) |
| 2026-12-08 | Qin-jiahao/academic-claim-calibration | [2026-12-08-academic-claim-calibration.md](2026-12-08-academic-claim-calibration.md) |
| 2026-12-08 | ScientistTwo（網站與 arXiv:2609.19644v1，無公開程式） | [2026-12-08-ScientistTwo.md](2026-12-08-ScientistTwo.md) |
| 2026-12-08 | yjz211/vivid-illustration-skill（個人非商業授權，禁止衍生作品；只借方法） | [2026-12-08-vivid-illustration-skill.md](2026-12-08-vivid-illustration-skill.md) |
| 2026-12-08 | cxli233/FriendsDontLetFriends（MIT；含同批範本來源授權篩選） | [2026-12-08-FriendsDontLetFriends.md](2026-12-08-FriendsDontLetFriends.md) |
| 2026-12-09 | gulucaptain/Best-Paper-Writing-Skill（CC BY 4.0，範文摘句版權屬原作者；只借思路） | [2026-12-09-Best-Paper-Writing-Skill.md](2026-12-09-Best-Paper-Writing-Skill.md) |
| 2026-12-18 | zlab-princeton-internal/writing-guide（無授權檔；只借思路） | [2026-12-18-writing-guide.md](2026-12-18-writing-guide.md) |
| 2026-12-18 | zlab-princeton-internal/figure-guide（無授權檔，範例圖截自他人論文；只借思路） | [2026-12-18-figure-guide.md](2026-12-18-figure-guide.md) |
| 2026-12-29 | Anthropic Claude Science（商業產品，只讀官方介紹、未實際使用；只借思路） | [2026-12-29-Claude-Science.md](2026-12-29-Claude-Science.md) |
