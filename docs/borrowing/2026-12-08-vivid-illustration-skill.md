# vivid-illustration-skill

- 來源：https://github.com/yjz211/vivid-illustration-skill
- 查看日期與版本：2026-12-08，提交 `b9d5c1e`（2026-11-22）
- 授權：自訂「Vivid Illustration Skill Personal Non-Commercial License 1.0」。只准個人非商業使用；未經書面許可，不得修改、改編、翻譯、延伸、製作衍生作品、二次開發、再散布或商用。第三方元件與素材另依各自授權。
- 對方定位：科研與數學建模繪圖總入口，分「數據圖」與「架構圖」兩條通道；數據圖靠 145 個繪圖範本加 3 套組合範本，架構圖靠 196 套 SVG 素材，附本機網頁工作台與可編輯 PPTX 匯出。
- 讀過的部分：`LICENSE`、`README.md` 授權段、`SKILL.md`、`channels/*/SKILL.md`、`figure-selection.md`、`color-selection.md`、`template-fidelity.md`、`original/drawing-guide.md`、`original/review-policy.md`、`original/upstream-planning.md`、`architecture/WORKFLOW.md`、`architecture/paths/A.md`、`B.md`、`architecture/ATTRIBUTION.md` 開頭。範本原始碼、工作台、測試與 PPTX 轉換程式只看了檔名與規模，沒有讀內容。

## 授權帶來的做法限制

對方授權禁止衍生作品與再散布，Boya 是 MIT 公開倉庫，所以：

- 不複製、不翻譯、不改寫對方任何檔案的文字、程式、範本、色板數值、素材、預覽圖或目錄結構；也不把對方倉庫放進 Boya 或其他公開位置。
- 只借「怎麼做」的通用方法（例如先看資料再選圖、以最終寬度換算字級），由 Boya 依自己的規則原創撰寫，並在 README 具名致謝。
- 實作時不對照對方檔案逐段改寫；需要的工具（資料摘要、色彩工具）照 Boya 需求從零寫。

另外，對方 `architecture/ATTRIBUTION.md` 自述其架構素材「部分幾何與構圖衍生自已有論文圖」，底層論文圖的權利不因整理而消失。這部分即使授權允許也不能收。

## 和 Boya 現有內容的重疊

`research-figure` 已有：先寫一句圖要表達的關係、依關係選圖型、只用真實資料、交付可重跑程式、以最終寬度作圖、同一方法全文同色、交付前檢查與 `audit_figure.py`、Draw.io 重建可編輯圖。以下不重列。

## 對方範本庫的組成（2026-12-08 補查）

只讀了對方公開的目錄檔 `catalog/selection-index.jsonl`（148 筆，每筆一句用途說明），沒有讀範本程式。

| 前綴 | 數量 | 內容 |
|---|---|---|
| `advanced` | 39 | 進階圖型：棒棒糖、啞鈴、桑基、瀑布、生存曲線、火山圖、校準圖、漏斗圖、網路、山脊、性能剖面等 |
| `screenshot` | 32 | 依截圖重做的造型圖：三維體繪製、等值面、旭日、玫瑰、巢狀環形、徑向柱、弦圖、極座標圖等 |
| `competition` | 29 | 數學建模競賽常用：收斂曲線、龍捲風圖、三維曲面、中國省級分級地圖、甘特圖、可行域等 |
| `empirical` | 21 | 實證社會科學與計量：森林圖、平行趨勢、事件研究、安慰劑、邊際效應、傾向分數匹配平衡、空間自相關等 |
| `basic` | 12 | 基本圖：分組長條、堆疊、折線、散點迴歸、相關矩陣、環形、雨雲圖等 |
| `academic` | 12 | 機器學習論文：消融、訓練曲線、降維嵌入、注意力熱圖等 |
| `template` | 3 | 組合範本（小提琴加 Pearson、兩種 SHAP 組合） |

觀察：

