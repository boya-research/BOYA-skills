# 圖表範本庫（Draft）

Boya 原創的 36 個繪圖範本（MIT）。每個範本是一支可以直接跑的 Python 程式，開頭有一段「依作者資料改這裡」，接作者的真實 CSV 就能出圖。只需要 `matplotlib`（`pip install matplotlib`）；不用 pandas、seaborn。其中 8 個另有 R 版（`r/`，只需要 `ggplot2`），畫法與資料格式和 Python 版相同。

選圖規則在 [../../references/chart-selection.md](../../references/chart-selection.md)；範本只是把最常見的幾種畫法先做好，不取代選圖判斷。找不到合適的範本就照選圖規則自己寫，不硬套。

## 怎麼用

```bash
python3 templates.py search 前後測           # 依關係或關鍵詞找
python3 templates.py show paired_slope        # 看欄位、限制、預覽圖位置
python3 templates.py copy paired_slope --to <作者工作夾>/figures/
# 改 figures/paired_slope.py 開頭的 COLUMNS、LABELS，然後：
python figures/paired_slope.py --data data.csv --out figures/fig3.pdf --png
python3 ../audit_figure.py figures/fig3.pdf --final-width-mm 55
```

R 版：

```bash
python3 templates.py copy forest --to <作者工作夾>/figures/ --lang r
Rscript figures/forest.R --data estimates.csv --out figures/fig2.pdf
```

- `--demo` 用內附示範資料畫圖，圖上會蓋「示範資料・不可交付」，只能看版面。
- `--width-mm` 是最終版面寬度；範本直接以這個寬度作圖，字級就是印出來的字級。
- 範本會在終端列出「圖說請寫」的提醒（誤差定義、重複次數、分母），交付時寫進圖說。
- 資料撐不起的圖層範本不畫：單次執行不畫誤差棒或區間帶，點太少不畫小提琴，並說明原因。
- 估計值、區間、p 值這類統計結果（forest、event_study、effect_curve、null_distribution 的觀察值）由作者的分析程式算好再交給範本，範本不估計。範本自己算的只有描述性的量（ROC／AUC、KM 曲線、相關係數、校準、OLS 描述線），終端會印出數字供核對。
- 複製時不覆寫作者工作夾裡已有的同名檔。

## 範本一覽

