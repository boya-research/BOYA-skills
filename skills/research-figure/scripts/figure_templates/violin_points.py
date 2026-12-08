"""範本 violin_points：點很多時的分布形狀比較（小提琴＋箱形＋原始點，疊在同一組座標）。

要表達的關係：各組分布的形狀（是否雙峰、偏態、長尾），不只看中位數。
資料（一列一個觀測）：group＝組別、value＝數值。
適用：每組至少約 30 個點。任一組少於 MIN_N 個點時範本拒畫小提琴，請改用 box_points。
圖說要寫：小提琴是核密度估計、頻寬規則（預設 Scott）、箱形定義、每組 n。
"""

from __future__ import annotations

import random
from collections import defaultdict

import _figkit as fk

TEMPLATE_ID = "violin_points"
# ── 依作者資料改這裡 ─────────────────────────────
COLUMNS = {"group": "group", "value": "value"}
LABELS = {"y": "Score", "x": None}
GROUP_ORDER: list[str] | None = None
MIN_N = 30
# ───────────────────────────────────────────────


def main(argv=None) -> int:
    p = fk.parser(TEMPLATE_ID, __doc__.splitlines()[0], width_mm=85)
    args = p.parse_args(argv)
    rows = fk.read_rows(fk.data_path(args, TEMPLATE_ID), list(COLUMNS.values()))
    data: dict[str, list[float]] = defaultdict(list)
    for r in rows:
        v = fk.number(r[COLUMNS["value"]])
        if v is not None:
            data[r[COLUMNS["group"]]].append(v)
    groups = fk.ordered(list(data), GROUP_ORDER)
    small = [g for g in groups if len(data[g]) < MIN_N]
    if small:
        raise SystemExit(f"這些組少於 {MIN_N} 個點：{', '.join(small)}。點少時小提琴的形狀不可靠，請改用 box_points。")
    colors = fk.plot_style.method_colors(groups)

    plt = fk.setup()
    fig = fk.figure(plt, args.width_mm, 0.6)
    ax = fig.add_subplot()
    parts = ax.violinplot([data[g] for g in groups], positions=range(len(groups)), widths=0.8,
                          showextrema=False, bw_method="scott")
    rnd = random.Random(0)
    for i, (body, g) in enumerate(zip(parts["bodies"], groups)):
        c = colors[g]
        body.set_facecolor(fk.plot_style.lighten(c, 0.7))
        body.set_edgecolor(c)
        body.set_linewidth(0.6)
        body.set_alpha(1)
        ax.boxplot([data[g]], positions=[i], widths=0.12, showfliers=False, patch_artist=True,
                   boxprops=dict(facecolor="white", edgecolor=c, linewidth=0.7),
                   medianprops=dict(color=c, linewidth=1.2), whiskerprops=dict(color=c, linewidth=0.7),
                   capprops=dict(linewidth=0))
        xs = [i + 0.22 + rnd.uniform(-0.05, 0.05) for _ in data[g]]
        ax.scatter(xs, data[g], s=2.5, color=c, alpha=0.6, linewidths=0, zorder=3)
    ax.set_xticks(range(len(groups)), [f"{g}\n(n={len(data[g])})" for g in groups])
    ax.set_ylabel(LABELS["y"])
    if LABELS["x"]:
        ax.set_xlabel(LABELS["x"])
    fk.save(fig, args)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
