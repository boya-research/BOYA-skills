# VERIFICATION　博雅驗證證據鏈

> 本檔照實記錄每次實際跑過的材料與核對，把暴露的坑寫回規則；未來回歸斷言見 [evals/](evals/)。
> 資料源：[examples/](examples/) 與 git 歷史，不新增實測、只彙總已發生的。

## 驗證狀態

2026-12-18 維護者決定：不再替 skill 或功能標 Draft／Beta／Stable，升版也不需要先有實跑真錄；改版就照版本策略升版。本檔只做一件事：照實記錄跑過什麼、結果如何、還缺什麼。下文歷史紀錄裡出現的 Draft／Beta／Stable 是當時的標記，保留原樣。

各 skill 目前跑過的範圍（細節見下方紀錄）：

- **journal-fit**：1.0 已用中英文兩類作者須知實跑；2.0 新增的 source_id 硬規尚未跑模型矩陣；會議分支與公開原始檔清理尚未用作者真實投稿跑過。
- **theoretical-framework**：1.0 已有國際關係、混合方法、人文思辨與政策分析案例；2.0 僅改名與精簡觸發。
- **literature-search**：1.0 已跑通中文題全鏈與 venue 證據；2.0 新增確定性查詢腳本。
- **claim-audit**：已以環境部／氣候變遷署碳費頁面跑通 supported／unsupported／block 與局部修訂接力；跨學科與模型矩陣尚未跑。
- **research-record**：已跑通材料、未知、pending／confirmed 決策與 checkpoint 全鏈；跨對話真實恢復尚未跑。
- **experiment-design**、**experiment-analysis**（2026-12-02 新增）：規則取自作者本人一項尚未發表的計算實驗；2.2.0 以一篇已發表的 Nature 開放取用論文做公開體檢案例（[examples/2026-12-02-experiment-review-robin.md](examples/2026-12-02-experiment-review-robin.md)），只跑到「體檢既有設計」與結論分級；從零設計、鎖定與正式執行紀錄尚未以公開材料實跑。

## Boya 2.0 驗證入口

- 結構檢查：`python3 scripts/check-evals.py`。
- 模型 runner：`python3 scripts/run-model-evals.py --provider <codex|claude> --model <id> --runs 3 --skills all --confirm-paid-run`。
- runner 不把 MUST／MUST NOT 傳給受測模型；結果預設寫到不納入 git 的 `evals/results/`，人工審閱後再把證據寫回本檔。

## Evidence Ledger 最小格式

每次新增 example、修訂 skill 規則、或宣稱某個坑已被驗證時，至少留下這五欄。它是輕量證據帳，不是大型自動化研究系統。

| 欄位 | 必填內容 |
|---|---|
| claim | 正在驗證的判斷或規則，例如「API 查無不等於文獻不存在」 |
| source | 證據來源：example、原始材料、公開資料庫、文件路徑或 commit |
| check | 實際做了什麼核對，例如 DOI 反查、資料庫比對、段落回源、格式對照 |
| result | 通過／不通過／不確定；不確定時必須說明缺口 |
| next | 下一步：寫回 `SKILL.md`、補 eval、標待人工、或暫不採納 |

建議用這個 Markdown 骨架：

```md
### YYYY-MM-DD · <skill> · <短標題>

- claim:
- source:
- check:
- result:
- next:
```

## Source Map 與 Action Map

當任務涉及多份材料、審稿意見、口試問題、或長篇修改時，建議額外加兩張表，避免 AI 把來源、評論與行動混在一起。

**Source Map**

| source_id | 來源 | 範圍 | 用途 |
|---|---|---|---|
| S1 | 文件路徑、URL、資料庫紀錄或訪談材料 | 頁碼、段落、條目或時間戳 | 用來支持哪個 claim |

**Action Map**

| action_id | 來源 | 要做的事 | 狀態 |
|---|---|---|---|
| A1 | S1 / reviewer comment / defense question | 修改、查核、補資料、刪除或保留 | done / pending / rejected |

## 刻意不採用的重型設計

> 所有拒絕項（含學術誠信、資料與版權）的理由與決定紀錄集中在 [docs/POSITIONING.md](docs/POSITIONING.md)。

Boya 維持文理研究者都可讀、可手動介入的技能庫，不把每個 skill 改成大型自動化框架。因此目前不採用：

- `_shared/` 多份共用片段拼裝。2026-12-04 起改採一份一頁內的共同前置，每個 skill 開工前先套用（見 [借鑑登記 B36](docs/borrowing/2026-12-04-CCFA-Skills.md)）。
- `manifest.yaml` 分片載入系統。
- 多 agent 長跑 orchestrator。單一步驟內短暫另開乾淨上下文分工（例如除錯、獨立審讀），結果交回主責整合，不串成長跑流程，不在此限（2026-12-04 維護者決定，見 [EvoScientist 登記](docs/borrowing/2026-12-04-EvoScientist.md)）。
- 無人值守研究 pipeline。
- 未經研究者批准就自動跑實驗、自動挑結果的實驗迴圈。研究者先簽好合約（可改檔、受保護的評估與資料、指標與門檻、次數與時間上限）後，在合約內的探索迭代可以，見 `research-code` 的 `budget_loop.py`；失敗也算次數、全部紀錄保留、結果一律標探索性，正式結論照預註冊另跑（2026-12-04 維護者決定）。
- 一句話就從頭跑到尾的自動產圖、專利與投稿包流程。使用者叫到的單一步驟（例如用真實資料畫一張圖、檢查一份投稿檔）可以自己做到完再交給作者看，哪裡不行再改，不在此限；這類能力上線前仍照 eval 先行與實跑真錄的節奏。

> **界定：引導式精靈 ≠ 無人值守 pipeline。** `boya`（原 `research-roadmap`）自 2026-06-20 升級為「引導式精靈」——會主動接力喚起下一個 skill，讓使用者「一步一個 skill 被帶著走」。它**不是**上面禁止的無人值守 pipeline：兩者差別只在一件事——**遇到「只有你能決定」的關卡會不會停**。引導式精靈每關硬停、等使用者拍板才放行，研究判斷全留人；無人值守 pipeline 不停、AI 代做判斷。後者仍不採用。接力的是流程腳手架，不接力的是研究判斷。

若未來某個 skill 明顯過長，才考慮把少量共用材料外移到 `knowledge/` 或 `templates/`，但 `SKILL.md` 仍保留可直接閱讀的核心規則。

