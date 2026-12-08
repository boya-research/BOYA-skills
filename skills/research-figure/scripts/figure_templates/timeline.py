"""範本 timeline：事件時間軸（政策、新聞、田野、歷史事件的先後）。

要表達的關係：一串事件依時間怎麼排列、屬於哪一類、彼此間隔多久。
資料（一列一件事）：date＝日期（YYYY-MM-DD）、label＝簡短描述、category＝類別（可選）；
可選 end＝結束日期，有的話畫成一段區間。
每件事都要有來源；範本只畫圖，來源寫進圖說或附表。
不適用：事件超過約 25 件（改用表格，或只畫關鍵事件）。
圖說要寫：事件選取標準、日期來源、類別定義。
"""

from __future__ import annotations

import datetime as dt

import _figkit as fk

TEMPLATE_ID = "timeline"
# ── 依作者資料改這裡 ─────────────────────────────
COLUMNS = {"date": "date", "label": "label", "category": "category", "end": "end"}   # category／end 不用設 None
CATEGORY_ORDER: list[str] | None = None
MAX_EVENTS = 25
# ───────────────────────────────────────────────


def main(argv=None) -> int:
    p = fk.parser(TEMPLATE_ID, __doc__.splitlines()[0], width_mm=170)
    args = p.parse_args(argv)
    required = [COLUMNS["date"], COLUMNS["label"]] + [COLUMNS[k] for k in ("category", "end") if COLUMNS[k]]
    rows = fk.read_rows(fk.data_path(args, TEMPLATE_ID), required)
    items = []
    for r in rows:
        try:
            start = dt.date.fromisoformat(r[COLUMNS["date"]])
            end = dt.date.fromisoformat(r[COLUMNS["end"]]) if COLUMNS["end"] and r[COLUMNS["end"]] else None
        except ValueError:
            raise SystemExit(f"日期格式要是 YYYY-MM-DD：{r[COLUMNS['date']]!r}") from None
        items.append((start, end, r[COLUMNS["label"]], r[COLUMNS["category"]] if COLUMNS["category"] else ""))
    if len(items) > MAX_EVENTS:
        raise SystemExit(f"事件有 {len(items)} 件，超過 {MAX_EVENTS}；請只留關鍵事件，其餘放附表。")
    items.sort()
    cats = fk.ordered([i[3] for i in items], CATEGORY_ORDER)
    colors = fk.plot_style.method_colors(cats) if cats != [""] else {"": "#0072B2"}

    plt = fk.setup()
    fig = fk.figure(plt, args.width_mm, 0.38)
    ax = fig.add_subplot()
    levels = [1.0, -1.0, 2.0, -2.0, 0.5, -0.5]   # 標籤上下交錯，避免重疊
    for k, (start, end, label, cat) in enumerate(items):
        y = levels[k % len(levels)]
        c = colors[cat]
        ax.plot([start, start], [0, y], color="#BBBBBB", linewidth=0.5, zorder=1)
        if end:
            ax.plot([start, end], [0, 0], color=c, linewidth=4, alpha=0.5, solid_capstyle="butt", zorder=2)
        ax.scatter([start], [0], s=14, color=c, edgecolors="white", linewidths=0.5, zorder=3,
                   label=cat if cat and cat not in ax.get_legend_handles_labels()[1] else None)
        ax.annotate(f"{start:%Y-%m-%d}\n{label}", xy=(start, y), xytext=(0, 2 if y > 0 else -2),
                    textcoords="offset points", ha="center", va="bottom" if y > 0 else "top",
                    fontsize=fk.SMALL_PT, color="#222222")
    ax.axhline(0, color="#555555", linewidth=0.8, zorder=0)
    ax.set_ylim(-3, 3)
    ax.axis("off")   # 日期已寫在每個標籤上，不另畫時間軸刻度
    if cats != [""]:
        ax.legend(loc="lower left", ncol=len(cats), frameon=False)
    fk.warn("每件事的來源請寫進圖說或附表。標籤若重疊，改短描述或調整 levels。")
    fk.save(fig, args)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