- 同一種圖重複出現：相關矩陣約 5 個、散點加邊緣分布約 5 個、雨雲圖約 4 個、雷達約 3 個，另有殘差診斷、多步預測衰退、河流圖、瀑布、Pareto 前緣各 2 個以上。
- 約 30 個是造型或三維圖（環形、玫瑰、徑向、三維柱），多數不適合論文證據圖。
- 部分編號與內容對不上，例如 `academic.confusion_matrix` 說明是雨雲分布、`academic.feature_importance` 是三維損失地形、`academic.benchmark_table` 是三維點雲。
- 扣掉重複與造型圖，不同的「要表達的關係」約 40–50 種。Boya 補範本以這個口徑為目標（每種關係一個範本、可用參數切換變體），不追總數。

## 可借項目

| 編號 | 優先 | 項目 | 類別 | 對方位置 | 對到能力地圖 | 建議做法 | 狀態 |
|---|---|---|---|---|---|---|---|
| VI1 | ★ | 選圖前先摸清資料：列數、欄位型別、缺值、數值範圍、分組與每組樣本數；欄位意思不靠欄名猜 | 共用 | `figure-selection.md` §1 | 圖表 | 強化 `research-figure`：新增原創 `scripts/profile_data.py`（標準庫讀 CSV） | 已做（Draft） |
| VI2 | ★ | 沒指定圖型時，先比兩種都有真實資料支撐的畫法，只交資訊多、層次清楚的一種；同一組座標疊互補圖層優先於拼多面板，多面板要寫出每格貢獻 | 共用 | `figure-selection.md` §3、`original/drawing-guide.md` | 圖表 | 強化 `references/chart-selection.md` | 已做（Draft） |
| VI3 | ★ | 統計圖層（信賴帶、顯著性、門檻線、可行域）要有資料依據；資料撐不起就拿掉該層並在說明寫原因，不填數字 | 共用 | `template-fidelity.md` §2 | 圖表 | 強化 `research-figure` 鐵律 1 | 已做（Draft） |
| VI4 | ★ | 畫布寬於最終版面時，印出字級 = 程式字級 × 最終寬 ÷ 畫布寬，作圖前先算 | 共用 | `template-fidelity.md` §2 | 圖表 | `plot_style.py` 加 `printed_pt()`；寫進 `figure-qa.md` | 已做（Draft） |
| VI5 | ★ | 修圖輪數上限：首輪出圖後每張圖最多修三輪；第三輪後還有問題就照實列出，不標通過，一般美觀偏好不觸發新一輪 | 共用 | `original/review-policy.md` 第 1 點 | 圖表 | 強化 `research-figure` 第 4 步；與 EvoScientist「最多重做三輪」一致 | 已做（Draft） |
| VI6 | ★ | 方法架構圖出兩個候選（保留原構圖／重新排版），同寬並排給作者選，不替作者挑；選定後只改選中的那張 | 共用 | `architecture/WORKFLOW.md`、`paths/A.md`、`paths/B.md` | 圖表 | 強化 `research-figure` 第 3 步；作者選擇是人類在環關卡 | 已做（Draft） |
| VI7 | ☆ | 色彩分工：類別用離散色、單向強度用循序色階、正負偏差用中心為中性色的發散色階；柱、箱、帶用淺填色配原色邊；特別強調色每張圖至多兩個 | 共用 | `color-selection.md` | 圖表 | `plot_style.py` 加 `lighten()`、`diverging_colors()`；規則寫進 `figure-qa.md`；色值沿用既有 Okabe–Ito，不用對方色板 | 已做（Draft） |
| VI8 | ☆ | 整篇論文的圖集規劃：每張圖登記一句主張、圖型、資料來源、章節、最終寬度、輸出路徑；畫完逐項對帳，不漏項 | 共用 | `original/upstream-planning.md` | 圖表 | 強化 `references/core-figures.md` 加圖集清單表；不採對方 JSON 驗證器與數量下限 | 已做（Draft） |
| VI9 | ☆ | 同一份程式出中英文兩版圖：顯示名稱用對照表切換，不改資料欄名與分組鍵 | 共用 | `channels/vivid-figure-skill/SKILL.md`「圖內語言」 | 圖表 | 寫進 `figure-qa.md`；工具待需求出現再做 | 已做（Draft，只有規則） |
| VI10 | ☆ | 自有範本庫：依表達目的檢索範本、看實際預覽、在範本程式上原地換資料，保留原設計的字級層次與圖層 | 共用 | `figure-selection.md` §2、`template-fidelity.md` | 圖表（缺口：範本庫） | 新增 `research-figure/scripts/figure_templates/`：Boya 原創範本加預覽與檢索工具；不收對方範本 | 已做（Draft）：36 個範本（其中 8 個另有 R 版；依「每種關係一個範本」口徑，對照上節約 40–50 種；三維與圓餅類刻意不收，理由見範本庫 README），見 `2026-12-08-FriendsDontLetFriends.md` |
| VI11 | ☆ | 方法架構圖匯出原生可編輯 PPTX（文字與形狀可改，不是整張圖貼進去），並實際打開核驗 | 理科 | `architecture/PPTX.md`（只看檔名與通道說明） | 圖表（缺口：可編輯圖） | 新增匯出工具，原創實作；與既有 Draw.io 路線並列 | 待做 |
| VI12 | ☆ | 空間資料圖：有真實地理或三維幾何時考慮地圖、剖面、三維表面；高度、場量、結構只能來自資料 | 理科 | `original/upstream-planning.md`「空間圖」 | 圖表 | 寫進 `references/chart-selection.md` 一列 | 已做（Draft） |
| VI13 | ☆ | 研究技術路線圖：開題、申請書常用，一張圖串起問題、方法、資料與章節 | 文科 | `original/upstream-planning.md` 圖集須含路線圖、`original/resources/assets/html-templates/tpl_roadmap.html`（只看檔名） | 圖表、研究設計 | 寫進 `references/core-figures.md`；路線圖每個方塊對到計畫書段落 | 已做（Draft） |
| VI14 | ☆ | 問卷量表與質性材料的圖：李克特量表用以中立項為中心的分歧長條圖，編碼頻次用排序點圖並標分母，行政區資料畫地圖時說明底圖來源 | 文科 | 由 VI2、VI7、VI12 轉用；對方附中國大陸省界資料檔 `china_provinces.geojson`（未讀內容） | 圖表 | 寫進 `references/chart-selection.md` | 已做（Draft） |