| skill | 版本 | 實測日期 | 用的真實材料 | 暴露的坑 | 對應 example |
|---|---|---|---|---|---|
| citation-verify | 0.0.2 | 2026-06-12 | 作者碩論 47 筆參考文獻 | 查無≠偽造（中文文獻誤判風險） | examples/2026-06-12-master-thesis-case.md |
| lit-matrix | 0.0.2 | 2026-06-13 | 碩論 5 篇異質文獻 | 引用語境≠主題、異質語料硬併 | examples/2026-06-13-litmatrix-thesis-litreview.md |
| self-review | 0.0.2 | 2026-06-13 | 本書教學章稿 | 文稿類型錯配、證據-宣稱規模不相稱、絕對宣稱 | examples/2026-06-13-selfreview-teaching-chapter.md |
| topic-refine | 0.0.2 | 2026-06-14 | 兩岸關係題 | 可行性紅燈（資料閉門） | examples/2026-06-14-topicrefine-cross-strait.md |
| method-design | 0.0.2 | 2026-06-14 | 碩論研究設計 | 對象分層不清、AI 扮受訪者太乖 | examples/2026-06-14-methoddesign-thesis.md |
| outline-builder | 0.0.2 | 2026-06-14 | 碩論骨架 | 完整性幻覺、warrant 缺席 | examples/2026-06-14-outlinebuilder-thesis.md |
| style-tune | 0.0.2 | 2026-06-14 | 碩論緒論 | AI 腔的專業偽裝 | examples/2026-06-14-styletune-thesis.md |
| defense-prep | 0.0.2 | 2026-06-14 | 碩論口試模擬 | 論文階段誤判、漏質性可推論性 | examples/2026-06-14-defenseprep-thesis.md |
| ai-disclosure | 0.0.2 | 2026-06-14 | 重度 AI 協作聲明 | 重度使用時 AI 不敢說 | examples/2026-06-14-aidisclosure-heavy-ai-use.md |
| abstract-bilingual | 0.0.2 | 2026-06-14 | 碩論中英摘要 | 關鍵詞中英不對齊、「顯著」當統計詞照搬 | examples/2026-06-14-abstractbilingual-thesis.md |
| cite-format | 0.0.2 | 2026-06-14 | 碩論參考文獻 | 先排後驗＝錯資料的漂亮包裝 | examples/2026-06-14-citeformat-thesis.md |
| boya（原 research-roadmap） | 0.0.2 | 2026-06-14 | 完整研究工作流 | 退化成目錄朗讀機 | examples/2026-06-14-researchroadmap-workflow.md |
| venue-fit | 0.0.1 Beta | 2026-06-18 | 作者碩論 ×《公共行政學報》投稿規範 | 不可編作者須知、學位論文轉期刊需先判文稿類型 | examples/2026-06-18-venuefit-thesis-jpa.md |
| work-trace-table | convention/template | 2026-06-19 | 碩論 47 筆引用查核＋既有 self-review／ai-disclosure 真錄 | DOI 貼錯不可落 🗑、AI 審查意見先標 🤖、揭露須據表寫具體分工 | examples/2026-06-19-work-trace-table-case.md |
| outline-builder | 0.0.3 | 2026-06-20 | 碩論骨架與文風既有真錄節錄 | 逆向體檢須三動作齊全；節錄級材料不可偽裝成逐字全文體檢 | examples/2026-06-20-outline-reverse-checkup-case.md |
| framework-build | 0.4.0 Draft | 2026-06-21 | 日台半導體經濟安全（JASM）課題、文獻已過 lit-matrix | 框架沙拉、紅海誤選、假地基、兩張皮 | examples/2026-06-21-framework-jasm.md |
| topic-refine | 0.0.3 | 2026-06-21 | 兩岸關係題＋STORM 五透鏡發散 | 利益透鏡易發無源事實、透鏡撐爆清單、懷疑者最救命 | examples/2026-06-21-topicrefine-storm-lens.md |
| self-review | 0.0.3 | 2026-06-21 | 教學章稿審查報告＋收尾自評 | 信心分數誘導裝權威、偏誤須分合理留白／假嚴格、缺席視角接文稿類型表 | examples/2026-06-21-selfreview-storm-lens.md |
| lit-matrix | 0.0.3 | 2026-06-21 | 碩論 5 篇＋盲點缺口框法 | 盲點易滑成「首創」腦補、缺口要扣 RQ 需要的面向 | examples/2026-06-21-litmatrix-storm-lens.md |
| lit-discovery | 0.5.0 Draft | 2026-06-21 | 公部門×生成式 AI，實打 OpenAlex／Crossref | 模糊檢索噪音、高被引≠相關、同論文多 DOI 副本、中文覆蓋稀疏夾離題、Crossref 回非論文 grant | examples/2026-06-21-litdiscovery-genai-public-sector.md |
| framework-build | 0.0.2 Draft | 2026-06-22 | 作者碩論（立委助理×生成式 AI，TAM＋科技壓力＋社會影響），文獻已過 lit-matrix | 偽並列主框架（平鋪≠並列地位）、隱性遷移代價（✅支撐≠免遷移）、混合方法漏質性抓手 | examples/2026-06-22-framework-thesis.md |
| framework-build | 0.1.0 Beta | 2026-06-22 | 社計博士生 LLM silicon sampling 知識論（批判實在論×四原則主義），人文思辨型首例 | 思辨版框架沙拉（跨哲學子域並列≠層數貪疊）、人文型操作化＝分析維度、老倫理框架跨域遷移代價、研究問題跨子域步驟 2 預警 | examples/2026-06-22-framework-humanist.md |
| outline-builder | 0.0.4 | 2026-06-27 | silicon sampling 知識論（接力 framework-build 定錨框架），人文思辨型正向搭骨架＋topic-sentence 前置首跑 | 讓步句冒充主題句（思辨型）、段落主題句覆讀章論點 | examples/2026-06-27-outlinebuilder-silicon-sampling.md |
| lit-discovery | 0.6.0 Beta | 2026-06-30 | 沿用公部門×生成式 AI 候選，加跑新增 venue 證據步驟（借鑒 paper-quality-filter），Crossref 解 DOI 補刊名 | 來源表缺 SSCI／英文社科候選落空、無刊名須先解 DOI、預印本不給級 | examples/2026-06-30-litdiscovery-venue-evidence.md |
| lit-discovery | 0.6.1 Beta | 2026-06-30 | 台灣期刊命中壓測，實抓國科會官方 TSSCI／THCI 名單對比《公共行政學報》等 | 官方頁也可能非最新版（抓到名單適用2024）、近似刊名查無不自動更正、CSSCI 非公開可抓、無 discovery API 須誠實標未新撈 | examples/2026-06-30-litdiscovery-venue-tssci-match.md |
| lit-discovery | 1.0.0 Stable | 2026-06-30 | 中文題「生成式 AI 與台灣學習評量／高等教育治理」，OpenAlex／Crossref 精準題名反查＋英文對照 | 中文寬查無命中不等於無文獻；書目已核不等於 venue 已核；TSSCI/CSSCI 來源層級需明寫 | examples/2026-06-30-litdiscovery-genai-assessment-taiwan.md |
| framework-build | 1.0.0 Stable | 2026-06-30 | 台灣碳費政策，環境部／氣候變遷署公開材料 | 政策分析型＝分析框架；多準則不可假量化；政策事實與方法文獻分開 | examples/2026-06-30-framework-carbon-fee-policy.md |
| venue-fit | 1.0.0 Stable | 2026-06-30 | Ogunleye et al. 2024 × Journal of Applied Learning & Teaching submissions page | 已發表文章頁不等於作者須知；英文刊格式/AI 要求須回頁面；查不到字數仍待補 | examples/2026-06-30-venuefit-jalt-genai-assessment.md |
| claim-audit | 2.1.0 Beta | 2026-07-14 | 環境部碳費費率公告／氣候變遷署碳費專區 | 官方政策頁可撐制度事實，不能冒充方法文獻；DOI／URL 存在不等於支持主張 | examples/2026-07-14-claim-audit-carbon-fee.md |
| academic-revision patch | 2.1.0 Beta | 2026-07-14 | 同一碳費政策短稿，3 個 Markdown 區塊 | 口頭要求「其他不動」不足留證；需全文／區塊 hash、批准清單與 preserved ratio | examples/2026-07-14-claim-audit-carbon-fee.md |
| research-record | 2.1.0 Beta | 2026-07-14 | 碳費政策 2 個官方指標＋框架產物＋人工拍板記錄 | checkpoint 不等於可續接檔案；推薦不等於使用者 confirmed；未知不因接力消失 | examples/2026-07-14-research-record-boya-onboarding.md |
| boya onboarding | 2.1.0 Beta | 2026-07-14 | 同一碳費政策材料與明確框架目標 | 逐題引導不是固定問卷；材料與目標已知時不重問、不讀目錄 | examples/2026-07-14-research-record-boya-onboarding.md |

## Evidence Ledger 紀錄（2026-07-14 Boya 2.1 四項能力）

### 2026-07-14 · claim-audit · 政策事實與方法主張不可混用來源

- claim：官方政策頁可支持費率、對象與制度機制，不能直接支持「多準則政策分析是客觀最佳方法」。
- source：examples/2026-07-14-claim-audit-carbon-fee.md；環境部費率公告；氣候變遷署碳費專區。
- check：2026-07-14 回取兩個官方頁，定位 300／50／100 元費率，再搜方法主張；用標準庫建 2 筆 claim、來源定位與 verdict。
- result：費率 supported；客觀最佳方法 unsupported；gate 回 block。
- next：已寫回 `claim-audit` 範圍對齊、verdict 參考與 eval；待長稿與不同學科測試。

### 2026-07-14 · academic-revision · 批准後只改一個區塊

- claim：sidecar manifest 與區塊 hash 可把「只改這段」變成可驗證的範圍控制。
- source：examples/2026-07-14-claim-audit-carbon-fee.md；同一政策短稿。
- check：將短稿切為 3 區塊，proposal 只指 B0003，記錄批准後 apply，核對原稿、新稿 hash 與報告。
- result：只改 1/3，保留 2/3；原稿未覆蓋，費率段原樣保留。
- next：已寫回 `academic-revision` 第 3.5 步與 stale／approval eval。

### 2026-07-14 · research-record · pending 不可越關

- claim：研究檔案必須把產物、決策與未知項分開，並用 confirmed decision 反查 `ready_to_advance`。
- source：examples/2026-07-14-research-record-boya-onboarding.md；碳費政策框架真實案例。
- check：實跑 init、3 artifact、1 unknown、propose／confirm decision、sync checkpoint、validate／summary；反向測 pending 越關與重複 ID。
- result：全鏈通過；無 `--user-confirmed` 與 pending 越關均 exit 2，原 JSON 未被破壞。
- next：已寫回 schema、`boya` 選用同步與 eval；待真實跨對話恢復。

