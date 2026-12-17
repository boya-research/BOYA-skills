# writing-guide（zlab，Princeton 劉壯實驗室）

- 來源：https://github.com/zlab-princeton-internal/writing-guide
- 查看日期與版本：2026-12-18，提交 `bcdf2aa`（2026-12-17）
- 授權：**倉庫沒有 LICENSE 檔**，GitHub 授權欄為空。README 寫「Others are welcome to adopt or adapt it for their own use」，屬非正式許可，不等於 MIT 等可再授權的條款。Boya 全庫 MIT，因此**不照搬原文**，只借思路並改寫，實作時在 README 致謝具名（Zhuang Liu／zlab-princeton-internal）。
- 對方定位：實驗室內部的 ML 會議論文寫作規範，約 90 條編號規則（G／S／C／L／N／T／P／AP／SUB／A／D），加上 LLM 使用建議與常用 LaTeX 設定。
- 讀過的部分：`README.md` 全文（359 行）、`README_CN.md` 確認與英文版同內容。倉庫只有這兩個檔，沒有腳本、測試或 eval。
- 同系列另有 figure-guide（見 [2026-12-18-figure-guide.md](2026-12-18-figure-guide.md)）、ai-paper-checking、peer-review、paper-rating，本次未評估。

## 整體判斷

- 這是一份**規則清單**，不是 skill：沒有流程、沒有工具、沒有測試。價值在「投稿前逐條核對」的條目，適合拆進 Boya 現有 skill 的檢查清單與腳本。
- 不少條目是**單一實驗室在 ML 會議的偏好**（相關工作放結論前、參考文獻 60 條以上、正文剛好 9 頁、全文幾乎不用破折號、引用顏色）。這類借進來時一律做成「作者選用的風格包」或「依 venue 規定」，不寫成 Boya 的通用硬規，否則會誤傷文科與期刊論文。
- 和已登記來源重疊不少：破折號（BPWS BP18）、label 未被引用與點陣圖（BPWS BP13）、AI 腔詞（`academic-revision` 已有）、頁數壓縮（CCFA B19 已做）、查引用存在（`reference-check` 已有）。重疊的項目併入原編號，不另做。

## 可借項目

