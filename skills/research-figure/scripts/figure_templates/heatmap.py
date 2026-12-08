"""範本 heatmap：兩個因子的共同作用（熱圖，格內標數值）。

要表達的關係：兩個控制量（如學習率×權重衰減、地區×年份）各組合下的數值高低。
資料（一列一格）：row＝列因子、col＝欄因子、value＝數值。同一格出現多列時取平均並提醒。
色階：單向數值（分數、次數）用循序色階；有意義的中心點兩側（差值、相關係數）才用 --scale diverging。
不適用：要看精確差距時，格子多於約 12×12 就改用點圖或表格。
圖說要寫：色階代表什麼、空白格（灰色）是沒資料、若有排序說明排序依據。
"""

from __future__ import annotations

import math
import statistics
from collections import defaultdict

import _figkit as fk

TEMPLATE_ID = "heatmap"
# ── 依作者資料改這裡 ─────────────────────────────
COLUMNS = {"row": "lr", "col": "weight_decay", "value": "score"}
LABELS = {"row": "Learning rate", "col": "Weight decay", "value": "Accuracy (%)"}
ROW_ORDER: list[str] | None = None
COL_ORDER: list[str] | None = None
VALUE_FORMAT = "{:.1f}"
# ───────────────────────────────────────────────


def main(argv=None) -> int:
    p = fk.parser(TEMPLATE_ID, __doc__.splitlines()[0], width_mm=85)
    p.add_argument("--scale", choices=["sequential", "diverging"], default="sequential")
    p.add_argument("--center", type=float, default=0.0, help="發散色階的中心值")
    p.add_argument("--order", choices=["given", "mean"], default="given", help="mean＝列與欄依平均由高到低排")
    p.add_argument("--no-annotate", action="store_true")
    args = p.parse_args(argv)
    rows = fk.read_rows(fk.data_path(args, TEMPLATE_ID), list(COLUMNS.values()))
    cells: dict[tuple[str, str], list[float]] = defaultdict(list)
    for r in rows:
        v = fk.number(r[COLUMNS["value"]])
        if v is not None:
            cells[(r[COLUMNS["row"]], r[COLUMNS["col"]])].append(v)
    if any(len(v) > 1 for v in cells.values()):
        fk.warn("有格子出現多列，已取平均；圖說要寫明，或先確認是否該分開畫。")
    rlab = fk.ordered([k[0] for k in cells], ROW_ORDER)
    clab = fk.ordered([k[1] for k in cells], COL_ORDER)
    grid = [[statistics.fmean(cells[(r, c)]) if (r, c) in cells else math.nan for c in clab] for r in rlab]
    if args.order == "mean":
        rmean = {r: statistics.fmean([x for x in row if not math.isnan(x)]) for r, row in zip(rlab, grid)}
        cmean = {c: statistics.fmean([grid[i][j] for i in range(len(rlab)) if not math.isnan(grid[i][j])])
                 for j, c in enumerate(clab)}
        rlab2, clab2 = sorted(rlab, key=rmean.get, reverse=True), sorted(clab, key=cmean.get, reverse=True)
        grid = [[grid[rlab.index(r)][clab.index(c)] for c in clab2] for r in rlab2]
        rlab, clab = rlab2, clab2
        fk.warn("列與欄已依平均排序；圖說要寫明。")

    flat = sorted(x for row in grid for x in row if not math.isnan(x))
    q1, q3 = flat[len(flat) // 4], flat[(3 * len(flat)) // 4]
    if flat[-1] > q3 + 3 * (q3 - q1) or flat[0] < q1 - 3 * (q3 - q1):
        fk.warn("有極端值，可能把其他格的顏色壓成一片；請先查這些值，再決定是否另行標示。不要直接刪除。")

    plt = fk.setup()
    from matplotlib.colors import LinearSegmentedColormap, TwoSlopeNorm

    ps = fk.plot_style
    if args.scale == "diverging":
        if flat[0] >= args.center or flat[-1] <= args.center:
            fk.warn(f"資料全在中心值 {args.center:g} 的同一側，發散色階會誤導；建議改用 sequential。")
        cmap = LinearSegmentedColormap.from_list("boya_div", ps.diverging_colors(7))
        span = max(abs(flat[0] - args.center), abs(flat[-1] - args.center))
        norm = TwoSlopeNorm(vcenter=args.center, vmin=args.center - span, vmax=args.center + span)
    else:
        cmap = LinearSegmentedColormap.from_list("boya_seq", [ps.lighten("#0072B2", 0.93), "#0072B2", "#00304D"])
        norm = None
    cmap.set_bad("#E6E6E6")

    fig = fk.figure(plt, args.width_mm, 0.8)
    ax = fig.add_subplot()
    im = ax.imshow(grid, cmap=cmap, norm=norm, aspect="auto")
    ax.set_xticks(range(len(clab)), clab)
    ax.set_yticks(range(len(rlab)), rlab)
    ax.set_xlabel(LABELS["col"])
    ax.set_ylabel(LABELS["row"])
    ax.spines[:].set_visible(False)
    ax.tick_params(length=0)
    if not args.no_annotate:
        for i, row in enumerate(grid):
            for j, x in enumerate(row):
                if math.isnan(x):
                    continue
                ax.text(j, i, VALUE_FORMAT.format(x), ha="center", va="center", fontsize=fk.SMALL_PT,
                        color=fk.text_color(im.cmap(im.norm(x))))
    bar = fig.colorbar(im, ax=ax, shrink=0.85, pad=0.02)
    bar.set_label(LABELS["value"])
    bar.outline.set_visible(False)
    fk.save(fig, args)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
