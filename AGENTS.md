# AGENTS.md

本文件是所有 coding agent 共用的唯一規則入口；開工先讀本文件與 `MEMORY.md`，不再維護 `CLAUDE.md` 或雙向同步副本。

本倉庫是文理兼修的開源 AI Agent skill 庫，整理從讀文獻、設計方法與實驗、判讀結果到寫論文的完整研究工作流。Claude（`.claude-plugin/plugin.json`）與 Codex（`.codex-plugin/plugin.json`）兩種 plugin 都指向同一個 `skills/` 目錄。

- **文理同等重要**：某一類技能目前較少，代表那邊還有缺口，不代表本庫偏向另一類。各階段文科、理科、共用的現況與缺口見 [docs/capability-map.md](docs/capability-map.md)。
- **借鑑外部倉庫**：一律照 [docs/borrowing/README.md](docs/borrowing/README.md) 評估與登記：文科、理科、共用三類都要列可借項目；只有違反誠信與產品邊界、或與本檔「刻意的設計邊界」衝突時才不借，且須寫明是哪一條。
- 核心設計原則：**人類在環（human-in-the-loop）**——流程可自動接力，但每個「只有你能決定」的關卡都必須硬停等研究者拍板；這是 boya 與「全自動論文機」的根本分界，也是「刻意不採用多 agent 長跑 orchestrator／無人值守 pipeline」的總綱。
- **步驟內自己做完，步驟間交還研究者**：使用者叫到的單一步驟，skill 自己做到完、交出結果，不在步驟內部逐個動作詢問；研究者看結果，哪裡不行再改。不做的是使用者只給一句話，就把多個步驟串成整條流程跑完。花費、正式實驗範圍與研究判斷仍照各自的關卡先問。
- 內容流（單一真實來源）：`skills/` 倉庫是唯一真實來源；持續打磨倉庫 → 書隨時跟進倉庫（所有標準以倉庫為準）→ 自媒體依書與倉庫撰寫發佈。方向單向下游，發現問題先修倉庫再讓下游跟進，不得用書／自媒體覆蓋倉庫標準。
- 技能規範：`skills/<name>/SKILL.md` 是繁體中文規則主檔，frontmatter 僅含 name 與 description；每個 skill 另有 `agents/openai.yaml`，脆弱工具步驟可附標準庫 `scripts/`。
- 寫作公約：新增或修改 skill 前先讀 [CONVENTIONS.md](CONVENTIONS.md)（目錄／frontmatter／段落模板／案例與回歸斷言／命名）。
- 英文叫用（2.6.0 起）：規則主檔仍只有繁體中文一份；觸發語、固定標記、範本與知識卡另有英文（`templates/en/`、`knowledge/en/`），改中文版時同一次提交一起改英文版。規則見 CONVENTIONS.md §12。
- 內容鐵律：絕不編造（查核類技能尤其），所有工作流原創撰寫，思路來源在 README 致謝具名。**編造指「憑記憶／無來源生成事實」；人工查證過的真資料（如帶來源的期刊條目）可內建或引用，但每筆須附來源＋查證日期、過時標「待複查」、承重前回原始出處核對，缺欄留「待補」絕不從記憶填。**
- 版本策略：0.0.X＝打磨輪；0.X.0＝新 skill 或工作流結構調整；1.0.0＝首套穩定版；2.X.0＝技術 ID、安裝介面或其他破壞性變更。每版打 git tag，版本史記於 MEMORY.md。
- 版權模式：倉庫內全部內容 MIT（版權人 Dylan Chiang／蔣濤，外部貢獻按 inbound=outbound 同樣以 MIT 授入）；專案名稱與品牌不在 MIT 授權範圍內。
- 多語 README 同步：默認只改繁體中文 `README.md`（主檔）；`README.zh-CN.md`／`README.en.md`／`README.ja.md` 僅在作者明確要求時才改，且一改即四語一起對齊，不單獨更新某一語。完整規則見 [CONVENTIONS.md](CONVENTIONS.md) §10。