| 編號 | 優先 | 項目 | 類別 | 對方位置 | 對到能力地圖 | 建議做法 | 狀態 |
|---|---|---|---|---|---|---|---|
| WG1 | ★ | 未附來源的共識宣稱：「普遍認為」「學界公認」「commonly assumed」「widely believed」必須附引用，否則改寫 | 文科 | L.10 | 自我審查 | 強化 `claim-audit` 與 `manuscript-review`：列為必查句型，中英文各一組觸發詞；文科思辨與政策論述最常見 | 待做 |
| WG2 | ★ | 核心貢獻要能用 2–3 句說清，並在摘要、引言明講，不讓讀者自己猜 | 共用 | G.2 | 自我審查、大綱 | 強化 `manuscript-review`：先請 skill 從稿中抽出貢獻句，抽不出或超過三句即列問題；文科改為「核心論點」 | 待做 |
| WG3 | ★ | 實驗或證據的主體必須支撐核心貢獻，不是旁支的「有趣現象」；核心部分篇幅要相稱 | 共用 | G.3、G.5 | 自我審查 | 強化 `manuscript-review`：做「章節篇幅 × 對應主張」對照；文科對應「證據材料是否服務主論點」 | 待做 |
| WG4 | ☆ | 結論必須超出摘要：可簡述結果，但要加詮釋、意涵或後續討論 | 共用 | S.8 | 自我審查、大綱 | 強化 `manuscript-review` 與 `paper-outline` 結論段寫法 | 待做 |
| WG5 | ☆ | 引言不放方法細節（資料版本、工具、超參數），讀者還不知道的脈絡往後移 | 理科 | S.6 | 大綱、自我審查 | 加進 `paper-outline` 的 `conference-paper.md` 引言寫法與 `manuscript-review` 會議稿檢查 | 待做 |
| WG6 | ☆ | 結構衛生：只有一個子節的節、子子節、過長標題（1–4 詞）、分析節用問題式標題 | 共用 | S.4、S.7、S.11 | 自我審查、格式 | 「單一子節」與「子子節」可做成 LaTeX／Markdown 機械檢查；標題長度與問題式標題做成建議，不設硬門 | 待做 |
| WG7 | ★ | 展示失敗案例，讓讀者看到方法在哪裡不行 | 理科 | S.10 | 結果判讀、圖表 | 強化 `experiment-analysis` 與 `research-figure`：結果包預設留失敗案例位置；與 Boya「不刪不利結果」一致 | 待做 |
| WG8 | ★ | 英文用詞細則：刪贅字（"is a method that does" → "does"）、句長長短交錯、不濫用 which／that／-ing 尾巴、不用自誇詞（novel、critical、great）、不用縮寫（isn't）、同節時態一致 | 理科 | L.1、L.3、L.4、L.5、L.7 | 寫作與潤稿 | 強化 `academic-revision` 的英文分支；自誇詞併入既有主張強度校準；-ing 尾巴與 BPWS BP1 合做 | 待做 |
| WG9 | ★ | 一致性機械檢查：縮寫首次出現要給全稱、e.g./i.e. 斜體與否一致、模型名寫法一致（GPT-5-thinking 與 GPT-5 (thinking)）、數字是否一律在數學環境、數字精度（81.23% → 81.2%） | 共用 | T.1、T.3、N.1、N.2 | 自我審查、寫作與潤稿 | 強化 CCFA B18 的全文一致性檢查；縮寫首見全稱中文稿同樣適用 | 待做 |
| WG10 | ★ | 引用精準：引的是最相關的那篇；同名方法不同論文（XXGPT）要分清；有正式發表版就不用 arXiv 版 | 共用 | C.1、C.12、C.4 | 找文獻（`reference-check`） | 強化 `reference-check`：新增「arXiv 條目查有無正式發表版」與「同名不同篇」兩項，查詢結果附證據，查無照現行規則標註 | 待做 |
| WG11 | ☆ | LaTeX 引用細則：`\citet`／`\citep` 判斷法（拿掉引用句子是否完整）、多筆依年份排序、引用前要有空格或 `~`、重複條目 | 理科 | C.1、C.6、C.11 | 格式 | `citation-format` 已有 citet／citep；補「拿掉測試」口訣、引用前空格與年份排序的機械檢查；重複條目已在 B18 | 待做 |
| WG12 | ★ | arXiv 原始碼會公開：上傳前刪 LaTeX 註解、未用的圖與舊檔（rebuttal.tex、舊版 tex）、作者批註巨集 | 理科 | A.6、P.5、P.6、SUB.8 | 投稿對標（缺口：LaTeX 投稿檔自動檢查） | 新增 `journal-fit/scripts/check_source_release.py`（與規定檔驅動的 `check_submission.py` 分開）：列出殘留註解、`\iffalse`／comment 隱藏段、作者批註巨集、TODO、未用到的圖／tex／bib、舊版與回覆檔、`.git`、編譯產物、缺 `.bbl`；只報告不刪檔 | 已做（2026-12-18） |
| WG13 | ★ | OpenReview／arXiv 摘要與 PDF 摘要同步，並去掉 `\citet`、`\emph`、方法名巨集等 LaTeX 殘留 | 理科 | SUB.6、SUB.7、A.2 | 投稿對標 | 新增小工具：從 main.tex 抽摘要、轉純文字、標出殘留指令，供作者貼上投稿系統；與作者手上的投稿系統版本比對由作者做 | 待做 |
| WG14 | ☆ | 版面收尾：段落末行只剩 1–3 個字、跨頁孤行（widow）、正文剛好填滿頁數 | 理科 | S.9、SUB.2、SUB.5 | 寫作與潤稿（壓到頁數） | 併入 CCFA B19 的頁數壓縮流程；「剛好填滿」改寫成「依 venue 規定，作者選擇是否填滿」 | 待做 |
| WG15 | ☆ | 附錄同標準：附錄超過 5 頁加目錄、不留單張小圖大片空白、每節不能只有表或圖沒有文字 | 共用 | AP.1–AP.6、SUB.4 | 自我審查、格式 | 加進 `manuscript-review` 檢查清單；「只有圖表沒有文字的節」可機械檢查 | 待做 |
| WG16 | ☆ | 方法名用 LaTeX 巨集，日後改名一處改完 | 理科 | P.4 | 大綱 | 加進 `paper-outline/scripts/scaffold_latex.py` 產生的骨架 | 待做 |
| WG17 | ★ | 把整份規範交給模型「逐條對照檢查」；同一模型開新對話重跑會找到新問題；逐段請模型「只在必要時給最小修改」 | 共用 | LLM Use G.3–G.5 | 自我審查、寫作與潤稿 | Boya 本身就是逐條檢查的載體；「開新對話重跑」對應 `manuscript-review` 已有的獨立審讀；「最小修改」對應 `academic-revision` 局部修訂。只需在 README 範例提及，不另做功能 | 待做 |
| WG18 | ☆ | 程式釋出 README 清單：論文標題、機構、作者、arXiv 連結、授權、致謝、BibTeX、主要執行指令 | 理科 | Code Release C.1–C.4 | 聲明與專利（資料與程式碼可用性） | 放進 `paper-promotion` 的程式釋出 README 骨架（`templates/paper-promotion.md`） | 已做（2026-12-18） |
| WG19 | ☆ | 發表後推廣：程式與模型釋出、社群長串文、專案網站或部落格、5 分鐘講解影片、主動爭取演講 | 共用 | Dissemination D.1–D.6 | 新增「發表與推廣」列（缺口） | 新增 `paper-promotion`：產出草稿由作者審後自行發布；Boya 不代發 | 已做（2026-12-18） |

