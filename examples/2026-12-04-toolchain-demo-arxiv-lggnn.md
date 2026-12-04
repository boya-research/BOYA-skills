# 案例：用一篇公開論文實跑投稿前工具鏈

> 日期：2026-12-04｜工具：`claim-audit` 的 `consistency_scan.py`、`academic-revision` 的 `latex_lint.py`、`research-figure` 的 `audit_figure.py`（皆 Draft）
> 材料：Dehn Xu、Tim Katzke、Emmanuel Müller，〈Logic Gate Graph Neural Networks with Exact Count-Preserving Rules〉，arXiv:2612.02147（2026-12-01），授權 CC BY 4.0。使用 arXiv 公開的 LaTeX 原始檔與圖檔。

## 這個案例證明什麼、不證明什麼

- 證明：三支工具能在一份真實的 LNCS 格式 LaTeX 專案上跑完，輸出可讀的結果；實跑抓出一個誤報並已修正。
- 不證明：模型照 skill 審稿、潤稿或回源查核的品質；這次沒有呼叫任何模型，也沒有作者參與確認。
- 這是借鑑登記 B17「公開論文從頭跑到尾的展示」的工具部分；模型逐 skill 的全流程展示尚未做。
- 下列發現只是工具輸出，不代表原作者的論文有錯；是否修改由作者判斷。

## 指令與結果

### 1. 參考文獻與引用對應（`consistency_scan.py bibtex`）

```bash
python3 skills/claim-audit/scripts/consistency_scan.py bibtex src/references.bib --tex src/main.tex
```

- 40 筆書目；重複鍵、重複 DOI、重複標題、引用了卻沒有書目：皆 0。
- 1 筆缺必要欄位：`dwn` 缺 `author`。
- 5 筆在書目裡但正文沒有引用：`dtgnn`、`grohe`、`kcore`、`lilogic`、`warp`。BibTeX 預設不會印出未引用條目，所以這不一定是錯，只是值得作者看一眼。

### 2. LaTeX 排版提示（`latex_lint.py`）

```bash
python3 skills/academic-revision/scripts/latex_lint.py src/main.tex
```

- 1 項：`main.tex` 第 238 行表格標題裡 `from \cite{logix}`，建議改成 `from~\cite{logix}` 避免斷行。
- 沒有未跳脫的 %、未定義引用、重複標籤或殘留 TODO。

### 3. 圖檔檢查（`audit_figure.py`，以 LNCS 版心寬約 122 mm 為最終寬度、6 pt 為門檻）

```bash
python3 skills/research-figure/scripts/audit_figure.py src/figures/pipeline.pdf --final-width-mm 122
```

| 圖 | 稿中寬度 | 結果 |
|---|---|---|
| `pipeline.pdf` | `\textwidth` | 121 段文字小於 6 pt，最小約 3.9 pt；2 處貼近頁緣（請看一眼） |
| `runtime.pdf` | `\textwidth` | 86 段文字小於 6 pt，最小約 4.3 pt |
| `comparison.pdf` | 原始尺寸（約等於版心寬） | 97 段文字小於 6 pt，最小約 5.0 pt |

6 pt 是本工具的預設門檻，不是 LNCS 的規定；不同 venue 的要求以官方說明為準。

## 實跑抓到的工具問題（已修正）

第一次跑 `pipeline.pdf` 時，工具把數學式 $\hat{y}$ 的重音符號「ˆ」和字母「y」判成文字重疊。這是正常排版，不是問題。已修正為：單一的數學重音符號不參與重疊判斷，並把這個情況加進工具的自我測試。另外把「字太小」從每段文字各報一次，改成每頁彙總一次（數量、最小字級、例子），避免一張圖報出上百行。

## 沒有跑的

- `journal-fit` 的 `check_submission.py`：這篇論文的目標會議與當屆規定未知；規定檔只能填有官方來源的規則，所以沒有跑。
- `literature-search` 的 `venue_tiers.py`：分級資料需要使用者自行下載到本機，這次沒有下載。
- 任何需要模型的 skill（審稿、潤稿、回源查核）。