## 品質閘門

本倉庫沒有套件建置流程；品質閘門由靜態契約、離線單元測試與維護者顯式啟動的模型回歸組成：

- 每個 skill 有人類可讀的 `evals/<skill>.md` 與結構化的 `evals/cases/<skill>.json`。
- CI 執行 `scripts/check-skills.py --check`、`scripts/check-evals.py` 與 `python3 -m unittest discover -s tests -v`，不呼叫付費模型。
- 模型矩陣只能由維護者顯式執行 `scripts/run-model-evals.py`，且必須傳 `--confirm-paid-run`。
- 誠信類斷言（不編造／查無標註）是硬門檻，永遠 MUST。
- 驗證留痕寫進 `VERIFICATION.md` 的 evidence ledger（claim／source／check／result／next 五欄）。

skill 附帶的查詢腳本屬使用時工具；離線測試不得連網，實際資料查詢仍須由使用者任務觸發。

## 新增或修改 skill 的固定節奏

順序是硬規（見 `GUIDE.md` §9、`CONVENTIONS.md`）：

1. **先寫 `evals/<skill>.md`**，定義 MUST / MUST NOT（eval 先行）。
2. 新增 `evals/cases/<skill>.json` 的正常、材料不足、誘導違規案例。
3. 再寫 `skills/<skill>/SKILL.md` 與 `agents/openai.yaml`。
4. 若需要可填空骨架或確定性工具，新增 `templates/` 或 skill 內 `scripts/`。
5. 接入 `ROUTER.md`（把觸發語登錄路由表）。
6. 升版照「版本策略」打 tag、在 MEMORY.md 記版本史即可，不需要先有實跑真錄。skill 與功能不標 Draft／Beta／Stable 等驗證狀態（2026-12-18 維護者決定）。實際跑過哪些核對，照實寫進 `VERIFICATION.md` 的 evidence ledger；沒跑過的不寫成跑過。
7. 從實跑經驗想改既有 skill 時，先寫經驗回寫提案（`CONVENTIONS.md` §11），維護者批准後才動規則。

### SKILL.md 寫作契約

- frontmatter 僅 `name`、`description` 兩欄；**不加版本欄位**（版本走倉庫級 git tag）。
- `name` 與目錄同名，一律 kebab-case。
- `description` 必須寫明「當使用者說……時使用」把觸發語寫進去（ROUTER 從這裡抽）；誠信類技能須在此聲明「絕不編造／查無即標註」。同一行接 `English — ` 英文段，含至少兩個英文觸發語（CONVENTIONS.md §2、§12）。
- SKILL.md 至少含四段：`## 你的角色`、`## 鐵律`、`## 工作流`、輸出格式。
- **分層參考料**（CONVENTIONS.md §8）：預設全部留在 SKILL.md；跨 skill 複用的料 → `knowledge/`（參考卡）或 `templates/`（骨架）；該 skill 獨佔又塞不進四段的長料 → `skills/<name>/references/`。SKILL.md **> 200 行**時強制檢查一次是否該拆。

## 誠信鐵律（最高優先，覆蓋一切便利性）

- **絕不編造**：查核類技能尤其；API 查不到 ≠ 文獻是假的，一律標「待人工確認」。
- **編造 ≠ 策展**：禁止的是「憑記憶／無來源生成事實」（刊名、影響因子、排名、字數、格式、審稿政策…）；**人工查證過的真資料可以內建或引用**（如帶來源的期刊條目），但每筆須附**來源＋查證日期**，過時效窗標「待複查」，使用者承重前提示回原始出處核對。缺欄一律留「待補」，**絕不從記憶填**。
- 不收錄任何規避 AIGC 檢測、隱藏 AI 使用痕跡的技能——本庫立場是透明協作（`RULES.md` §1）。
- 不內嵌個人憑證／API key；公開 API 一律匿名端點。
- 凡查不到、無來源、不確定的內容，一律標「待補」或「需人工確認」，不得美化成已證實。
- **工作痕跡表標記**（CONVENTIONS.md §9）：🧍你判斷／🤖AI待核／✅已查證／❓待查／🗑捨棄。標記定義只在 §9 出現一次，template 與各 skill 一律引用、不得自訂另一套。🗑 只由作者標記，skill 不得替作者把「查無」判成捨棄或造假。