### 三類小結

- 共用：VI1–VI10，重點是先看資料、比兩種畫法、統計圖層要有依據、字級換算、修圖輪數上限、架構圖雙候選交作者選、色彩分工、圖集對帳。
- 理科：VI11–VI12，可編輯 PPTX 與空間／三維資料圖。對方的「每個推理題一張 TikZ 推導圖」屬數學建模競賽的固定要求，列入「需維護者決定」。
- 文科：對方以數學建模與理工論文為主，沒有專給文科的功能。VI13 是對方路線圖要求的文科用法；VI14 把對方的色彩與空間圖做法轉用到問卷、編碼與行政區資料，不是對方原有功能。

## 不借項目

| 項目 | 不借理由（必須指到第 2 節第 5 點的哪一條） |
|---|---|
| 對方任何文字、程式、範本、色板數值、預覽圖、工作台程式的複製、翻譯或改寫 | 違反誠信與產品邊界：版權風險。對方授權禁止衍生作品與再散布，Boya 為 MIT 公開倉庫 |
| 196 套 SVG 架構素材（含從中挑局部部件拼圖） | 違反誠信與產品邊界：版權風險。對方自述部分衍生自已發表論文圖，底層權利仍屬原作者或出版方 |
| 「圖集 → 寫論文正文 → 編譯 PDF → 頁面複審 → ready」一路接續的整題流程 | 與 AGENTS.md「刻意的設計邊界」衝突：一句話就從頭跑到尾的自動產圖與投稿包流程 |

## 需維護者決定

| 項目 | 碰到哪一條 | 借的話怎麼改才守得住 |
|---|---|---|
| 數據圖數量下限（至少 8 張，整題參考 18–30 張）與「每個推理題必有一張推導圖」 | 不違反誠信，但數量配額容易促成湊圖，和「每張圖先回答它支持哪一句主張，答不出來就刪」相衝 | 只在使用者明確說是數學建模競賽、且競賽規則有要求時，把數量當成提醒而非目標；每張圖仍要通過「支持哪一句主張」 |
| 本機網頁工作台（拖拉編輯、對話改圖、版本復原） | 不違反誠信與設計邊界，但屬另一個產品形態，Boya Skills 倉庫目前只放 skill 與標準庫腳本 | 若要做，歸 BOYA Desktop 倉庫評估，不放進 Skills 倉庫 |
