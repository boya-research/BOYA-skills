# Best-Paper-Writing-Skill（BPWS）

- 來源：https://github.com/gulucaptain/Best-Paper-Writing-Skill
- 查看日期與版本：2026-12-09，提交 `f10ba78`（2026-11-26，對方標 v1.2）
- 授權：CC BY 4.0（倉庫原創內容，含 skill 說明、參考檔、表格與腳本）；基礎 workflow 改自 Master-cai/Research-Paper-Writing-Skills（MIT，即 Boya 已登記的 RPWS）與彭思達公開筆記；`references/exemplars/` 內的論文摘句版權屬原作者，對方明說不在 CC BY 範圍內。Boya 全庫 MIT（inbound=outbound），因此 CC BY 的文字與腳本不照搬，只借思路、原創重寫，並在 README 致謝 gulucaptain。
- 對方定位：單一 skill，從 55 篇 CVPR／ICCV／NeurIPS 獲獎論文（另 5 篇留作測試）逐句標註歸納出寫法，替 ML／CV 論文起草標題、摘要、引言、方法、實驗與圖表規劃，並附對照語料的文風檢查腳本。
- 讀過的部分：`SKILL.md`、`references/` 的 claim-calibration、routing、corpus-profile、style-rules、figures（前半）、intake-form；`scripts/check_draft.py`、`check_figures.py` 開頭與規則表；`evals/` 的 case 與評分條目；`NOTICE.md`、`LICENSE`、`PAPER_LIST.md`、`CHANGELOG.md`。範文庫只看格式與前幾筆。
- 實際跑過：`check_draft.py` 用一段兩句的自擬英文測試（見「不借項目」第 1 列）。對方 README 的「測試案例 0 錯 0 警告」是對方自述，本次未重跑其 eval。

## 和 Boya 現有內容的重疊

它的基礎就是 RPWS，Boya 已借過（RP1–RP9 已做）：引言六段、方法三問、實驗三問、摘要模板、主張與證據對照表、逆向體檢。`paper-outline` 的 `conference-paper.md`、`section-drafting.md`，`academic-revision` 的模式 C（人性化）、E（範文寫法卡）、G（主張強度校準），以及 `research-figure` 的核心圖分工與圖集清單，已涵蓋大部分骨架。下表只列 BPWS 在 RPWS 之上新增、Boya 還沒有的部分。

## 可借項目

