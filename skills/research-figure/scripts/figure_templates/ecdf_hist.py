"""範本 ecdf_hist：單一變數的分布（預設為累積分布 ECDF，可切換直方圖）。

要表達的關係：數值怎麼分布、各組分布在哪裡分開，例如「80% 的樣本低於多少」。
資料（一列一個觀測）：value＝數值；可選 group＝分組。
ECDF 不用選分箱，每個點都畫出來，樣本少也穩定；直方圖的形狀會隨分箱數改變，樣本少於約 50 時範本會提醒改用 ECDF。
不適用：要比較的是平均差異（改用 dot_ci 或 box_points）。
圖說要寫：縱軸意義（累積比例或次數）、直方圖的分箱數、各組 n。
"""

from __future__ import annotations

from collections import defaultdict

import _figkit as fk

TEMPLATE_ID = "ecdf_hist"
# ── 依作者資料改這裡 ─────────────────────────────
COLUMNS = {"value": "response_time", "group": "group"}     # group 不用設 None
LABELS = {"x": "Response time (s)"}
GROUP_ORDER: list[str] | None = None
LOG_X = False
# ───────────────────────────────────────────────


def main(argv=None) -> int:
    p = fk.parser(TEMPLATE_ID, __doc__.splitlines()[0], width_mm=85)
    p.add_argument("--kind", choices=["ecdf", "hist"], default="ecdf")
    p.add_argument("--bins", type=int, default=30)
    args = p.parse_args(argv)
    required = [COLUMNS["value"]] + ([COLUMNS["group"]] if COLUMNS["group"] else [])
    rows = fk.read_rows(fk.data_path(args, TEMPLATE_ID), required)
    data = defaultdict(list)
    for r in rows:
        v = fk.number(r[COLUMNS["value"]])
        if v is not None:
            data[r[COLUMNS["group"]] if COLUMNS["group"] else ""].append(v)
    groups = fk.ordered(list(data), GROUP_ORDER)
    colors = fk.plot_style.method_colors(groups) if groups != [""] else {"": "#0072B2"}
    if args.kind == "hist" and min(len(v) for v in data.values()) < 50:
        fk.warn("有組別少於 50 個點，直方圖形狀會隨分箱改變；建議用預設的 ECDF。")

    plt = fk.setup()
    fig = fk.figure(plt, args.width_mm, 0.62)
    ax = fig.add_subplot()
    for g in groups:
        vals = sorted(data[g])
        c = colors[g]
        label = fk.with_n(g, len(vals)) if g else None
        if args.kind == "ecdf":
            n = len(vals)
            ax.step([vals[0]] + vals, [0] + [(i + 1) / n for i in range(n)], where="post", color=c, linewidth=1.2,
                    label=label)
        else:
            ax.hist(vals, bins=args.bins, histtype="stepfilled", color=fk.plot_style.lighten(c, 0.6), edgecolor=c,
                    linewidth=0.8, alpha=0.6, label=label)
    if LOG_X:
        ax.set_xscale("log")
        fk.plain_log_axis(ax.xaxis)
    ax.set_xlabel(LABELS["x"])
    ax.set_ylabel("Cumulative proportion" if args.kind == "ecdf" else "Count")
    if args.kind == "ecdf":
        ax.set_ylim(0, 1.01)
        ax.grid(axis="y", color="#EEEEEE", linewidth=0.5)
    if groups != [""]:
        ax.legend(loc="lower right" if args.kind == "ecdf" else "upper right")
    fk.save(fig, args)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