文科說明：這份規範以 ML 會議論文為對象，沒有談訪談、質性資料、政策或思辨研究。文科能直接用的集中在 WG1（未附來源的共識宣稱，文科最常見）與共用類的 WG2–WG4、WG9、WG10、WG15。

## 實跑紀錄（2026-12-18）

- WG12 `check_source_release.py`：離線測試用自製專案覆蓋全部檢查項。另從 arXiv 下載 6 篇論文的公開原始檔實跑（ConvNeXt、Wanda、DyT、Cambrian-1、MoCo 與 2403.08632）：首輪把表格裡標示升降的上色巨集（DyT 的 `\better`、MoCo 的 `\hl`）誤判成作者批註，把 arXiv 自己的 `00README.json`、字型檔、模板載入的標誌與用 `overpic` 載入的 4 張圖當成沒用到，把 `%%%%` 分隔線算成註解；修正後 6 篇都沒有「必改」，剩下的註解、編譯產物（`main.fls`）與沒用到的 `Makefile` 都屬實。這 6 篇都已清理過，「必改」各項只有自製測試覆蓋，還沒在真實未清理稿上抓到過。

## 不借項目

| 項目 | 不借理由（必須指到第 2 節第 5 點的哪一條） |
|---|---|
| 照搬規範原文（英文或中文版） | 違反誠信與產品邊界：版權風險。倉庫無授權檔，原文不能以 MIT 再授權；只借思路、改寫、具名致謝 |

## 需維護者決定

2026-12-18 維護者決定：下列兩項都借，照「借的話怎麼改」的條件做。

| 項目 | 碰到哪一條 | 借的話怎麼改才守得住 | 決定 |
|---|---|---|---|
| WG19 發表後推廣 | 不違反原則，但能力地圖沒有這一階段，屬新增範圍 | 只產草稿（長串文、部落格、講稿大綱），內容只取自已定稿論文，發布一律由作者自己做；不串成「一句話自動發表與推廣」 | 同意新增，已做：`paper-promotion` |
| 實驗室偏好條目（相關工作放結論前、參考文獻 60 條以上、正文剛好 9 頁、全文少用破折號、指定引用顏色、單一 main.tex） | 不違反原則；風險是寫成通用硬規會誤傷文科與期刊稿 | 做成可選「ML 會議風格包」，由作者指定才套用；預設只給建議，不判失敗 | 同意，已做：`knowledge/ml-conference-style.md`、`latex_lint.py --style ml-conference`、`apply_style(pack="ml-conference")` |