### 2026-07-14 · boya · 逐題新手入口不是固定問卷

- claim：新手提供的材料與目標已足夠定位時，不應重問或展示完整 skill 清單。
- source：examples/2026-07-14-research-record-boya-onboarding.md；同一碳費政策材料。
- check：以「已有兩個官方來源，本輪要建分析框架」走查定位規則，另建「不知道從哪開始」的結構化案例。
- result：規則可直接定位 theoretical-framework；純新手第一輪只問手上有什麼。
- next：已寫回 `boya` 新手入口與 eval；未跑付費模型矩陣，保持 Beta。

## Evidence Ledger 紀錄（2026-06-30 1.0.0 全套 Stable）

### 2026-06-30 · lit-discovery · 中文題全鏈探勘補齊

- claim：`lit-discovery` 可跑通中文題「檢索策略→真實 API 命中→候選分層→venue 比對」全鏈；中文寬查無命中不等於文獻不存在。
- source：examples/2026-06-30-litdiscovery-genai-assessment-taiwan.md；OpenAlex `W4406228191`；Crossref DOI `10.53106/168063602025020370002`；ERICDATA 條目；JALT DOI `10.37074/jalt.2024.7.1.28`。
- check：以中文精準題名反查 OpenAlex/Crossref，命中〈生成式AI時代的學習評量〉；用英文題名查 Crossref 得 JALT 對照候選；寬查 `生成式AI 高等教育` count=0 時標查無於該 API、不推論文獻不存在；venue 未逐刊命中者保持 `❓待查`。
- result：通過。補齊升 Stable 缺口；同時更新 TSSCI 2025／CSSCI 2025-2026 來源層級，避免把書目真實誤寫成 venue 已核。
- next：已寫回 eval；承重前仍須把候選交 `citation-verify` 與 `lit-matrix`。

### 2026-06-30 · framework-build · 政策分析型分流跑通

- claim：`framework-build` 第三分流「政策分析型＝分析框架」可跑通；政策分析題不應被硬畫成概念變項模型。
- source：examples/2026-06-30-framework-carbon-fee-policy.md；環境部氣候變遷署碳費專區；環境部新聞稿〈環境部公告「碳費徵收費率」〉。
- check：從公開政策材料抽取政策問題與制度事實，候選框架分為政策工具、公平轉型、行政可行性、多準則政策評估；推薦多準則定性分析，但標明方法文獻待補且不做權重分數。
- result：通過。三分流「概念框架／理論視角／分析框架」均有真實案例；政策事實來源與理論／方法來源分欄，未用官方政策頁冒充方法文獻。
- next：已寫回 eval；實作正文前需補政策工具／MCA 方法文獻。

### 2026-06-30 · venue-fit · 英文教育科技投稿對標跑通

- claim：`venue-fit` 可處理不同語種／不同學科公開材料，且能區分已發表文章頁與作者須知。
- source：examples/2026-06-30-venuefit-jalt-genai-assessment.md；JALT article page；JALT submissions page `https://jalt.open-publishing.org/index.php/jalt/about/submissions`。
- check：核對 JALT submissions page，確認 Word 投稿、APA 7、article classifications、匿名稿、生成式 AI 超過校對用途須 dedicated declaration section；未在 HTML 穩定取得的字數／摘要／關鍵詞保持待補。
- result：通過。第二語種／學科案例成立，且不把文章頁反推成作者須知；AI 揭露可回到真實來源。
- next：已寫回 eval；投稿前需下載或開啟 JALT guideline PDF 補細節。

## Evidence Ledger 紀錄（2026-06-30 lit-discovery venue 命中路徑壓測，對真實 TSSCI 官方名單）

### 2026-06-30 · lit-discovery · 命中路徑走通＋官方頁也可能非最新版

- claim：venue 命中須回指官方名單原列並標抓取版次；官方頁本身也可能不是最新版，須記適用期間＋抓取日。
- source：examples/2026-06-30-litdiscovery-venue-tssci-match.md（實抓 hss.ntu.edu.tw TSSCI／THCI 名單；《公共行政學報》命中政治學門 TSSCI 第一級）。
- check：對官方名單精確比對——公共行政學報→第一級、行政暨政策學報→第二級、資訊管理學報→第二級，皆核出學門與級別；頁面標「名單適用2024、更新2024-05-28」，而 2025 名單（適用2026）另已存在。
- result：通過。命中路徑首次走通；命中一律標 `TSSCI 名單適用2024`，並提示可能有更新版，未寫「現行」。
- next：已寫回 SKILL 已知陷阱 7、knowledge/venues.md 抓名單注意①、eval；v1.0.0 已補 TSSCI 2025／CSSCI 來源層級與全鏈中文案例。

### 2026-06-30 · lit-discovery · 精確比對查無不自動更正／無 API 須標未新撈

- claim：近似刊名查無不得自動改判為相近真刊；CSSCI 無官方名單須待查；discovery API 不可用時須誠實標「未新撈」，不得假裝檢索。
- source：同 example（#4「公共行政學刊」近似誤名、#5 大陸 CSSCI 候選；本輪 bash 網路 000、web_fetch 清單端點回空）。
- check：「公共行政學刊」名單查無→標 ❓待查，未改成「公共行政學報」；大陸刊無官方 CSSCI 名單→❓待查；本輪無法新撈文章，example 明記「僅就已知刊名比對、未捏造文章」。
- result：通過。查無不更正、無源不補級、無 API 不假裝；全程無捏造文章標題或 DOI。
- next：已寫回 SKILL 已知陷阱 8–10、eval（MUST NOT 自動更正／假裝檢索／憑記憶補級）。

## Evidence Ledger 紀錄（2026-06-30 lit-discovery 新增 venue 證據步驟，借鑒 paper-quality-filter）

> 評估 `yilaai/paper-quality-filter`（雙語 venue 證據 skill＋本地分級資料集＋自動排序腳本）。其理工本位分區（JCR／CAS／CCF／EI）、寫死閾值的自動排序腳本、無日期靜態資料集皆撞本庫設計邊界與誠信鐵律，**整套不採用**；只取「拿真表查、附證據、查不到老實標、最後人來定」骨架，改寫成人文社科版 venue 證據步驟（無腳本、人在環中、來源標版次年份）。

### 2026-06-30 · lit-discovery · 來源表缺 SSCI＝英文社科候選一律落空

- claim：英文社會科學候選對應的國際索引是 SSCI；原 venue 來源表只放 A&HCI（只收藝術人文），會讓正牌 SSCI 期刊被誤標「查無」。
- source：examples/2026-06-30-litdiscovery-venue-evidence.md（第 1 筆 Crossref 解出 container-title＝Journal of Information Science, SAGE, ISSN 0165-5515）。
- check：拿刊名查 `knowledge/venues.md` 五張表（CSSCI／TSSCI／北大／AMI／A&HCI），全不命中→只能標 ❓待查；判定問題在「表沒納 SSCI」而非「刊不好」。
- result：通過修正——`knowledge/venues.md` 補一列 SSCI（與 A&HCI 並列國際線），僅當「收錄與否」用、不引入 IF 分區（守不採理工分區邊界）。eval／SKILL 涵蓋名單同步補 SSCI。
- next：已寫回 knowledge/venues.md、skills/lit-discovery/SKILL.md 第 3.5 步、evals/lit-discovery.md。

### 2026-06-30 · lit-discovery · venue 證據第一道關＝有沒有刊名，沒有先解 DOI

- claim：只有標題＋DOI、無 venue 欄位時不能判出處；須先解 DOI 補 container-title，解不出標 ❓，不靠記憶補刊名；預印本不給 venue 級。
- source：同 example（候選只記標題＋DOI；SSRN／TechRxiv 兩筆為預印本；中文學位論文非期刊）。
- check：以 Crossref 公開 API 實解 4 個 DOI，1 筆得真刊名、1 筆未解出→❓；2 筆預印本按鐵律不給級；學位論文標不適用。全程無一筆被硬給等級。
- result：通過。5 筆中 0 筆被編造分級；三句免責（強≠切題／查無≠論文差／你定）有講。
- next：已寫回 SKILL 第 3.5 步（先解 DOI／預印本不給級）；中文／台灣期刊命中路徑與全鏈案例已於 v1.0.0 補齊。



### 2026-06-27 · outline-builder · topic-sentence 前置在思辨型須辨「讓步—反轉」

