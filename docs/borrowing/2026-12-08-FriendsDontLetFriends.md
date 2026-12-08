# FriendsDontLetFriends

- 來源：https://github.com/cxli233/FriendsDontLetFriends
- 查看日期與版本：2026-12-08，提交 `ccaafed`（2025-09-03）
- 授權：MIT（Copyright Chenxin Li）
- 對方定位：用成對的「壞圖／好圖」說明科研論文常見的作圖錯誤與替代畫法，附 R 程式。
- 讀過的部分：`README.md` 全部章節的標題與每節開頭說明。`Scripts/` 的 R 程式沒有讀，Boya 範本也沒有使用。
- 這次的目的：替 `research-figure` 建範本庫前，先找可合法參考的開放範本來源；本檔同時記下同批篩選過的其他來源。

## 可借項目

| 編號 | 優先 | 項目 | 類別 | 對方位置 | 對到能力地圖 | 建議做法 | 狀態 |
|---|---|---|---|---|---|---|---|
| FD1 | ★ | 平均差不要只畫長條；小樣本不畫小提琴、不用直方圖；雙峰資料不能只看箱形，要畫出原始點 | 共用 | README 第 1、2 節與兩個附加節 | 圖表 | 寫進 `references/chart-selection.md`；範本 `box_points`、`violin_points` 疊原始點，`violin_points` 每組少於 30 點時拒畫 | 已做（Draft） |
| FD2 | ★ | 單向資料不用發散色階；熱圖要考慮重排行列、先查極端值；不用紅綠或彩虹色階 | 共用 | README 第 3、5、6、12 節 | 圖表 | 範本 `heatmap`：預設循序色階、資料全在中心一側時警告、`--order mean` 重排、極端值提醒 | 已做（Draft） |
| FD3 | ☆ | 少用圓餅圖與同心環；堆疊長條要依主要類別排序；不把平均差混進堆疊圖 | 共用 | README 第 10、11、13、14 節 | 圖表 | 範本 `stacked_share` 依指定類別排序；寫進選圖表 | 已做（Draft） |
| FD4 | ☆ | 多因子實驗不要畫成一大片長條（bar plot meadow），改用分面或點圖 | 理科 | README 第 4 節 | 圖表 | `dot_ci` 已是點圖；多因子分面範本待做 | 待做 |
| FD5 | ☆ | 各因子水準的數值範圍差很多時，分面要各自的縱軸或先標準化，並寫清楚 | 共用 | README 第 7 節 | 圖表 | 寫進 `references/figure-qa.md` 版面檢查 | 待做 |
| FD6 | ☆ | 網路圖要試不同排版再選 | 文科 | README 第 8 節 | 圖表（缺口：網路圖） | 範本 `network`：固定種子、提醒試兩三種排版交作者挑 | 已做（Draft） |
| FD7 | ☆ | 以位置表示的圖（點）可以截斷縱軸，以長度表示的圖（長條）不可以截斷 | 共用 | README 第 9 節 | 圖表 | 寫進 `references/figure-qa.md` | 待做 |

### 三類小結

- 共用：FD1–FD3、FD5、FD7，幾乎全部是通用作圖原則。
- 理科：FD4，多因子實驗的分面。
- 文科：FD6 網路圖排版，可用在社會網絡分析與概念關係圖。對方例子以生物實驗為主，文科讀者用到的是同一套原則（問卷、編碼資料的長條與堆疊圖也適用 FD1、FD3）。

## 不借項目

| 項目 | 不借理由（必須指到第 2 節第 5 點的哪一條） |
|---|---|
| 無 | 對方為 MIT 授權、內容都是作圖原則，沒有碰到誠信或設計邊界的部分 |

## 同批篩選的其他範本來源（只查授權與定位，未逐檔評估）

以 GitHub API 查 2026-12-08 的授權欄位與 LICENSE 檔：

| 來源 | 授權 | 能否放進 Boya（MIT 公開倉庫） | 這次怎麼處理 |
|---|---|---|---|
| holtzy/The-Python-Graph-Gallery | 0BSD | 可以，幾乎無限制 | 未使用；之後補地圖、網路圖範本時優先參考 |
| mwaskom/seaborn | BSD-3-Clause | 可以，需保留版權聲明 | 未使用；範本刻意不依賴 seaborn，只用 matplotlib |
| garrettj403/SciencePlots | MIT | 可以，需保留版權聲明 | 未使用；Boya 已有 `plot_style.py` |
| matplotlib/matplotlib（官方範例庫） | Matplotlib License（BSD 相容） | 可以，需保留聲明 | 只用公開 API，未複製範例 |
| rougier/scientific-visualization-book | 程式 BSD 類授權；書本文字 CC BY-NC-SA 4.0 | 程式可以、文字不行（非商業且需同授權） | 未使用 |
| jbmouret/matplotlib_for_papers | CC BY-NC-SA 4.0 | 不行：非商業且需同授權，與 MIT 衝突 | 不使用 |
| clauswilke/dataviz | CC BY-NC-ND 3.0 | 不行：禁止衍生作品 | 不使用 |
| yjz211/vivid-illustration-skill | 個人非商業、禁止衍生作品 | 不行 | 見 `2026-12-08-vivid-illustration-skill.md`，只借方法 |

## 需維護者決定

| 項目 | 碰到哪一條 | 借的話怎麼改才守得住 |
|---|---|---|
| 無 | — | — |
