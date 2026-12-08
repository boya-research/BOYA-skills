"""範本 dumbbell：每個類別上兩個值的對照（啞鈴圖）。

要表達的關係：同一組類別在兩個來源或兩個時點的值差多少，例如真實與模擬的話題比例、
匹配前後的標準化平均差、兩年之間的指標。
資料（一列一個類別在一個序列的值）：category＝類別、series＝序列（剛好兩個）、value＝數值；
可選 facet＝分面（如事件、社群）。缺一邊的類別會被排除並列出。
不適用：序列超過兩個（改用 dot_ci 或 heatmap）；要看同一批個體的配對變化改用 paired_slope。
圖說要寫：兩個序列各是什麼、數值定義（比例的分母）、排序依據。
"""

from __future__ import annotations

import math
from collections import defaultdict

import _figkit as fk

TEMPLATE_ID = "dumbbell"
# ── 依作者資料改這裡 ─────────────────────────────
COLUMNS = {"category": "dimension", "series": "source", "value": "share", "facet": "community"}  # facet 不用設 None
SERIES_ORDER: list[str] | None = ["Real", "Simulated"]
FACET_ORDER: list[str] | None = None
LABELS = {"x": "Share of relevant replies (%)"}
SORT = "first"            # first＝依第一個序列排序；diff＝依差距排序；given＝照資料順序
REFERENCE_LINES: list[float] = []     # 例如匹配平衡圖用 [-0.1, 0.1]
# ───────────────────────────────────────────────


def main(argv=None) -> int:
    p = fk.parser(TEMPLATE_ID, __doc__.splitlines()[0], width_mm=170)
    args = p.parse_args(argv)
    required = [COLUMNS[k] for k in ("category", "series", "value")] + ([COLUMNS["facet"]] if COLUMNS.get("facet") else [])
    rows = fk.read_rows(fk.data_path(args, TEMPLATE_ID), required)
    data: dict[str, dict[str, dict[str, float]]] = defaultdict(lambda: defaultdict(dict))
    for r in rows:
        v = fk.number(r[COLUMNS["value"]])
        if v is not None:
            facet = r[COLUMNS["facet"]] if COLUMNS.get("facet") else ""
            data[facet][r[COLUMNS["category"]]][r[COLUMNS["series"]]] = v
    series = fk.ordered([s for f in data.values() for c in f.values() for s in c], SERIES_ORDER)
    if len(series) != 2:
        raise SystemExit(f"需要剛好兩個序列，現在有：{', '.join(series)}。")
    a, b = series
    facets = fk.ordered(list(data), FACET_ORDER)
    colors = {a: "#7F7F7F", b: "#0072B2"}

    plt = fk.setup()
    n = len(facets)
    ncols = min(n, 3)
    nrows = math.ceil(n / ncols)
    max_cats = max(len(data[f]) for f in facets)
    fig = fk.figure(plt, args.width_mm, nrows * (0.05 * max_cats + 0.12) / ncols * 1.6)
    axes = fig.subplots(nrows, ncols, squeeze=False, sharex=True)
    for k, facet in enumerate(facets):
        ax = axes[k // ncols][k % ncols]
        cats = {c: d for c, d in data[facet].items() if a in d and b in d}
        dropped = sorted(set(data[facet]) - set(cats))
        if dropped:
            fk.warn(f"[{facet or '全部'}] 缺一邊的類別已排除：{', '.join(dropped)}")
        order = list(cats)
        if SORT == "first":
            order.sort(key=lambda c: cats[c][a])
        elif SORT == "diff":
            order.sort(key=lambda c: cats[c][b] - cats[c][a])
        for y, c in enumerate(order):
            ax.plot([cats[c][a], cats[c][b]], [y, y], color="#C8C8C8", linewidth=1.6, zorder=1, solid_capstyle="round")
            for s in series:
                ax.scatter([cats[c][s]], [y], s=14, color=colors[s], edgecolors="white", linewidths=0.4, zorder=2,
                           label=s if (k == 0 and y == 0) else None)
        for ref in REFERENCE_LINES:
            ax.axvline(ref, color="#999999", linewidth=0.5, linestyle="--")
        ax.set_yticks(range(len(order)), order)
        ax.spines["left"].set_visible(False)
        ax.tick_params(axis="y", length=0)
        ax.grid(axis="x", color="#EEEEEE", linewidth=0.5)
        ax.set_axisbelow(True)
        if facet:
            ax.set_title(facet, fontsize=7, loc="left")
        if k // ncols == nrows - 1:
            ax.set_xlabel(LABELS["x"])
    for k in range(n, nrows * ncols):
        axes[k // ncols][k % ncols].set_visible(False)
    fig.legend(loc="outside upper left", ncol=2, handletextpad=0.2)
    fk.save(fig, args)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