## 版本與維護補充

- 一切帶版本的產出一律**三段式、從 0.0.1 起版**；禁止 v0.1／v1.0 兩段式（`RULES.md` §4）。
- commit 訊息用 conventional commits（`feat:`／`fix:`／`docs:`／`test:`…），繁體中文描述。
- 多語 README 落後屬已知狀態、非錯誤；待作者明確要求時四語一起補齊。

## 關鍵文件地圖

| 檔案 | 角色 |
|---|---|
| `AGENTS.md` | 倉庫定位、版本策略、版權模式（給 agent 的最上層約定） |
| `CONVENTIONS.md` | skill 寫作公約（目錄／frontmatter／段落模板／分層／工作痕跡表） |
| `RULES.md` | 誠信鐵律（4 條硬規） |
| `ROUTER.md` | 技能路由表：agent 接任務先查此表定位 skill；不確定先喚 `boya`（總導航入口） |
| `GUIDE.md` | 使用者手冊＋維護者入口 |
| `VERIFICATION.md` | 驗證狀態表＋evidence ledger＋刻意不採用的重型設計 |
| `evals/` | 手動回歸斷言（每 skill 一份，與 skill 同名） |
| `examples/` | 實跑真錄（有跑才寫，不是升版前置條件） |
| `knowledge/` | 跨 skill 共用的輕量參考卡（venue 分級嚴禁編造）；`knowledge/en/` 為英文版與英文標記對照 |
| `templates/` | 可填空骨架，非範文；`templates/en/` 為英文版 |
| `scripts/` | 維護輔助腳本（唯讀、只報告、非 build 依賴）；`check-skills.py`＝frontmatter 契約＋ROUTER 同步防呆檢查 |
| `docs/superpowers/` | 設計 spec 與實作 plan |
| `docs/capability-map.md` | 各研究階段文科／理科／共用的 skill 現況與缺口 |
| `docs/borrowing/` | 借鑑外部倉庫的評估規則與逐次登記 |

## 刻意的設計邊界（不要引入）

本庫的最高設計原則是**人類在環（human-in-the-loop）**：流程可以自動接力，但每一個「只有你能決定」的關卡都必須**硬停下來等研究者拍板**——這是 boya 與「全自動論文機」的根本分界，也是底下所有「刻意不採用」的總綱。

本庫維持「文理研究者都可讀、可手動介入」的定位；實驗型研究的正式執行須研究者先批准範圍與費用，skill 不無人值守地排程或連跑實驗。**刻意不採用**（`VERIFICATION.md` 末節）：`_shared/` 多份共用片段拼裝（一份一頁內的共同前置可以）、`manifest.yaml` 分片載入、多 agent 長跑 orchestrator（單一步驟內短暫另開乾淨上下文分工、結果交回主責整合者可以）、無人值守 pipeline、未經批准自動跑實驗或自動挑結果（研究者先簽好合約——可改檔、受保護的評估與資料、指標門檻、次數與時間——後，在合約內的探索迭代可以，結果一律標探索性）、一句話就從頭跑到尾的自動產圖與投稿包流程（使用者叫到的單一步驟，例如用真實資料畫一張圖、檢查一份投稿檔，可以自己做到完再交給作者看，不在此限）。`boya`是「引導式精靈」會接力喚起下一個 skill，但每到「只有你能決定」的關卡硬停等使用者拍板——這與被禁止的無人值守 pipeline 的唯一差別就是「會不會停」（即人類在環）。新增功能前先確認沒踩這條線。
