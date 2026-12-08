"""範本 box_points：幾組的分布比較（箱形圖疊上每一個原始點）。

要表達的關係：各組的中位數與離散程度，以及每個觀測值實際落在哪裡。
資料（一列一個觀測）：group＝組別、value＝數值。
適用：每組約 5–50 個點。每組少於 5 個點時箱形沒有意義，範本會改成只畫點與中位數。
不適用：要比較平均差異並報告信賴區間時改用 dot_ci；點非常多（每組上百）時改用 violin_points。
圖說要寫：箱形的定義（中位數、四分位距、鬚為 1.5 倍四分位距內最遠點）、每組 n。
"""

from __future__ import annotations

import random
import statistics
from collections import defaultdict

import _figkit as fk

TEMPLATE_ID = "box_points"
# ── 依作者資料改這裡 ─────────────────────────────
COLUMNS = {"group": "group", "value": "value"}
LABELS = {"y": "Reaction time (ms)", "x": None}
GROUP_ORDER: list[str] | None = None
MIN_N_FOR_BOX = 5
LOG_Y = False                                   # 比值類（保留比）設 True
REFERENCE: tuple[float, str] | None = None      # 參考線，例如 (1.0, "no compression")
# ───────────────────────────────────────────────


def main(argv=None) -> int:
    p = fk.parser(TEMPLATE_ID, __doc__.splitlines()[0], width_mm=60)
    args = p.parse_args(argv)
    rows = fk.read_rows(fk.data_path(args, TEMPLATE_ID), list(COLUMNS.values()))
    data: dict[str, list[float]] = defaultdict(list)
    for r in rows:
        v = fk.number(r[COLUMNS["value"]])
        if v is not None:
            data[r[COLUMNS["group"]]].append(v)
    groups = fk.ordered(list(data), GROUP_ORDER)
    if max(len(v) for v in data.values()) > 100:
        fk.warn("有組別超過 100 個點；想看分布形狀可改用 violin_points。")
    colors = fk.plot_style.method_colors(groups)

    plt = fk.setup()
    fig = fk.figure(plt, args.width_mm, 0.9)
    ax = fig.add_subplot()
    rnd = random.Random(0)  # 抖動位置固定，重跑同一張圖
    for i, g in enumerate(groups):
        vals = data[g]
        c = colors[g]
        if len(vals) >= MIN_N_FOR_BOX:
            ax.boxplot([vals], positions=[i], widths=0.55, showfliers=False, patch_artist=True,
                       boxprops=dict(facecolor=fk.plot_style.lighten(c, 0.75), edgecolor=c, linewidth=0.8),
                       medianprops=dict(color=c, linewidth=1.4), whiskerprops=dict(color=c, linewidth=0.8),
                       capprops=dict(color=c, linewidth=0.8))
        else:
            fk.warn(f"「{g}」只有 {len(vals)} 個點，不畫箱形，只畫點與中位數。")
            med = statistics.median(vals)
            ax.plot([i - 0.25, i + 0.25], [med, med], color=c, linewidth=1.4)
        xs = [i + rnd.uniform(-0.16, 0.16) for _ in vals]
        many = len(vals) > 50   # 點多時縮小變淡，避免糊成一團
        ax.scatter(xs, vals, s=3 if many else 7, color=c, alpha=0.6 if many else 1, edgecolors="white",
                   linewidths=0 if many else 0.3, zorder=3)
    if REFERENCE:
        ax.axhline(REFERENCE[0], color="#777777", linewidth=0.6, linestyle="--", zorder=1)
        ax.annotate(REFERENCE[1], xy=(1.0, REFERENCE[0]), xycoords=("axes fraction", "data"), xytext=(2, 0),
                    textcoords="offset points", ha="left", va="center", fontsize=fk.SMALL_PT, color="#555555",
                    annotation_clip=False)  # 標在圖框右外側，不壓到資料
    if LOG_Y:
        if any(v <= 0 for g in groups for v in data[g]):
            raise SystemExit("對數軸只能畫正值。")
        ax.set_yscale("log")
        fk.plain_log_axis(ax.yaxis)
    ax.set_xticks(range(len(groups)), [f"{g}\n(n={len(data[g])})" for g in groups])
    ax.set_xlim(-0.6, len(groups) - 0.4)
    ax.set_ylabel(LABELS["y"])
    if LABELS["x"]:
        ax.set_xlabel(LABELS["x"])
    fk.save(fig, args)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
