"""範本 scatter_diagonal：逐格比較兩個量（散點加對角線，數出線下與線上各幾個）。

要表達的關係：同一批單位（事件、資料集、樣本）上，A 是否普遍比 B 小（或大）。
例：模擬到真實的距離（縱軸）對「拿別社群猜」的基線距離（橫軸），落在對角線下方＝模擬比基線更接近。
資料（一列一個單位）：x＝比較基準、y＝要評估的量；可選 group＝顏色（如條件、模型）、facet＝分面（如標註模型）。
範本會在每個分面數出 y<x 與 y>x 的個數並印在圖上與終端；相等的另計。
不適用：x 與 y 單位不同（對角線沒有意義）；要看兩變數相關改用散點加迴歸線。
圖說要寫：一點代表什麼單位、對角線意義、線下的計數與分母。
"""

from __future__ import annotations

import math

import _figkit as fk

TEMPLATE_ID = "scatter_diagonal"
# ── 依作者資料改這裡 ─────────────────────────────
COLUMNS = {"x": "baseline", "y": "simulated", "group": "condition", "facet": "labeler"}  # group／facet 不用就設 None
LABELS = {"x": "Other-community baseline distance", "y": "Distance to real own community",
          "below": "closer than baseline", "above": "farther"}
GROUP_ORDER: list[str] | None = None
FACET_ORDER: list[str] | None = None
# ───────────────────────────────────────────────


def main(argv=None) -> int:
    p = fk.parser(TEMPLATE_ID, __doc__.splitlines()[0], width_mm=170)
    args = p.parse_args(argv)
    required = [COLUMNS["x"], COLUMNS["y"]] + [COLUMNS[k] for k in ("group", "facet") if COLUMNS.get(k)]
    rows = fk.read_rows(fk.data_path(args, TEMPLATE_ID), required)
    pts = []
    for r in rows:
        x, y = fk.number(r[COLUMNS["x"]]), fk.number(r[COLUMNS["y"]])
        if x is None or y is None:
            continue
        pts.append((x, y, r[COLUMNS["group"]] if COLUMNS.get("group") else "",
                    r[COLUMNS["facet"]] if COLUMNS.get("facet") else ""))
    if len(pts) < len(rows):
        fk.warn(f"{len(rows) - len(pts)} 列缺 x 或 y，未畫入；圖說的分母要用實際畫入的 {len(pts)} 個。")
    groups = fk.ordered([p_[2] for p_ in pts], GROUP_ORDER)
    facets = fk.ordered([p_[3] for p_ in pts], FACET_ORDER)
    colors = fk.plot_style.method_colors(groups) if groups != [""] else {"": "#0072B2"}
    lo = min(min(p_[0], p_[1]) for p_ in pts)
    hi = max(max(p_[0], p_[1]) for p_ in pts)
    pad = (hi - lo) * 0.05 or 0.05
    lim = (lo - pad, hi + pad)

    plt = fk.setup()
    n = len(facets)
    ncols = min(n, 3)
    nrows = math.ceil(n / ncols)
    panel_w = args.width_mm / ncols
    fig = fk.figure(plt, args.width_mm, nrows * panel_w / args.width_mm * 1.02)
    axes = fig.subplots(nrows, ncols, squeeze=False, sharex=True, sharey=True)
    for k, facet in enumerate(facets):
        ax = axes[k // ncols][k % ncols]
        ax.fill_between(lim, lim, lim[0], color="#F2F2F2", linewidth=0, zorder=0)
        ax.plot(lim, lim, color="#777777", linewidth=0.6, linestyle="--", zorder=1)
        summary = []
        for g in groups:
            sub = [(x, y) for x, y, gg, ff in pts if gg == g and ff == facet]
            if not sub:
                continue
            ax.scatter([s[0] for s in sub], [s[1] for s in sub], s=7, color=colors[g], alpha=0.75,
                       edgecolors="white", linewidths=0.3, zorder=2, label=g if k == 0 and g else None)
            below = sum(1 for x, y in sub if y < x)
            above = sum(1 for x, y in sub if y > x)
            tie = len(sub) - below - above
            summary.append(f"{g + ': ' if g else ''}{below}/{len(sub)}")
            fk.warn(f"[{facet or '全部'}]{g or ''} 線下（{LABELS['below']}）{below}、線上 {above}、相等 {tie}，共 {len(sub)}。")
        ax.text(0.97, 0.04, f"{LABELS['below']}\n" + "\n".join(summary), transform=ax.transAxes,
                ha="right", va="bottom", fontsize=fk.SMALL_PT, color="#333333")
        ax.set_xlim(lim)
        ax.set_ylim(lim)
        ax.set_aspect("equal")
        if facet:
            ax.set_title(facet, fontsize=7, loc="left")
        if k // ncols == nrows - 1:
            ax.set_xlabel(LABELS["x"])
        if k % ncols == 0:
            ax.set_ylabel(LABELS["y"])
    for k in range(n, nrows * ncols):
        axes[k // ncols][k % ncols].set_visible(False)
    if groups != [""]:
        fig.legend(loc="outside upper left", ncol=min(len(groups), 6), handletextpad=0.2, columnspacing=0.8)
    fk.save(fig, args)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