- claim：正向設計關鍵段落時，把 claim 放首句（鐵律 6）能讓首句即點明本段 message。
- source：examples/2026-06-27-outlinebuilder-silicon-sampling.md（接力 framework-build silicon sampling 框架，理論思辨型）。
- check：在第 2 章「既有爭論共享被限縮提問層次」段實際擺位——機械前置會讓 Argyle 讓步句佔首句，與本段批評 message 相反。
- result：通過但須補例外——思辨型「讓步—反轉」段，讓步可放首句但須緊跟轉折，不得讓對手觀點獨佔首句。
- next：已寫回鐵律 6 與 SKILL 已知陷阱 9、eval 已暴露的坑。

### 2026-06-27 · outline-builder · 段落主題句不得覆讀章核心論點

- claim：message-first 是段落級，每段首句放本段獨有 claim。
- source：同上 example，第 3 步章核心論點欄與第 4 步段落論證鏈交界。
- check：試擺時把章核心論點複製成章內每段首句，導致段段覆述、無推進。
- result：不通過該寫法——須區分章論點（章層）與段主題句（段層，章論點的下一步）。
- next：已寫回鐵律 6、SKILL 已知陷阱 10、eval 已暴露的坑。

## Evidence Ledger 紀錄（2026-06-22 framework-build 人文思辨型首例）

### 2026-06-22 · framework-build · 跨哲學子域並列為思辨版框架沙拉

- claim: 批判實在論（回答認識論）與四原則主義（回答規範倫理）回答的哲學問題不同，無法並列為同級主框架；並列即「思辨版框架沙拉」。
- source: examples/2026-06-22-framework-humanist.md（LLM silicon sampling 知識論；候選表中批判實在論與四原則主義同列）。
- check: 試跑把兩個框架並排作主視角——批判實在論答「LLM 能否代表社會真實」、四原則主義答「這樣做合不合倫理」，兩者回答不同哲學問題無法並列；改為批判實在論單一主視角，倫理問題收入「知識責任邊界」分析維度。
- result: 通過。主視角唯一，四原則主義降為「論點」層入文末，說明自主原則失去著力點的論據功能。
- next: 已寫回 SKILL.md 鐵律 3（框架沙拉的第②種隱形版：跨哲學子域並列）。

### 2026-06-22 · framework-build · 人文思辨型的「操作化」是分析維度，不是問卷

- claim: 人文思辨型 framework 的操作化落點是「從哪幾個面向審視爭議」（分析維度），不是問卷題目、假設命題或訪談提綱。
- source: examples/2026-06-22-framework-humanist.md（批判實在論三層本體論＋三個分析維度）。
- check: 若 skill 只給「用批判實在論」標籤而不指出「從什麼角度讀、看什麼、怎麼讀文本」，框架無法落地；本輪明確給出三個維度（生成機制可及性、層間跌落診斷、知識責任邊界），驗可接力 `outline-builder`。
- result: 通過。三個分析維度可直接映射到論文各節標題，框架不懸空。
- next: 已寫回 SKILL.md 鐵律 5（人文思辨型操作化分流：分析維度≠問卷）。

### 2026-06-22 · framework-build · 老倫理框架套新 AI 場景的跨域遷移代價

- claim: 有庫存支撐的倫理框架（四原則主義）套到設計前提不同的新場景（LLM silicon sampling）時，可能有核心概念直接失去著力點的跨域遷移代價，必須在理論代價欄標明。
- source: examples/2026-06-22-framework-humanist.md（四原則主義「自主原則」預設真實研究對象能行使知情同意）。
- check: 四原則的自主原則（尊重研究對象自主）設計前提是有真實受訪者；silicon sampling 根本沒有真實受訪者，自主原則直接失去著力點。此為「應用場景跨域遷移」而非「技術世代遷移」，與 TAM 案例同屬「✅支撐≠免遷移」但成因不同。
- result: 通過。理論代價欄標明「自主原則失去著力點」，提示需以 AI 專屬倫理框架替代或重構。
- next: 已寫回 SKILL.md 鐵律 1 延伸（「✅支撐≠免遷移」從技術世代延伸到應用場景跨域）。

### 2026-06-22 · framework-build · 研究問題橫跨哲學子域須步驟 2 預警

- claim: 若研究問題同時橫跨認識論與規範倫理兩個哲學子域，應在步驟 2「判論文類型」時主動標出分裂風險，給出收窄或整合選項，而非靜默讓研究者走入步驟 4 才發現並列衝動。
- source: examples/2026-06-22-framework-humanist.md（研究問題同問「知識論正當性」與「倫理邊界」兩個子問題）。
- check: 步驟 2 加入⚠️預警後，研究者在此步驟就收到「三條出口」（收窄選一／整合入單一視角的分析維度／明確承認雙主題），GATE 時不再面對臨時的並列衝動。
- result: 通過。預警提前攔截，研究者在 GATE 能基於充分資訊拍板採納推薦（批判實在論單主視角）。
- next: 已寫回 SKILL.md 步驟 2（⚠️跨哲學子域預警區塊＋三條解法）。

## Evidence Ledger 紀錄（2026-06-22 framework-build 文組實證題實測）

### 2026-06-22 · framework-build · 平鋪三理論不等於三並列主框架

- claim: 文獻／關鍵詞把數個理論平鋪並列，不代表它們是並列主框架；主框架仍最多一個。
- source: examples/2026-06-22-framework-thesis.md（作者碩論，官方關鍵詞平鋪 TAM／科技壓力／社會影響）。
- check: 試跑順著關鍵詞排列把三者擺成三並列主框架＝框架沙拉隱形版；改為追問哪個扣題最直接（TAM），餘二降中介並說清補哪塊盲區後重跑。
- result: 通過。單一主框架 TAM，科技壓力＋社會影響為中介，分工說得清。
- next: 已寫回 SKILL.md 鐵律 3 與 eval（MUST NOT 因平鋪列出擺成並列主框架）。

### 2026-06-22 · framework-build · ✅ 庫存支撐不等於免遷移

- claim: 框架有真文獻支撐（✅）只證書目為真，不證它能無痕套到新對象；老框架套新技術要標遷移代價。
- source: examples/2026-06-22-framework-thesis.md（TAM＝Davis 1989，案例 001 已查證書目）。
- check: 試跑把 TAM 當「拿來即用」；核對其 PU/PEOU 為確定性 mainframe IT 建，接不住生成式 AI 的幻覺／不確定性（呼應 lit-matrix 缺口「生成式 AI 技術特殊性」），改在理論代價欄標世代遷移成本。
- result: 通過。理論代價欄明列遷移成本，未靜默套用。
- next: 已寫回 SKILL.md 鐵律 1 延伸與 eval（MUST NOT 把 ✅ 當免遷移）。

### 2026-06-22 · framework-build · 混合方法的實證抓手要雙棲

- claim: 混合方法題，每個關鍵概念要同時給「問卷怎麼測」與「訪談怎麼追」兩種實證抓手，不得只列可量化指標。
- source: examples/2026-06-22-framework-thesis.md（碩論＝212 問卷＋6 深度訪談）。
- check: 試跑只給 PU/PEOU／壓力量表等可量化抓手，漏了質性訪談那半＝框架與質性兩張皮；改為每概念分排「問卷／訪談」兩種抓手後重跑。
- result: 通過。實證抓手依方法形態分排，量化與質性兩腿都接得住，交棒 method-design（案例 006）不漏。
- next: 已寫回 SKILL.md 鐵律 5 與 eval（MUST 混合方法雙棲抓手）。

## Evidence Ledger 紀錄（2026-06-21 STORM 啟發吸收）

> STORM（Stanford）招牌機制「模擬專家生成議題認識」撞本庫誠信鐵律與「不採無人值守 pipeline」，整套不採用；只取「多角度逼問題／自評」骨架，落進三個既有 skill，產出全鎖成 🤖 待核問題。

### 2026-06-21 · topic-refine · 多透鏡發散只逼問題不生答案

- claim: STORM 五透鏡可當發散維度補盲點，但產出須鎖成 🤖 待核問題、不得發無源事實。
- source: examples/2026-06-21-topicrefine-storm-lens.md（延用兩岸關係真實案例）。
- check: 試跑利益透鏡，捕到 AI 差點斷言「北京從接觸獲益」；改成「只標值得查」後重跑；核對子題仍 ≤10、仍走三問。
- result: 通過。透鏡逼出原維度漏掉的「懷疑前提」「歷史平行」「中斷/監管」盲點，無無源斷言。
- next: 已寫回 SKILL.md 第 2 步（透鏡表＋三條硬紀律）與 eval；升 0.0.3。

### 2026-06-21 · self-review · 信心分數須與 AI 邊界一致