| 編號 | 優先 | 項目 | 類別 | 對方位置 | 對到能力地圖 | 建議做法 | 狀態 |
|---|---|---|---|---|---|---|---|
| BP1 | ★ | 英文摘要與引言的機械檢查腳本：樣板句與常見套話、起草痕跡（"supplied""the provided results""according to the input"、殘留的段落角色標籤與箭頭）、句尾 ", making …" 分詞尾巴比例、連接詞密度、數字個數、句長與連續短句；分 ERROR／WARN／NOTE，只報告不改 | 理科 | `scripts/check_draft.py`、`scripts/style_metrics.py` | 寫作與潤稿、自我審查 | 強化 `academic-revision`：原創重寫一支標準庫唯讀腳本；不收「限制／免責語」與「協定限定語」兩類規則（見不借項目）；標明是文本症狀，不是 AI 偵測，不以降低偵測分數為目標 | 待做 |
| BP2 | ★ | 起草痕跡檢查：正文不得出現描述「使用者給的材料」的字眼、流程標籤、方括號註記（`【待填】` 這類占位除外） | 共用 | `references/style-rules.md`「Never in the paper text」 | 寫作與潤稿 | 強化 `paper-outline` 的 `section-drafting.md` 交付前檢查；中文稿補對應字眼（「根據提供的資料」「依您給的結果」）；與「AI 起草，待作者逐句確認」標頭並存，不用來遮掩 AI 使用 | 待做 |
| BP3 | ★ | 數字分三種角色：摘要放 1–2 個主打數字、引言結果段放支持數字、其餘只進表格；每句先寫主張再掛數字 | 共用 | `references/claim-calibration.md` §4 | 寫作與潤稿、格式（摘要） | 強化 `bilingual-abstract` 與 `section-drafting.md`；社會科學量化稿同樣適用；只作建議範圍，不改作者數字 | 待做 |
| BP4 | ★ | 論文類型擴成 8 類（方法改進、新能力、經驗規律／縮放、重新檢驗既有說法、機制分析、理論、資料集／基準、量測系統），每類有自己的引言路線 | 理科 | `references/routing.md` §1、§3 | 大綱 | 強化 `paper-outline` 的 `conference-paper.md` §0（目前 4 類），補「重新檢驗」「機制」「理論」「量測」四條路線；用自己的話寫 | 待做 |
| BP5 | ☆ | 動機類型（失敗、成本、能力缺口、洞察、趨勢），每類附一個診斷問題，例如「能不能拿出一張基線明顯失敗的圖？」 | 理科 | `references/routing.md` §2 | 大綱 | 併入 BP4，放進思考表 | 待做 |
| BP6 | ★ | 研究張力分類：兩個目標互相拉扯、能力缺席、顯而易見的解法太貴、無法解釋的現象、懸而未決的問題、推翻既有看法 | 文科 | `references/routing.md` §2「Tension type」 | 大綱、理論或方法定錨 | 強化 `paper-outline` 思辨與政策結構的缺口段：「無法解釋的現象」「推翻既有看法」「懸而未決」對文科的問題意識最常用；接 AC15「不捏造既有研究失敗」，張力必須來自作者材料 | 待做 |
| BP7 | ☆ | 重新檢驗型論文的路線：先公允陳述既有看法 → 提出問題 → 我們怎麼檢驗 → 發現 → 立場 | 文科 | `references/routing.md` §3「re-examination」 | 大綱 | 強化 `paper-outline` 思辨結構；文科的商榷與再詮釋文章同構，立場句須由作者拍板 | 待做 |
| BP8 | ☆ | 給想法取一個短名稱（不同於方法名），以及一個讀者能想像的具體例子 | 共用 | `references/intake-form.md` S0、S0b | 大綱、寫作與潤稿 | 加進 `conference-paper.md` 思考表與 `paper-outline` 文科結構的選填欄；名稱由作者決定，AI 只能提候選 | 待做 |
| BP9 | ☆ | 主張索引：每個主張（缺口、洞察、各優點、各結果、立場）只出現在一段；列在兩段就合併 | 共用 | `SKILL.md` Step 4 | 自我審查、寫作與潤稿 | 強化 `manuscript-review` 的重複檢查與 `section-drafting.md` 對照表 | 待做 |
| BP10 | ☆ | 文風規則都有上下兩側：目標是範圍中段，不是壓到零；修掉一種症狀常造出相反的症狀（刪光連接詞變碎句、合併短句變分詞尾巴） | 共用 | `references/style-rules.md`「Every style rule has two sides」 | 寫作與潤稿 | 寫進 `academic-revision` 模式 C 的鐵律 | 待做 |
| BP11 | ★ | 圖的狀態分兩種：只有作者講清楚的機制示意圖可以先畫；凡是顯示結果的圖（渲染、曲線、數字）一律先留占位框，圖說寫完整圖表計畫，等作者給資料 | 理科 | `references/figures.md` §2、`assets/figures/figures_preamble.tex` | 圖表 | 強化 `research-figure` 圖集清單：「狀態」欄加「可先畫示意／占位待資料」；占位巨集原創重寫 | 待做 |
| BP12 | ☆ | 依動機類型選圖 1 的形式（診斷對照、機制對照示意、能力展示、曲線、概念圖、資料集）；圖說第一句寫結論 | 理科 | `references/figures.md` §3、§6 | 圖表 | 強化 `research-figure` 的 `core-figures.md`「動機例子」列 | 待做 |
| BP13 | ★ | LaTeX 圖表檢查：圖說缺漏、label 從未被引用、首次引用在圖之後的章節、結果曲線用點陣圖、寬度寫死、浮動體數量、殘留占位 | 理科 | `scripts/check_figures.py` | 投稿對標（缺口：LaTeX 投稿檔自動檢查）、圖表 | 併入 `academic-revision` 的 `latex_lint.py`（目前已查 label、未定義引用、TODO），補「label 未被引用」「點陣圖曲線」「首次引用位置」三項；原創重寫；不搬對方的獲獎論文圖說長度門檻當硬規 | 待做 |
| BP14 | ☆ | 離線填寫表單：必填 5 欄、建議 8 欄、其餘折疊；匯出 JSON，再轉成起草用的簡報，缺必填欄就報錯 | 共用 | `assets/intake_form.html`、`scripts/intake_to_brief.py` | 大綱、全程 | 先改成 Markdown 填寫範本附在 `conference-paper.md` 思考表；HTML 表單是否值得做，等真實使用者回饋 | 待做 |
| BP15 | ★ | eval 做法：拿已發表論文，只給事實與參考文獻（隱去原文），讓 skill 重建摘要與引言，再用條目評分，例如「摘要與引言的每個數字都出現在輸入或可由輸入算出」「只引用給定的文獻鍵」 | 共用 | `evals/*/case.yaml`、`evals/*/graders/` | 全程（品質閘門） | 用到 `paper-outline` 與 `section-drafting` 的 eval：選授權允許的開放論文（例如 CC BY）當案例；評分條目寫進 `evals/cases/*.json` | 待做 |
| BP16 | ★ | 檢查腳本只回報數值（數字個數、連接詞密度、分詞尾巴比例、句長、圖說長度），不內建對方的獲獎論文門檻；比較基準由使用者自帶 | 共用 | `scripts/style_metrics.py`、`references/corpus/corpus_stats.json` | 寫作與潤稿、自我審查 | BP1、BP13 的實作方式：預設只列數值與位置，使用者給基準檔時才標超出範圍；不把 CC BY 的統計表放進倉庫。2026-12-09 維護者決定 | 待做 |
| BP17 | ☆ | 分開兩種句子：設計理由是作者的立場，可以直接主張（「我們的想法是……」）；實驗主張照證據強度選用詞 | 共用 | `references/claim-calibration.md` §1 | 寫作與潤稿 | 寫進 `academic-revision` 模式 G；機制或因果解釋沒有被實驗直接支持時，仍保留假說語氣（AC13），不做成自動報錯。2026-12-09 維護者決定 | 待做 |
| BP18 | ☆ | 不用破折號：英文稿不用 em dash（—、`---`）與前後空格的 en dash，中文稿不用「——」；改用冒號、逗號、括號或拆成兩句。數字範圍（2–3）與連字號複合詞不算 | 共用 | `SKILL.md` Hard rules「No dashes」、`references/style-rules.md`「Colons yes, dashes no」 | 寫作與潤稿 | 寫進 `academic-revision` 模式 C 與 `section-drafting.md`，BP1 腳本預設檢查並附改寫建議；作者的文風側寫或投稿規範明確使用破折號時可關閉。2026-12-09 維護者決定採用（維護者本人同一偏好） | 待做 |

