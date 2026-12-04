# nature-skills

- 來源：https://github.com/Yuan1z0825/nature-skills
- 查看日期與版本：2026-12-04，提交 `6a259d6`（2026-12-04）
- 授權：Apache-2.0；其中 `nature-experiment-log`、`nature-literature-pipeline`、`nature-paper2word`、`nature-proposal-writer`、`nature-rockmech` 在 `SKILL.md` 另標 MIT。照搬時依 Apache-2.0 保留授權與 NOTICE。
- 對方定位：24 個 skill，主打 Nature 等自然科學論文的學術表達與科研繪圖，另有讀論文、引用、資料可用性、統計、審稿、回覆、轉檔、專利與一個社會科學寫作 skill。
- 讀過的部分：24 個 `SKILL.md` 的說明與參考料清單；`nature-figure`、`nature-writing`、`nature-reviewer`、`nature-response`、`nature-downloader`、`nature-literature-pipeline` 的主檔與部分 `references/`、`scripts/`。README 前段的充值與商業推廣內容與借鑑無關。
- 上次評估（2026-06-18）：只借「對標目標刊」思路，寫明「全部降配貼合文組定位」，理科表達與繪圖未借。本次重評。

## 可借項目

| 編號 | 優先 | 項目 | 類別 | 對方位置 | 對到能力地圖 | 建議做法 | 狀態 |
|---|---|---|---|---|---|---|---|
| NS1 | ★ | 科研繪圖：Python／R 雙後端、多面板證據架構、圖例慣例、範本庫；碰撞、對齊、PDF 文字、SVG 示意圖等自動檢查腳本 | 共用（理科最急） | `skills/nature-figure/`（`references/`、`scripts/audit_*.py`、`validate_figure.py`） | 圖表 | 與 CCFA B6、B29 合併成一個畫圖 skill；檢查腳本優先借 | 已做（Draft）：規則、檢查清單與 audit_figure.py；面板對齊與雙後端範本待做 |
| NS2 | ★ | 審稿回覆：逐點回覆、返修信、標記修改稿；回覆包一致性檢查腳本；cover letter 與回覆 LaTeX 模板 | 共用 | `skills/nature-response/`（`scripts/check_package_consistency.py`、`templates/`） | 審稿回覆 | 與 CCFA B5 合併成審稿回覆 skill | 部分已做（Draft）：回覆與紀錄；一致性腳本與 LaTeX 模板待做 |
| NS3 | ★ | 統計報告審查：實驗單位、重複、不確定性、檢定、圖中統計 | 共用 | `skills/nature-statistics/` | 自我審查、結果判讀 | 強化 `experiment-analysis` 與 `manuscript-review` | 已做（Draft） |
| NS4 | ★ | 模擬審稿：顯著性、有效性、主要／次要問題；技術問題分類、鑑識式一致性檢查、領域審查關卡 | 共用 | `skills/nature-reviewer/`（`technical-concern-taxonomy.md`、`forensic-consistency-audit.md`） | 自我審查 | 強化 `manuscript-review`；一致性檢查與 CCFA B18 合併 | 已做（Draft） |
| NS5 | ☆ | 學術寫作：論文架構、各節寫法、首次投稿材料；20 篇開放取用 CS／AI 論文整理出的段落走法（只取結構，不抄句子） | 理科 | `skills/nature-writing/references/`（`article-architecture.md`、`nat-comms-2025-corpus.md`、`submission-package.md`） | 大綱、寫作與潤稿 | 強化 `paper-outline` 與 `academic-revision`；與 RP1–RP3 合併 | 部分已做（Draft）：論文架構；CS 段落走法語料待 Q11 |
| NS6 | ☆ | 潤色：措辭庫、已發表文章句型、各節常見動作、LaTeX 排版修正 | 共用 | `skills/nature-polishing/references/` | 寫作與潤稿 | 強化 `academic-revision` | 部分已做（Draft）：英文套話；措辭庫與 LaTeX 排版修正待做 |
| NS7 | ☆ | 資料與程式碼可用性聲明、資料倉儲與 FAIR 中繼資料 | 共用（理科為主） | `skills/nature-data/` | 投稿對標 | 強化 `journal-fit`，或與 `ai-use-disclosure` 並列成聲明類工具 | 已做（Draft） |
| NS8 | ☆ | 單篇精讀：還原作者真正的出發點、分清承重設計與裝飾、用小數字例走一遍關鍵公式、檢查證據能撐多遠 | 共用 | `skills/nature-paper-xray/`、`skills/nature-paper-card/` | 讀文獻 | 強化 `literature-analysis`，加單篇精讀模式 | 已做（Draft） |
| NS9 | ☆ | 參考文獻逐欄多源交叉核對：作者、標題、年份、卷期、頁碼；卷年與 DOI 年衝突、作者順序異常 | 共用 | `skills/nature-ref-verifier/` | 找文獻 | 強化 `reference-check` | 已做（Draft） |
| NS10 | ☆ | Markdown 稿編成合乎期刊或學校規定的 Word：字型、公式、三線表、交叉引用、分節頁碼、CSL 書目 | 共用 | `skills/nature-paper2word/` | 格式 | 新增工具或強化 `citation-format`；文科中文期刊與學位論文同樣常用 | 已做（Draft） |
| NS11 |  | 合法取得全文：開放取用、出版社 API、使用者本人授權的機構登入 | 共用 | `skills/nature-downloader/` | 找文獻 | 強化 `literature-search`；只走對方列的合法來源 | 已做（Draft，規則） |
| NS12 |  | 實驗日誌：圖片、語音、文字整理成帶 YAML 的 Markdown | 理科 | `skills/nature-experiment-log/` | 結果判讀 | 強化 `experiment-analysis` 的紀錄卡 | 已做（Draft） |
| NS13 |  | 研究計畫與開題報告撰寫與審查 | 共用 | `skills/nature-proposal-writer/` | 磨題、研究設計 | 新增 skill 或強化 `research-design` | 已做（Draft） |
| NS14 |  | 論文轉組會簡報、圖片轉可編輯簡報 | 共用 | `skills/nature-paper2ppt/`、`skills/nature-image2ppt/` | 口試與揭露 | 強化 `thesis-defense-prep` | 部分已做（Draft）：組會簡報與重建流程；自動轉換工具未做 |
| NS15 |  | 論文中英對照閱讀、逐頁翻譯 | 共用 | `skills/nature-reader/`、`skills/nature-paper-trans/` | 讀文獻 | 強化 `literature-analysis` | 已做（Draft，規則） |
| NS16 |  | 論文轉中文發明專利草稿與技術交底書 | 理科 | `skills/nature-paper-to-patent/` | 新缺口：專利 | 新增 skill；先在能力地圖登記缺口 | 已做（Draft） |
| NS17 |  | 單一領域疊加層的做法（以岩石力學期刊為例） | 理科 | `skills/nature-rockmech/` | 投稿對標 | 作為「學科疊加層」的設計參考 | 已做（Draft，設計與骨架；尚無實際學科疊加層） |
| NS18 |  | 倉庫自檢腳本：README 鏡像、技能索引、中繼資料、工作流檢查 | 共用 | `scripts/validate-*.py` | 全程 | 強化 `scripts/check-skills.py` | 已做（Draft） |
| NS19 |  | 文獻追蹤管線：多來源搜尋、六面向評分、精讀、歸檔 | 共用 | `skills/nature-literature-pipeline/` | 追新論文 | 與 CCFA B7、FT1–FT4 合併；只借使用者叫到時的單次掃描，排程部分見不借 | 已做（Draft，單次掃描；排程不借） |

### 文科

`nature-social-science`（社會科學選題、文獻梳理、論證組織與學術表達）是文科可借來源：選題與論證工作表、提示語庫、狀態用語。對到 `research-question`、`theoretical-framework`、`paper-outline`，列為 NS20。另 NS10 Word 轉檔、NS13 開題報告對文科同樣常用。

| 編號 | 優先 | 項目 | 類別 | 對方位置 | 對到能力地圖 | 建議做法 | 狀態 |
|---|---|---|---|---|---|---|---|
| NS20 |  | 社會科學選題與論證工作表、學術表達 | 文科 | `skills/nature-social-science/references/` | 磨題、理論或方法定錨、大綱 | 與現有文科 skill 逐項比對後補強 | 已做（Draft） |

## 不借項目

| 項目 | 不借理由 |
|---|---|
| 文獻管線的每日排程與推送到飛書、Telegram | AGENTS.md 刻意的設計邊界：skill 不無人值守地排程 |

## 需維護者決定

無。