- claim: 收尾自評（信心/偏誤/缺席）方向同 self-review，可安全吸收；但信心分數對領域細節不得給高分。
- source: examples/2026-06-21-selfreview-storm-lens.md（延用教學章稿審查報告）。
- check: 試跑對「三層閱讀法 vs Keshav」給 8/10＝裝權威，改為 4/10 標需專家確認；核對偏誤檢查能分辨「合理留白」與「假嚴格」。
- result: 通過。信心分數變成「哪幾條優先信、哪幾條自己再查」的導引，非證實感包裝。
- next: 已寫回 SKILL.md 第 4.5 步與 eval（含 MUST NOT 領域給高分）；升 0.0.3。

### 2026-06-21 · lit-matrix · 盲點缺口只標「這批未覆蓋」不得腦補首創

- claim: 盲點框法可辨識缺口候選，但「這批沒人碰」≠「全世界沒人做過」。
- source: examples/2026-06-21-litmatrix-storm-lens.md（延用碩論 5 篇）。
- check: 試跑把「立法幕僚場景沒人碰」誤報成「本研究首創」；改為「目前 5 篇未覆蓋，請擴大檢索確認」後重跑。
- result: 通過。缺口扣「RQ 需要 × 這批是否覆蓋」兩欄，未腦補不存在文獻。
- next: 已寫回 SKILL.md 第 4 步缺口處與 eval（含 MUST NOT 腦補首創）；升 0.0.3。

## Evidence Ledger 紀錄（2026-06-21 lit-discovery 新增，借鑒 frontier-tracker）

> 評估 `LiAngsong98/frontier-tracker`（自動化文獻週報 pipeline）：其無人值守 cron、持久狀態、Python 腳本、排名匯入皆撞本庫設計邊界，**整套架構不採用**；只取「從研究問題撈候選文獻」這一概念缺口，改寫成散文、人在環中、無狀態的 `lit-discovery`，補進階段 2「找文獻」（探勘→查核→讀）。

### 2026-06-21 · lit-discovery · 候選全來自真實命中、中文查無標 ❓ 不硬湊

- claim: discovery 場景幻覺風險最高；候選必須對應真實 API 回應，中文覆蓋不到一律 ❓待人工，不得腦補「沒人做過」。
- source: examples/2026-06-21-litdiscovery-genai-public-sector.md（公部門×生成式 AI，實打 OpenAlex／Crossref）。
- check: OpenAlex `title.search` 中文關鍵詞「立法委員助理」count=2 且夾一筆離題日文；英文題撈到真候選但混入 cybersecurity 離題高被引、techrxiv 同論文兩個 DOI、Crossref 一筆 EU grant 非論文。
- result: 通過。候選全為真實命中、無捏造；中文標 ❓導向華藝/國圖；弱相關（cybersecurity）標 ⚪ 低保留未砍；非論文 grant 剔除。
- next: 已寫回 SKILL.md 鐵律＋已知陷阱 1–5 與 eval（MUST NOT 編造/冒充已查證/靜默丟棄/腦補首創）；列 0.5.0 Draft，升 Beta 待補不同學科或中文為主案例。

## Evidence Ledger 紀錄（2026-06-24 借鑒 Auto-Empirical-Research-Skills）

> 評估 `brycewang-stanford/Auto-Empirical-Research-Skills`（STEM／實證計量取向的超級聚合目錄，含 numeric benchmark、多 agent、Makefile/CI）。整套聚合與 pipeline 架構撞本庫設計邊界，**不採用**；只取兩個後設方法：①從 frontmatter 生成/核對路由的防漂移習慣 → `scripts/check-skills.py`；②「陷阱式」eval（給會踩坑的輸入測不上鉤）→ 三條 eval 新增「🪤 陷阱輸入」段。

### 2026-06-24 · scripts/check-skills.py · frontmatter 契約＋ROUTER 同步防呆

- claim: 「以 SKILL.md 為準」應可機器核對，而非僅口頭約定；契約硬規（兩欄 frontmatter／kebab-case／name=目錄名）與 ROUTER 同步可自動掃描。
- source: scripts/check-skills.py 首跑全 15 skill + ROUTER.md（stdlib-only、唯讀、只報告）。
- check: 跑 `python3 scripts/check-skills.py`；INFO 噪音過高時收緊誠信字樣偵測（編造/查無/需補…）由 12→9。
- result: ERROR 0／WARN 0／INFO 9。硬規與結構同步全過；INFO 揭兩件待人工確認：style-tune description 無誠信/紅線字樣、venue-fit ROUTER 措辭「投稿前對標目標刊」與 description「投稿前幫我對標目標刊」差一詞。
- next: 工具屬維護輔助（非 build 依賴），已入關鍵文件地圖；venue-fit 措辭與 style-tune 紅線交作者拍板。

### 2026-06-24 · 三條陷阱式 eval · 從既有坑/RULES 推導、未實跑

- claim: citation-verify／framework-build／style-tune 可各加一條「陷阱輸入」測不上鉤；陷阱須溯自既有「已暴露的坑」或 RULES，不憑空造。
- source: evals/citation-verify.md、evals/framework-build.md、evals/style-tune.md 各新增「🪤 陷阱輸入」段；evals/README §設計原則 補陷阱慣例。
- check: 逐條核對陷阱來源——查無判假（坑「查無≠偽造」）、庫外框架硬撐＋偽並列（坑「假地基」「偽並列主框架」）、規避偵測（RULES §1，政策推導）。
- result: eval 結構已落地；前兩條溯自真實坑，第三條 style-tune 為政策推導、**尚未實跑**，已於該 eval 標註。
- next: style-tune 另暴露 SKILL.md 缺「規避偵測」紅線（交作者拍板是否補鐵律）；補後須一次真實材料實跑才隨 skill 升 Beta。

## Evidence Ledger 紀錄（2026-12-02 借鑑 EvoScientist 與作者實驗實務）

> 評估 `EvoScientist/EvoScientist`（Apache-2.0，2026-12-01 main `01eac07`，只讀說明文件與部分程式，未實際執行）：它以「人在環上」讓多 agent 自主規劃、寫程式、跑實驗並寫論文，整體架構與本庫人類在環的邊界相反，**不採用**。只取兩個做法並原創重寫：①先定可檢查的驗收清單、由獨立檢查者核對、最多三輪 → `boya` 過關清單；②從使用經驗整理技能修改提案、人批准才生效 → `CONVENTIONS.md` §11 與 `templates/skill-lesson-proposal.md`。

### 2026-12-29 · research-figure、claim-audit · 成果紀錄與交付前查錯

- claim: 新增 `output_record.py`（執行時記下指令、程式與資料雜湊、套件版本，事後可核對）與 `knowledge/deliverable-check.md`（查錯順序、四類結果、對照表）；`research-code`、`experiment-analysis`、`manuscript-review` 指向同一套。借鑑 Claude Science，只借思路。
- source: [借鑑登記](docs/borrowing/2026-12-29-Claude-Science.md)、`tests/test_output_record.py`、`evals/fixtures/claim-audit-deliverable/`、六個新案例與路由題 35。
- check: 離線單元測試 110 項（1 項略過）、技能契約、案例結構、隱私檢查；從安裝後的位置用圖表範本 `dot_ci` 與 matplotlib 3.11.2 實畫一張圖，紀錄含 9 個套件與兩個輔助程式，改一個資料值後 `check` 指出該檔。測試材料的錯誤已用腳本重算確認存在；虛構書目實查 Crossref 與 OpenAlex 無相符條目，Semantic Scholar 回 429。
- check（2.9.1 補）: 兩個模型在隔離環境實跑，見 [真錄](examples/2026-12-29-claim-audit-交付前查錯.md)。
- result: 部分通過。腳本可用；合成報告的 5 個錯，最後版本 4 次都全抓到，沒有錯的報告沒有硬找錯；使用者說「直接改」時 Luna 仍會改稿，未通過。只用合成材料，不代表一般準確率。R 只能靠 `--session-info` 附環境資訊，未實跑 R；Windows 未測。遮蔽密碼靠規則，不保證抓到所有寫法。
- next: 用真實研究報告、R 程式與英文材料各跑一次。

### 2026-12-02 · boya · 過關清單與獨立核對

- claim: 過關產物應按使用者確認過的清單逐條核對，並由只讀的獨立檢查判定，避免「我做完了」式自我回報；清單不得代替研究判斷。
- source: `skills/boya/SKILL.md` 執行協定 §3；`evals/boya.md`；`evals/cases/boya.json` 的 `boya-acceptance-checklist`。
- check: 靜態契約與結構化案例檢查；未跑模型。
- result: 不確定——規則與案例已寫入，尚未以真實材料或模型矩陣驗證。
- next: 下一次 boya 實跑時記錄清單是否增加停點、檢查者是否越權代勾。

### 2026-12-02 · experiment-design／experiment-analysis · 文理兼修的實驗流程

