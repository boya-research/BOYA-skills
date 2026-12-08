"""範本 line_band：隨規模、時間或參數變化的趨勢（折線加區間帶）。

要表達的關係：各方法隨橫軸（資料量、訓練步數、時間、參數值）怎麼變，差距在哪一段出現。
資料（一列一次重複）：group＝方法、x＝橫軸數值、value＝分數；同一 (group, x) 有多次重複才畫得出區間帶。
不適用：橫軸是沒有順序的類別（改用 dot_ci）；只有一次執行時不畫區間帶，範本會提醒。
圖說要寫：區間帶的定義（--error）、重複次數、橫軸是否為對數刻度。
"""

from __future__ import annotations

from collections import defaultdict

import _figkit as fk

TEMPLATE_ID = "line_band"
# ── 依作者資料改這裡 ─────────────────────────────
COLUMNS = {"group": "method", "x": "size", "value": "score"}
LABELS = {"x": "Training examples", "y": "Accuracy (%)"}
GROUP_ORDER: list[str] | None = None
LOG_X = True
# ───────────────────────────────────────────────


def main(argv=None) -> int:
    p = fk.parser(TEMPLATE_ID, __doc__.splitlines()[0], width_mm=85)
    p.add_argument("--error", choices=["ci95", "se", "sd", "none"], default="ci95")
    args = p.parse_args(argv)
    rows = fk.read_rows(fk.data_path(args, TEMPLATE_ID), list(COLUMNS.values()))
    cells: dict[str, dict[float, list[float]]] = defaultdict(lambda: defaultdict(list))
    for r in rows:
        x, v = fk.number(r[COLUMNS["x"]]), fk.number(r[COLUMNS["value"]])
        if x is not None and v is not None:
            cells[r[COLUMNS["group"]]][x].append(v)
    groups = fk.ordered(list(cells), GROUP_ORDER)
    colors = fk.plot_style.method_colors(groups)
    markers = ["o", "s", "^", "D", "v", "P", "X", "*"]

    plt = fk.setup()
    fig = fk.figure(plt, args.width_mm, 0.62)
    ax = fig.add_subplot()
    ns = set()
    for gi, g in enumerate(groups):
        xs = sorted(cells[g])
        stats = [fk.summarize(cells[g][x], args.error) for x in xs]
        ns.update(s[3] for s in stats)
        c = colors[g]
        if args.error != "none" and all(s[3] >= 2 for s in stats):
            ax.fill_between(xs, [s[1] for s in stats], [s[2] for s in stats], color=fk.plot_style.lighten(c, 0.7),
                            linewidth=0, zorder=1)
        ax.plot(xs, [s[0] for s in stats], color=c, marker=markers[gi % len(markers)], markersize=3,
                markeredgecolor="white", markeredgewidth=0.4, label=g, zorder=3)
    if args.error != "none" and min(ns, default=0) < 2:
        fk.warn("有些點只有 1 次執行，該方法不畫區間帶；圖說要寫明，或補跑重複。")
    if LOG_X:
        ax.set_xscale("log")
        fk.plain_log_axis(ax.xaxis)
    ax.set_xlabel(LABELS["x"])
    ax.set_ylabel(LABELS["y"])
    ax.legend(loc="lower right", handlelength=1.6)
    fk.warn(f"圖說請寫：{fk.ERROR_LABEL[args.error]}；每點重複次數 {sorted(ns)}；橫軸{'為對數刻度' if LOG_X else '為線性刻度'}。")
    fk.save(fig, args)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