### 三類小結

- 文科：BP6、BP7。對方語料全是 ML／CV 論文，沒有文科專屬內容；這兩項是從它的論文類型與張力分類中挑出與文科問題意識同構的部分。
- 理科：BP1、BP4、BP5、BP11–BP13。重點是論文類型路線、結果圖不造假的占位做法，以及補能力地圖「LaTeX 投稿檔自動檢查」缺口的圖表檢查。
- 共用：BP2、BP3、BP8–BP10、BP14–BP18。

## 不借項目

| 項目 | 不借理由（必須指到第 2 節第 5 點的哪一條） |
|---|---|
| 「摘要與引言一律不寫限制、免責或自我削弱的句子」「混合結果只寫贏的範圍、不列輸的」，以及 `check_draft.py` 把 "does not imply""remains to be evaluated""within the tested budgets""in the evaluated setting" 判為 ERROR 的規則 | 違反誠信與產品邊界：等於選擇性報告；與 2026-12-08 已拒絕的上游 anti-defensive-writing「不說輸」同類，也和 AC10「不利結果、條件或樣本範圍不得刪」衝突。實測：輸入 "Although accuracy improves, this does not imply better reasoning." 被判 ERROR，但對方 `style-rules.md` §2 自己把同一句型列為「有邊界的結論」範例；真實的範圍限定語 "within the tested budgets" 也被判 ERROR。Boya 已有的模式 G 做的是雙向校準，借 BP 系列時沿用模式 G |
| 一次從表單起草標題、摘要、引言、方法、實驗並畫圖的整包流程 | 與 AGENTS.md「刻意的設計邊界」衝突（一句話從頭跑到尾），也違反 `section-drafting.md` 2026-12-04 維護者決定「一次一節，不一鍵寫整篇」。各節寫法照可借項目拆開借 |
| 範文庫內容（`paragraphs.jsonl` 原文段落、`phrasebank.csv` 例句、`cards/` 摘句） | 違反誠信與產品邊界：版權風險，對方註明摘句版權屬原作者、不在 CC BY 內；Boya 公開倉庫為 MIT。範文只用研究者自備、合法取得的論文，照模式 E 做寫法卡 |

## 需維護者決定

無。原列三項已於 2026-12-09 由維護者決定：

| 項目 | 決定 | 落到 |
|---|---|---|
| 內建對方的獲獎論文語料統計當比較基準 | 不內建；腳本只回報數值，基準由使用者自帶（原建議 a）。理由：統計表是 CC BY 4.0，與 Boya 的 MIT inbound=outbound 不合；且只來自 55 篇英文 ML／CV 獲獎論文，對方自述只是描述統計 | BP16 |
| 「核心想法不得寫成假說」 | 只借「設計理由可直接主張」的區分；未被實驗直接支持的機制或因果解釋保留假說語氣，不自動報錯 | BP17 |
| 不用破折號 | 採用，預設檢查；作者文風或投稿規範需要時可關閉 | BP18 |

## 落點

本次只完成評估與登記，未改任何 skill。之後動手時照 AGENTS.md 固定節奏：先寫 eval 再改 skill，全部先標 Draft。建議第一批：BP2、BP3、BP11、BP13（直接補現有缺口）；第二批：BP1 連同 BP16、BP18 一起做成檢查腳本，BP17 併入模式 G。致謝寫進 README：gulucaptain（Best-Paper-Writing-Skill，CC BY 4.0，只借思路），並沿用 RPWS 對 Master-cai 與彭思達的致謝。