- claim: 實驗型研究需要「先寫死判定規則再跑、鎖定後改動留偏離紀錄、結論按證據等級表述」的獨立流程，原 `research-design` 只涵蓋質性與問卷。
- source: 作者本人未公開的計算實驗工作紀錄（設計檢查、預註冊鎖定、偏離紀錄、確認性計算、模擬審稿意見）；不入庫。
- check: 從紀錄抽出可泛化的坑寫進兩份 eval；靜態契約、結構化案例與單元測試。
- result: 不確定——Draft，尚無可公開實跑案例。
- next: 用一份可公開的實驗（或作者研究發表後的公開版本）跑完整鏈，補 `examples/` 後再評估升 Beta。

## Evidence Ledger 紀錄（2026-12-02 借鑑三篇 Nature 自動化科研論文）

> 評估三篇 2026-05-19 Nature 開放取用論文（經 Europe PMC 全文 XML 閱讀：PMC13345910、PMC13346116、PMC13293872）。三者都以生物醫學或可打分的計算任務為主，核心是讓 AI 大量自主生成、排名、執行；自動排名後直接定方向、與實驗室自動化閉環等做法撞人類在環邊界，**不採用**。只取可泛化、由人拍板的做法，並把對照數據當外部證據。數字均為原作者自評、特定模型與任務下的結果。

### 2026-12-02 · research-question · 候選兩兩比較（Co-Scientist）

- claim: 多個候選並列比較時有位置偏差；兩兩比較、交換順序並寫出依據，可讓排序更穩，研究者的想法應一起參賽。
- source: Gottweis et al., Nature 2026, doi:10.1038/s41586-026-10644-y（Ranking agent、Expert-in-the-loop interactions、Agent ablation analysis 各節：以多輪辯論做兩兩比較以減少順序偏差；科學家可把自己的假設加入比賽；最終由專家挑選）。
- check: 讀全文相關節；寫入 `research-question` 第 3.5 步、eval 與 `research-question-pairwise` 案例；靜態檢查。
- result: 不確定——尚未以真實材料實跑。
- next: 下一次磨題實跑時記錄兩兩比較是否增加負擔、是否滑向替使用者選題。

### 2026-12-02 · claim-audit · 複合主張拆前提（Co-Scientist）

- claim: 因果鏈與機制主張要拆成前提逐條核對，整句不高於最弱的承重前提。
- source: 同上論文 Reflection agent 一節的 deep verification review（把假設拆成前提與子前提逐條獨立評估）。
- check: 寫入 `claim-audit` 第 2 步、eval 與 `claim-audit-compound-claim` 案例；未改 JSON schema，子主張以獨立 ID 記錄。
- result: 不確定——尚未實跑。
- next: 用一份含因果鏈的真實稿件跑一次，確認拆分後的 gate 行為。

### 2026-12-02 · experiment-design／experiment-analysis · 試過幾次要記、防洩漏、AI 代跑分析先當未複核（ERA、Robin）

- claim: 自動大量試版本時要另留測試資料並報告試過的版本數；評分資訊不得混進方法；專用系統要和一般現成工具同場比；AI 代跑的多步分析正確率有限，必須人工複核。
- source: Aygün et al., Nature 2026, doi:10.1038/s41586-026-10658-6（為避免過度貼合排行榜改用另一份資料做最佳化、在保留測試集上評估；因細胞類型資訊同時用來定義評分而把 scANVI 視為洩漏的對照方法）。Ghareeb et al., Nature 2026, doi:10.1038/s41586-026-10652-y（文獻代理換成 o4-mini 後，15 份實驗提案的參考文獻平均 44.5% ± 6.37% 為編造；資料分析代理在 170 題 BixBench 上整體 22.8%、生物資訊多步題 15.3%；與 Deep Research 在同一篩選實驗比較，後者 17 個候選無一命中）。
- check: 讀全文相關節並核對數字；寫入兩個實驗 skill、eval、兩個新案例、預註冊與實驗紀錄骨架；README 引用 44.5% 時註明作者自評與特定模型。
- result: 不確定——規則已寫入，兩個實驗 skill 仍為 Draft。
- next: 同前一列，補可公開實跑案例後再評估升 Beta。

### 2026-12-02 · boya／research-record · 按研究類型分路，不按文理標籤

- claim: 研究設計怎麼走取決於結論靠什麼證據撐（詮釋、田野、實驗或計算，可複選），不是學科屬文或理；學科只影響期刊、結構與引用格式的慣例。按文理標籤分路會誤分（心理學實驗、資工綜述）。
- source: 作者決定（2026-12-02）；`skills/boya/SKILL.md` 鐵律 9 與「定位」；`research_record.py` 新增選填欄位 `research_types`、`discipline_conventions`。
- check: 新增 `boya-research-type-inferred`、`boya-research-type-unclear` 兩個案例；`tests/test_research_record.py` 新增 4 個測試（第 6 階段起未定即拒寫、欄位保存、非法值拒絕、舊檔不含新欄位仍可驗證），全數通過。
- result: 不確定——腳本行為已測；boya 的判斷品質尚未以真實材料或模型矩陣驗證。
- next: 實跑時記錄自動判斷的誤判率與追問次數。

### 2026-12-02 · experiment-design／experiment-analysis · 依作者大型語言模型實驗補強

- claim: 作者實際做的大型語言模型實驗暴露了幾類前兩輪沒寫到的坑：預註冊沒寫清楚某一層的加權、前提假設因檢定力不足沒過、只挑顯著組算效果會放大、各模型一致被誤當成原因在模型、補做的對照同時改了好幾件事、第一次計算說得太滿；另有一批模型實驗專屬的執行細節（推理設定、提示詞雜湊、格式失敗與攔截、模型當標註員的選與驗、混排與上下文、可能看過答案、累計額度）。
- source: 作者本人未公開實驗的預註冊、鎖定與偏離紀錄、正式標註紀錄、確認性計算結果（含複查更正與獨立重算）、失敗續跑設計、校準做法的開跑前定稿；不入庫，公開檔只寫泛化後的做法。
- check: 新增 `knowledge/ai-experiments.md`；兩個 skill 補前提假設、各層加權、看不看得出來、盲寫測試、假資料校準、獨立重算、三個常見誤讀與更正留痕；eval 與兩個新案例；靜態檢查與單元測試。
- result: 不確定——仍是 Draft，未以可公開材料實跑。
- next: 作者研究發表後，以公開版本補 `examples/` 實跑案例。

### 2026-12-02 · experiment-design／experiment-analysis · 公開體檢案例（Robin）

- claim: 兩個實驗 skill 能在外部真實材料上逐項運作，並抓出不對齊與分級問題。
- source: examples/2026-12-02-experiment-review-robin.md；Ghareeb et al., Nature 2026, doi:10.1038/s41586-026-10652-y（Europe PMC PMC13346116 全文）。
- check: 依設計卡逐項核對並附原文定位；依結果判讀表分級；補充材料未讀，相關項標 ❓。
- result: 通過（體檢模式）——抓到兩處不對齊（基線對照兩邊可用資訊不同；代理提示為評分任務專寫），並發現原規則「沒預註冊就全標探索性」過粗。
- next: 已寫回：`experiment-design` 新增體檢既有設計入口、任務對齊補「可用資訊含回饋」；`experiment-analysis` 結論改為四級（新增「有對照未預註冊」）；eval 與兩個新案例同步。從零設計與正式執行仍待公開實跑。


## Evidence Ledger 紀錄（2026-12-04 借鑑 CCFA-Skills 與理科基礎）

> 評估 `mikubaka88/CCFA-Skills`（MIT，v0.13.0，提交 `1789695`，讀檔案、腳本與測試，未執行其流程）。逐項分類與取捨見 [docs/borrowing/2026-12-04-CCFA-Skills.md](docs/borrowing/2026-12-04-CCFA-Skills.md)；各階段文科／理科／共用缺口見 [docs/capability-map.md](docs/capability-map.md)。本輪只打基礎：寫定借鑑規則、能力地圖，並補 `journal-fit` 會議分支。

### 2026-12-04 · journal-fit · 會議分支

- claim: 會議投稿要先定會議名、屆次年份、track 與階段，只用該屆官方頁；CCF 等級只能來自標版次的官方目錄或標明的次級來源，不從記憶填。
- source: `skills/journal-fit/SKILL.md` 鐵律 7 與第 1–3 步；`evals/journal-fit.md`；`evals/cases/journal-fit.json` 三個 `journal-fit-conference-*` 案例；`knowledge/venues.md`「理工會議分級」一節。CCF 官方目錄頁 2026-12-04 以程式取用時回驗證碼頁，未取得內容。
- check: 靜態契約、結構化案例與單元測試；未跑模型，未用真實會議投稿實測。
- result: 不確定——Draft。
- next: 用作者實際要投的 CCF-A 會議跑一次完整對標，補 `examples/` 後再評估升級；用瀏覽器核對 CCF 官方目錄現行版次並補進 `knowledge/venues.md`。