| 範本 | 類別 | R 版 | 要表達的關係 | 預覽（示範資料） |
|---|---|---|---|---|
| `dot_ci` | 理科 | 有 | 幾個方法在幾個設定上的比較 | [previews/dot_ci.png](previews/dot_ci.png) |
| `line_band` | 理科 | — | 隨規模、時間或參數變化的趨勢 | [previews/line_band.png](previews/line_band.png) |
| `tradeoff_frontier` | 理科 | — | 資源與效果的取捨 | [previews/tradeoff_frontier.png](previews/tradeoff_frontier.png) |
| `ablation_delta` | 理科 | — | 拿掉各模組後與完整模型的差距 | [previews/ablation_delta.png](previews/ablation_delta.png) |
| `training_curves` | 理科 | — | 訓練是否收斂、是否過擬合、檢查點怎麼選 | [previews/training_curves.png](previews/training_curves.png) |
| `roc_pr` | 理科 | — | 二元分類在各門檻下的取捨 | [previews/roc_pr.png](previews/roc_pr.png) |
| `confusion_matrix` | 理科 | — | 哪些類別常被誤認成哪一類 | [previews/confusion_matrix.png](previews/confusion_matrix.png) |
| `calibration` | 理科 | — | 預測機率是否可靠 | [previews/calibration.png](previews/calibration.png) |
| `embedding_scatter` | 理科 | — | 類別在表示空間裡是否分得開 | [previews/embedding_scatter.png](previews/embedding_scatter.png) |
| `volcano` | 理科 | — | 大量特徵裡哪些變化又大又顯著 | [previews/volcano.png](previews/volcano.png) |
| `likert_diverging` | 文科 | 有 | 問卷各題偏同意還是偏不同意 | [previews/likert_diverging.png](previews/likert_diverging.png) |
| `ranked_dot` | 文科 | — | 類別出現次數或比例的排名 | [previews/ranked_dot.png](previews/ranked_dot.png) |
| `event_study` | 文科 | 有 | 干預前後各期效果（含前期趨勢檢查） | [previews/event_study.png](previews/event_study.png) |
| `effect_curve` | 文科 | — | 效果隨調節變數（或分位數、期數）怎麼變 | [previews/effect_curve.png](previews/effect_curve.png) |
| `timeline` | 文科 | — | 一串事件的先後與類別 | [previews/timeline.png](previews/timeline.png) |
| `choropleth` | 文科 | — | 數值在地理上的分布 | [previews/choropleth.png](previews/choropleth.png) |
| `network` | 文科 | — | 誰和誰相連、有哪些群聚 | [previews/network.png](previews/network.png) |
| `box_points` | 共用 | 有 | 幾組的分布比較，每組點數不多 | [previews/box_points.png](previews/box_points.png) |
| `violin_points` | 共用 | — | 點很多時的分布形狀比較（雙峰、偏態） | [previews/violin_points.png](previews/violin_points.png) |
| `paired_slope` | 共用 | 有 | 同一批對象在兩個以上條件下的變化 | [previews/paired_slope.png](previews/paired_slope.png) |
| `heatmap` | 共用 | — | 兩個因子的共同作用 | [previews/heatmap.png](previews/heatmap.png) |
| `stacked_share` | 共用 | — | 各組的組成比例 | [previews/stacked_share.png](previews/stacked_share.png) |
| `forest` | 共用 | 有 | 一排效果或差值各是多少、區間是否跨過參考值 | [previews/forest.png](previews/forest.png) |
| `scatter_diagonal` | 共用 | — | 同一批單位上 A 是否普遍比 B 小（或大） | [previews/scatter_diagonal.png](previews/scatter_diagonal.png) |
| `null_distribution` | 共用 | — | 觀察值在置換、安慰劑或隨機參照下有多極端 | [previews/null_distribution.png](previews/null_distribution.png) |
| `dumbbell` | 共用 | — | 同一組類別在兩個來源或時點的值差多少 | [previews/dumbbell.png](previews/dumbbell.png) |
| `trend_events` | 共用 | — | 幾組隨時間的變化，標出事件或干預 | [previews/trend_events.png](previews/trend_events.png) |
| `funnel` | 共用 | — | 各研究效果量是否對稱（小樣本效應） | [previews/funnel.png](previews/funnel.png) |
| `survival_km` | 共用 | — | 各組隨時間尚未發生事件的比例 | [previews/survival_km.png](previews/survival_km.png) |
| `tornado` | 共用 | — | 哪些參數對結論影響最大 | [previews/tornado.png](previews/tornado.png) |
| `scatter_regression` | 共用 | 有 | 兩個連續變數的關係 | [previews/scatter_regression.png](previews/scatter_regression.png) |
| `correlation_matrix` | 共用 | 有 | 一組變數兩兩相關 | [previews/correlation_matrix.png](previews/correlation_matrix.png) |
| `ecdf_hist` | 共用 | — | 單一變數怎麼分布 | [previews/ecdf_hist.png](previews/ecdf_hist.png) |
| `rank_change` | 共用 | — | 誰領先、誰的名次上升或下滑 | [previews/rank_change.png](previews/rank_change.png) |
| `waterfall` | 共用 | — | 總量變化由哪些步驟組成 | [previews/waterfall.png](previews/waterfall.png) |
| `sankey` | 共用 | — | 樣本從一個階段的類別流到下一階段 | [previews/sankey.png](previews/sankey.png) |

## 不收的圖型

- **三維長條、三維曲面、三維散點**：在紙本上讀不準數值，前面的會擋住後面的。有真實三維資料時，用 `heatmap` 或等值線畫俯視，再加剖面。
- **圓餅、環形、玫瑰、雷達**：角度與面積比長度難讀。組成比例用 `stacked_share`，多指標比較用 `dot_ci` 或 `heatmap`。
- **雙縱軸**：兩條線的相對位置取決於兩軸怎麼縮放，容易誤導。不同單位分面畫，或先標準化。

機器可讀的清單（欄位、需要條件、不適用情況）在 [catalog.json](catalog.json)。

## 維護

- 新增範本：寫 `<id>.py`（照現有範本的結構與 `TEMPLATE_ID`）、在 `demo/make_demo.py` 加示範資料、在 `catalog.json` 登記，跑 `python demo/make_demo.py` 與 `python render_previews.py`，再跑 `tests/test_figure_templates.py`。
- 示範資料全是固定種子的亂數，不得換成任何真實研究的數字，也不得從外部範本庫複製。
- 設計原則的出處：選圖與「不要這樣畫」的檢查借鑑 [FriendsDontLetFriends](https://github.com/cxli233/FriendsDontLetFriends)（Chenxin Li，MIT）的理念；範本程式、示範資料與預覽圖皆為 Boya 原創。登記見 `docs/borrowing/2026-12-08-FriendsDontLetFriends.md`。
