"""範本 scatter_regression：兩個連續變數的關係（散點、最小平方法直線與 95% 信賴帶，上方與右側附分布）。

要表達的關係：x 增加時 y 大致怎麼變、關係有多強、兩個變數各自怎麼分布。
資料（一列一個觀測）：x、y；可選 group＝分組上色（每組各配一條線）。
直線為普通最小平方法，帶為平均預測值的 95% 信賴帶；終端印出斜率、r 與 n。這是描述，不是因果，也不代替作者的迴歸模型。
不適用：關係明顯彎曲（直線誤導，改用平滑曲線或轉換）；點數上千（改用六角格或密度圖）。
圖說要寫：一點代表什麼、直線的方法、r 或 R²、n；有分組時說明各組 n。
"""

from __future__ import annotations

import math
from collections import defaultdict

import _figkit as fk

TEMPLATE_ID = "scatter_regression"
# ── 依作者資料改這裡 ─────────────────────────────
COLUMNS = {"x": "hours", "y": "score", "group": None}
LABELS = {"x": "Weekly study hours", "y": "Exam score"}
GROUP_ORDER: list[str] | None = None
MARGINALS = True
# ───────────────────────────────────────────────


def ols(pts):
    n = len(pts)
    mx = sum(x for x, _ in pts) / n
    my = sum(y for _, y in pts) / n
    sxx = sum((x - mx) ** 2 for x, _ in pts)
    syy = sum((y - my) ** 2 for _, y in pts)
    sxy = sum((x - mx) * (y - my) for x, y in pts)
    b = sxy / sxx
    a = my - b * mx
    r = sxy / math.sqrt(sxx * syy) if syy else float("nan")
    resid = sum((y - a - b * x) ** 2 for x, y in pts) / (n - 2)
    return a, b, r, mx, sxx, resid


def main(argv=None) -> int:
    p = fk.parser(TEMPLATE_ID, __doc__.splitlines()[0], width_mm=85)
    args = p.parse_args(argv)
    required = [COLUMNS["x"], COLUMNS["y"]] + ([COLUMNS["group"]] if COLUMNS["group"] else [])
    rows = fk.read_rows(fk.data_path(args, TEMPLATE_ID), required)
    data = defaultdict(list)
    for r in rows:
        x, y = fk.number(r[COLUMNS["x"]]), fk.number(r[COLUMNS["y"]])
        if x is not None and y is not None:
            data[r[COLUMNS["group"]] if COLUMNS["group"] else ""].append((x, y))
    groups = fk.ordered(list(data), GROUP_ORDER)
    colors = fk.plot_style.method_colors(groups) if groups != [""] else {"": "#0072B2"}
    n_all = sum(len(v) for v in data.values())
    if n_all > 2000:
        fk.warn(f"共 {n_all} 點，散點會糊成一片；考慮改用六角格或密度圖。")

    plt = fk.setup()
    fig = fk.figure(plt, args.width_mm, 0.85)
    if MARGINALS:
        gs = fig.add_gridspec(2, 2, width_ratios=[5, 1], height_ratios=[1, 5])
        ax = fig.add_subplot(gs[1, 0])
        axx = fig.add_subplot(gs[0, 0], sharex=ax)
        axy = fig.add_subplot(gs[1, 1], sharey=ax)
        for a in (axx, axy):
            a.axis("off")
    else:
        ax = fig.add_subplot()
    for g in groups:
        pts = data[g]
        c = colors[g]
        ax.scatter([x for x, _ in pts], [y for _, y in pts], s=6, color=c, alpha=0.7, linewidths=0,
                   label=fk.with_n(g, len(pts)) if g else None)
        if len(pts) >= 3:
            a, b, r, mx, sxx, s2 = ols(pts)
            x0, x1 = min(x for x, _ in pts), max(x for x, _ in pts)
            xs = [x0 + (x1 - x0) * k / 50 for k in range(51)]
            t = fk.T95[len(pts) - 3] if len(pts) - 2 <= len(fk.T95) else 1.96
            half = [t * math.sqrt(s2 * (1 / len(pts) + (x - mx) ** 2 / sxx)) for x in xs]
            ax.fill_between(xs, [a + b * x - h for x, h in zip(xs, half)], [a + b * x + h for x, h in zip(xs, half)],
                            color=fk.plot_style.lighten(c, 0.7), linewidth=0, zorder=1)
            ax.plot(xs, [a + b * x for x in xs], color=c, linewidth=1.2, zorder=2)
            fk.warn(f"{g or '全部'}：n={len(pts)}，斜率 {b:.4g}，截距 {a:.4g}，r={r:.3f}")
        if MARGINALS:
            axx.hist([x for x, _ in pts], bins=20, color=fk.plot_style.lighten(c, 0.4), alpha=0.7)
            axy.hist([y for _, y in pts], bins=20, orientation="horizontal", color=fk.plot_style.lighten(c, 0.4), alpha=0.7)
    ax.set_xlabel(LABELS["x"])
    ax.set_ylabel(LABELS["y"])
    if groups != [""]:
        ax.legend(loc="best", fontsize=fk.SMALL_PT)
    fk.save(fig, args)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