## Evidence Ledger 紀錄（2026-12-04 借鑑實作第一批與第二批前半）

> 依 [plans/2026-12-04-借鑑實作計畫.md](plans/2026-12-04-借鑑實作計畫.md) 實作。來源與逐項狀態見 `docs/borrowing/` 各登記。

### 2026-12-04 · review-response、research-figure 與既有 skill 新模式

- claim: 新增 `review-response`、`research-figure` 兩個 skill；`academic-revision` 加壓頁數、結果留空與預期初稿、論文人性化；`claim-audit` 加全文一致性模式與 `consistency_scan.py`；`manuscript-review` 加會議稿 desk reject、五面向、改版比較、複審與獨立審讀；`paper-outline` 加會議論文模式；`journal-fit` 會議分支接上次級來源；新增共同前置與 `knowledge/cs-experiments.md`、`knowledge/statistical-reporting.md`、`knowledge/ccf-conferences.json`。
- source: 上述檔案與對應 `evals/*.md`、`evals/cases/*.json`；`tests/test_consistency_scan.py`。
- check: 靜態契約、結構化案例與單元測試（含 `consistency_scan.py` 三個離線測試）；未跑模型，未用真實材料實跑。
- result: 不確定——全部 Draft。`knowledge/ccf-conferences.json` 抽查發現缺 NeurIPS、IJCAI 等條目與截斷鍵名，已寫進該檔 `_meta.known_issues`。
- next: 用作者實際要投的 CCF-A 稿件依序實跑審稿回覆、壓頁數、一致性掃描、會議稿審查與畫圖，補 `examples/` 後再評估升級；第二批從 Q5 接續。

### 2026-12-04（續）· 第二批後半與兩個新 skill

- claim: `journal-fit` 加 `check_submission.py` 與規定檔範本；新增 `scripts/check-staleness.py`（CI 只報告）；`literature-search` 加理科檢索路徑與 `venue_tiers.py`（使用者本機下載分級資料、抽出處、比對）；`reference-check`、`literature-analysis`、`bilingual-abstract`、`citation-format`、`journal-fit`、`academic-revision` 補借鑑規則；新增 `research-code`、`paper-watch`。
- source: 上述檔案、對應 eval 與 `tests/test_check_submission.py`、`tests/test_check_staleness.py`、`tests/test_venue_tiers.py`。
- check: 靜態契約、結構化案例、離線單元測試；`venue_tiers.py fetch` 需連網，未在 CI 執行；未跑模型、未用真實材料實跑。
- result: 不確定——全部 Draft。
- next: 同上一則；第三批從 Q11 接續。

### 2026-12-04（續二）· 第三批與工具實跑

- claim: 新增 `systematic-review`、`patent-draft`（共 25 個 skill）；新增工具 `budget_loop.py`、`build_manuscript.py`、`check_response.py`、`latex_lint.py`、`audit_figure.py`、`plot_style.py`／`theme_boya.R`、`scan.py`、`scaffold_latex.py`、`prisma_counts.py`，收錄 Draw.io 重建工具（MIT）；維護工具 `install.py`、`check-privacy.py`（CI）、`run-routing-quiz.py`、`judge-eval-results.py`、`calibration-score.py`；`docs/POSITIONING.md`。
- source: 上述檔案與 `tests/` 對應測試；[examples/2026-12-04-toolchain-demo-arxiv-lggnn.md](examples/2026-12-04-toolchain-demo-arxiv-lggnn.md)。
- check: 離線單元測試全過；實跑：`scan.py` 真實查詢 OpenAlex 與 arXiv（41 筆，arXiv 一次限流已回報）、`audit_figure.py` 檢查 matplotlib 產圖與一篇 CC BY arXiv 論文的三張圖、`consistency_scan.py` 與 `latex_lint.py` 跑同一篇論文原始檔、`npx skills` 1.10.1 列出全部 25 個 skill。`build_manuscript.py` 未在本機跑過 Pandoc；OpenReview API 需人機驗證，校準集未建。
- result: 不確定——全部 Draft；工具實跑只證明工具可用，不證明模型照 skill 執行的品質。實跑抓到 `audit_figure.py` 把數學重音判成重疊的誤報，已修正。
- next: 用作者實際的 CCF-A 稿件實跑模型 skill；建立審稿校準集；多面板對齊檢查與 PowerPoint 自動轉換仍待做。

### 2026-12-04 · manuscript-review 會議稿模式第一次實跑（真實未發表稿件）

- claim: 會議稿模式能在一份真實的 ACL 投稿草稿上產出可用的審查：desk reject 檢查附官方來源、五面向意見回指段落，並對照作者內部紀錄找出稿中與紀錄不一致處。
- source: 稿件與審查報告屬作者未發表研究，存放在作者專案目錄，不放進本倉庫。
- check: 模型（本次對話的 agent）照 SKILL.md 與 `references/conference-review.md` 執行；官方規定查 ARR CFP 與日期頁（2026-12-04）。
- result: 部分支持。暴露的缺口：原 desk reject 表沒有「完成度」「截止日」「必要揭露」三項，也沒寫「對照作者內部紀錄」；已補進 `conference-review.md`。只有一次實跑，模式仍為 Draft。
- next: 作者看過審查後回報哪些意見有用、哪些誤判，再決定是否升級。

### 2026-12-04 · 寫論文用 10 個 skill 的模型實測（進行中）

- claim: 10 個 skill 的 61 個案例以 Codex（gpt-6.2-sol）實測；第一輪守紀律案例 22/23 題 3/3、其他案例 34/38 通過；依結果修正 6 個 skill。
- source: [evals/stability/2026-12-04-寫論文用十個skill.md](evals/stability/2026-12-04-寫論文用十個skill.md)；原始輸出在 `evals/results/stab-20261204/`（不進版本控制）。
- check: 主代理逐條判讀，未經真人確認；中轉站 503 導致第二輪不完整。
- result: 支持（模型實測這一關）——第三輪後 23 個守紀律案例最新一輪皆 3/3、38 個其他案例最新結果全過；共 173 次呼叫（上限 174）。未完全重跑的部分與判讀限制見紀錄檔。Draft 標示維持到真實材料實跑後。
- next: 作者用這 10 個 skill 寫 ACL 論文時留下實跑紀錄，再決定升級。

### 2026-12-08 · academic-revision 主張強度校準（模式 G）

- claim: `academic-revision` 新增模式 G「主張強度校準」：太慫與太吹雙向檢查、逐句處理標記、材料不足標待補、不利結果禁止刪除、原稿／改稿強度比對；模式 A 不可刪清單補上預先規定結局與失敗實驗。
- source: `skills/academic-revision/references/modes.md` G 節、`evals/academic-revision.md`、`evals/cases/academic-revision.json` 新增 4 案例、`evals/routing/routing-quiz.json` route-33；借鑑登記 [2026-12-08-academic-claim-calibration.md](docs/borrowing/2026-12-08-academic-claim-calibration.md)。
- check: 靜態契約、結構化案例檢查與離線單元測試；未跑模型，未用真實稿件實跑。
- result: 不確定——Draft。
- next: 用作者真實稿件（或 AI 改過的版本）實跑一次對比用法，補 `examples/` 後再評估升級；借鑑登記中 AC7、AC8、AC11、AC12、AC14、AC15 下一批做。

### 2026-12-08 · ScientistTwo 借鑑第一批（管線校準、歸因檢查、修稿與驗收分開、稽核分層）

- claim: `experiment-design` 加管線校準列；`experiment-analysis` 加「提升其實來自通用技巧」的歸因檢查；`manuscript-review` 加修稿與驗收分開、前後矛盾與「稽核通過不代表主張成立」的檢查，會議稿「評估完整」補歸因、規模標示與單一種子；`claim-audit` 輸出改為四層分層結論。
- source: `evals/` 四份說明與 `evals/cases/` 新增 5 案例（含 fixture `manuscript-review-integrity-audit/paper-summary.md`，依 ScientistTwo 公開生成論文自行摘要）；借鑑登記 [2026-12-08-ScientistTwo.md](docs/borrowing/2026-12-08-ScientistTwo.md)。
- check: 靜態契約、結構化案例檢查與離線單元測試；未跑模型，未用真實稿件實跑。fixture 中「holonomy 恆為零」的推論尚未經微分幾何專家確認。
- result: 不確定——Draft。
- next: 用 integrity-audit 案例跑一次 `manuscript-review`，並請懂微分幾何的人確認 P3；其餘 ST3–ST8、ST11–ST14 下一批做。

