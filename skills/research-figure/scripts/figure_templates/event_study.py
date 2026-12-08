"""範本 event_study：事件研究圖（相對時間上的係數與區間）。

要表達的關係：干預（政策、事件）之前各期係數是否接近 0（前期趨勢），之後效果何時出現、持續多久。
資料（一列一期）：rel_time＝相對事件的期數（整數，事件當期為 0）、estimate、lower、upper；
可選 group＝不同設定或估計方法（並排錯開）。基準期（通常 −1）係數固定為 0、沒有區間，資料裡照實給 0 或留空。
係數與區間來自作者的迴歸結果；範本不估計。
不適用：沒有明確事件時點；各期樣本組成差很多卻沒說明。
圖說要寫：基準期、區間類型與標準誤聚類層級、控制變數、樣本期間。
"""

from __future__ import annotations

import _figkit as fk

TEMPLATE_ID = "event_study"
# ── 依作者資料改這裡 ─────────────────────────────
COLUMNS = {"time": "rel_time", "estimate": "estimate", "lower": "lower", "upper": "upper", "group": None}
LABELS = {"x": "Periods relative to the event", "y": "Estimated effect"}
BASE_PERIOD = -1
GROUP_ORDER: list[str] | None = None
# ───────────────────────────────────────────────


def main(argv=None) -> int:
    p = fk.parser(TEMPLATE_ID, __doc__.splitlines()[0], width_mm=85)
    args = p.parse_args(argv)
    required = [COLUMNS[k] for k in ("time", "estimate", "lower", "upper")] + ([COLUMNS["group"]] if COLUMNS["group"] else [])
    rows = fk.read_rows(fk.data_path(args, TEMPLATE_ID), required)
    series: dict[str, list[tuple[float, float, float | None, float | None]]] = {}
    for r in rows:
        t, est = fk.number(r[COLUMNS["time"]]), fk.number(r[COLUMNS["estimate"]])
        if t is None:
            continue
        if est is None:
            if t == BASE_PERIOD:
                est = 0.0
            else:
                fk.warn(f"第 {t:g} 期沒有估計值，略過。")
                continue
        lo, hi = fk.number(r[COLUMNS["lower"]]), fk.number(r[COLUMNS["upper"]])
        g = r[COLUMNS["group"]] if COLUMNS["group"] else ""
        series.setdefault(g, []).append((t, est, lo, hi))
    groups = fk.ordered(list(series), GROUP_ORDER)
    colors = fk.plot_style.method_colors(groups) if groups != [""] else {"": "#0072B2"}

    plt = fk.setup()
    fig = fk.figure(plt, args.width_mm, 0.6)
    ax = fig.add_subplot()
    ax.axhline(0, color="#555555", linewidth=0.6)
    ax.axvline(-0.5 if BASE_PERIOD == -1 else 0, color="#999999", linewidth=0.6, linestyle="--")
    dodge = 0.12 if len(groups) > 1 else 0
    for gi, g in enumerate(groups):
        pts = sorted(series[g])
        off = (gi - (len(groups) - 1) / 2) * dodge
        for t, est, lo, hi in pts:
            c = colors[g]
            if lo is not None and hi is not None:
                ax.plot([t + off, t + off], [lo, hi], color=c, linewidth=0.9)
            face = "white" if t == BASE_PERIOD else c
            ax.scatter([t + off], [est], s=12, color=face, edgecolors=c, linewidths=0.8, zorder=3)
        ax.plot([t + off for t, *_ in pts], [e for _, e, *_ in pts], color=fk.plot_style.lighten(colors[g], 0.5),
                linewidth=0.6, zorder=2, label=g or None)
    ax.set_xlabel(LABELS["x"])
    ax.set_ylabel(LABELS["y"])
    ax.xaxis.get_major_locator().set_params(integer=True)
    if groups != [""]:
        ax.legend(loc="upper left")
    fk.warn(f"空心點是基準期（{BASE_PERIOD}）。圖說請寫基準期、區間類型與標準誤聚類層級。")
    fk.save(fig, args)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