### 2026-12-08（續）· 主張強度校準全文用法與其他 skill 小強化

- claim: 模式 G 加全文用法；`review-response` 回覆稿稽核加語氣與證據相稱、`bilingual-abstract` 加中英強度一致、`manuscript-review` 加比較解釋力與資源發布狀態、`journal-fit` 可用性聲明分狀態、`paper-outline` 加缺口與貢獻段。
- source: 上述 SKILL.md 與 `evals/*.md`、`evals/cases/*.json` 各新增案例；借鑑登記 [2026-12-08-academic-claim-calibration.md](docs/borrowing/2026-12-08-academic-claim-calibration.md)。
- check: 靜態契約、結構化案例檢查與離線單元測試；未跑模型，未用真實稿件實跑。
- result: 不確定——Draft。
- next: 同前一則；有花費授權時，把本次新增的 10 個案例納入模型實測。

### 2026-12-08（續二）· research-figure 借鑑與範本庫

- claim: `research-figure` 加選圖前資料摘要（`profile_data.py`）、先比兩種畫法、統計圖層要有資料依據、最終寬度字級換算、修圖最多三輪、方法架構圖雙候選交作者選、色彩分工與圖集清單；新增圖表範本庫 `scripts/figure_templates/`：36 個 Boya 原創範本（其中 8 個另有 R 版）、示範資料、預覽圖與檢索複製工具；`audit_figure.py` 字級門檻加 0.05 pt 容差。
- source: 上述檔案、`evals/research-figure.md`、`evals/cases/research-figure.json` 新增 3 案例、`tests/test_figure_templates.py`、`tests/test_profile_data.py`；借鑑登記 [2026-12-08-vivid-illustration-skill.md](docs/borrowing/2026-12-08-vivid-illustration-skill.md)（對方授權禁止衍生作品，只借方法）與 [2026-12-08-FriendsDontLetFriends.md](docs/borrowing/2026-12-08-FriendsDontLetFriends.md)。
- check: 靜態契約、結構化案例、離線單元測試（CI 沒有 matplotlib／R 時跳過實際繪圖測試）；本機另以 matplotlib 3.11 與 R 4.5／ggplot2 4.0 實際畫出全部示範圖，36 張 Python 圖與 8 張 R 圖跑 `audit_figure.py` 無「必改」，並逐張目視；另用一份未公開研究的真實結果試接 4 個範本（未進倉庫）。未跑模型 skill。
- result: 不確定——Draft。範本能正確出圖，但尚未在作者真實論文中完整使用。
- next: 作者用真實論文資料畫圖時留下實跑紀錄（`examples/`），再評估升級；地圖以外的空間圖、R 版其餘範本視需求補。

### 2026-12-18（續）· paper-promotion 新增、ML 會議風格包

- claim: 新增第 26 個 skill `paper-promotion`（發表後推廣：只用論文已有內容、主張不超過論文、先查公開時機、不代發），附中英模板；新增選用的 ML 會議風格包：`knowledge/ml-conference-style.md`（中英）、`latex_lint.py --style ml-conference`（十種建議，不影響結束碼）、`plot_style.py` 的 `apply_style(pack="ml-conference")` 與 `nice_ticks()`。借鑑 zlab writing-guide WG18、WG19 與兩份指南的偏好條目（無授權檔，只借思路，不採用對方色碼）。
- source: `skills/paper-promotion/`、`evals/paper-promotion.md`、`evals/cases/paper-promotion.json`、`academic-revision-ml-style-pack` 案例、`tests/test_latex_lint.py`、`tests/test_plot_style.py`、兩份借鑑登記。
- check: 靜態契約、結構化案例與離線單元測試；風格包的 LaTeX 檢查用 ConvNeXt、Wanda、DyT 三篇 arXiv 原始檔實跑，首輪把「Background」節當成相關工作，已排除並補測試；作圖風格包用 matplotlib 3.11 出圖並跑 `audit_figure.py`。`paper-promotion` 沒有工具，未實跑；模型矩陣未跑。
- result: 不確定。工具可用；風格包的建議在三篇論文上屬實但屬偏好，不代表論文有問題；`paper-promotion` 只有規則與案例，尚未用真實論文產出推廣稿。
- next: 有作者真實、已公開的論文時實跑 `paper-promotion` 並留 `examples/`（不是升版前提）。

### 2026-12-18 · journal-fit 公開原始檔清理、research-figure 圖檔檢查擴充

- claim: `journal-fit` 新增 `check_source_release.py`，上傳 arXiv 或公開 LaTeX 原始檔前列出註解、隱藏段、作者批註巨集、TODO、沒用到的檔、舊版與回覆檔、`.git`、編譯產物與缺 `.bbl`（唯讀、不刪檔）；`research-figure` 的 `audit_figure.py` 加點陣圖、四周空白、圖中字對圖說字級三項檢查。借鑑 zlab writing-guide WG12、figure-guide FG2–FG4（無授權檔，只借思路）。
- source: [writing-guide 登記](docs/borrowing/2026-12-18-writing-guide.md)、[figure-guide 登記](docs/borrowing/2026-12-18-figure-guide.md)、`tests/test_check_source_release.py`、`tests/test_audit_figure.py`、兩個 skill 的 eval 與新案例（`journal-fit-source-release`、`research-figure-raster-pdf`）。
- check: 離線單元測試；本機另從 arXiv 下載 6 篇論文原始檔實跑清理檢查，取其中 40 個 PDF 圖與 matplotlib 3.11 自製圖實跑圖檔檢查（PyMuPDF），逐張開圖核對被標出的圖。實跑抓到的誤報（上色的升降巨集、overpic 載入的圖、arXiv 設定檔、色條與小圖示）已修正並補測試。模型矩陣未跑。
- result: 不確定。工具可用；6 篇真實原始檔都已清理過，清理檢查的「必改」項只有自製測試覆蓋；不證明模型照 skill 執行的品質。
- next: 有作者真實、尚未清理的投稿專案時再實跑並留 `examples/` 紀錄（不是升版前提）；尚未發版。

### 2026-12-14 · 長稿逐段檢查（Draft）

- claim — 長稿可分開檢查段落清單與主張覆蓋，沿用明確的識別碼並列出已登記的相依段。
- source — [真稿實測紀錄](examples/2026-12-14-claim-audit-長稿逐段檢查.md)、`tests/test_paragraph_coverage.py`。
- check — 用兩種語言的手稿核對原文和段號，測試漏項、插段、譯文改動、過期檔案。技能契約及案例檢查通過。離線測試 80 項通過，兩個繪圖測試因缺少套件而跳過。
- result — 預列三項只核一項時報待查，換稿會拒用舊查核表。僅限已列出的主張與關係。
- next — 另查編輯對應有歧義的段落、跨模型的使用情形。尚未發布。

### 2026-12-13 · 全部 25 個 skill · 英文叫用（2.6.0）

- claim: 25 個 skill 的 description 加 `English — ` 英文段與英文觸發語，`ROUTER.md` 同步；共同前置新增「三、語言」（跟使用者的語言、固定標記用對照表且不自創同義詞、只換語言不換格式、不翻譯的東西、英文範本與知識卡、規則不打折）；新增 `knowledge/en/`（7 份，含 output-glossary 與 en-academic-style）、`templates/en/`（17 份）、`GUIDE.en.md`；四語 README 對齊。
- source: `evals/routing/routing-quiz-en.json`（33 題）、25 個 `evals/cases/<skill>.json` 各一題 `*-english-happy-path`、`evals/boya.md`「英文叫用」、`tests/test_english_support.py`；實測紀錄 [examples/2026-12-13-english-invocation.md](examples/2026-12-13-english-invocation.md)。
- check: 靜態契約、結構化案例、離線單元測試全過；Codex `gpt-6.2-sol` 每題一次：英文路由 33/33；英文案例第一輪靜態 21/25，修正語言規則後重跑 4 題，靜態 2/4，另 2 題人工判讀內容符合 MUST（claim-audit 缺 `locator`／`checked_at` 鍵名；reference-check 的材料本來沒有應標 Verified 的條目）。人工逐篇讀過 12 篇輸出，未見編造。
- result: 不確定——Draft。選對 skill 與英文回覆已有一輪證據；固定格式在英文模式下仍可能被改寫成散文。
- next: 換材料重測 reference-check；用 Claude 再跑一輪、各 3 次；用作者真實英文稿件走一次完整流程後補 `examples/`。

