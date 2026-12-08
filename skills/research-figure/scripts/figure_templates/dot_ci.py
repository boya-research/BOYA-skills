"""範本 dot_ci：幾個方法在幾個設定上的比較（點圖加誤差棒，疊原始重複點）。

要表達的關係：同一設定下，哪個方法比較高，差距是否大於重複之間的波動。
資料（一列一次重複）：group＝方法、condition＝設定或資料集、value＝分數。
不適用：每個設定只有一次執行（畫不出誤差，改用表格或補跑重複）；設定超過約 8 個時改用熱圖。
圖說要寫：誤差的定義（--error）、每格重複次數、分數方向（越高越好或越低越好）。

用法：
  python dot_ci.py --demo --out preview.pdf          # 先看版面（圖上蓋示範字樣，不可交付）
  python dot_ci.py --data results.csv --out fig.pdf --error ci95
"""

from __future__ import annotations

from collections import defaultdict

import _figkit as fk

TEMPLATE_ID = "dot_ci"
# ── 依作者資料改這裡 ─────────────────────────────
COLUMNS = {"group": "method", "condition": "dataset", "value": "score"}
LABELS = {"y": "Accuracy (%)", "x": None}
GROUP_ORDER: list[str] | None = None      # 例如 ["Ours", "Baseline A"]；第一個用第一個顏色
CONDITION_ORDER: list[str] | None = None
SHOW_POINTS = True
# ───────────────────────────────────────────────


def main(argv=None) -> int:
    p = fk.parser(TEMPLATE_ID, __doc__.splitlines()[0], width_mm=85)
    p.add_argument("--error", choices=["ci95", "se", "sd", "none"], default="ci95")
    args = p.parse_args(argv)
    rows = fk.read_rows(fk.data_path(args, TEMPLATE_ID), list(COLUMNS.values()))

    cells: dict[tuple[str, str], list[float]] = defaultdict(list)
    for r in rows:
        v = fk.number(r[COLUMNS["value"]])
        if v is not None:
            cells[(r[COLUMNS["group"]], r[COLUMNS["condition"]])].append(v)
    groups = fk.ordered([g for g, _ in cells], GROUP_ORDER)
    conditions = fk.ordered([c for _, c in cells], CONDITION_ORDER)
    colors = fk.plot_style.method_colors(groups)

    plt = fk.setup()
    fig = fk.figure(plt, args.width_mm, 0.62)
    ax = fig.add_subplot()
    width = 0.7 / max(len(groups), 1)
    ns = set()
    for gi, g in enumerate(groups):
        offset = (gi - (len(groups) - 1) / 2) * width
        for ci, c in enumerate(conditions):
            vals = cells.get((g, c), [])
            if not vals:
                continue
            mean, lo, hi, n = fk.summarize(vals, args.error)
            ns.add(n)
            x = ci + offset
            if SHOW_POINTS:
                jitter = [(k - (n - 1) / 2) * width * 0.15 for k in range(n)]
                ax.scatter([x + j for j in jitter], vals, s=5, color=fk.plot_style.lighten(colors[g], 0.45),
                           linewidths=0, zorder=2)
            if args.error != "none" and n >= 2:
                ax.errorbar(x, mean, yerr=[[mean - lo], [hi - mean]], fmt="none", ecolor=colors[g],
                            elinewidth=0.9, capsize=1.8, capthick=0.9, zorder=3)
            ax.scatter([x], [mean], s=16, color=colors[g], edgecolors="white", linewidths=0.5, zorder=4,
                       label=g if ci == 0 else None)
    if args.error != "none" and min(ns, default=0) < 2:
        fk.warn("有格子只有 1 次執行，那幾格沒有誤差棒；圖說要寫明，或補跑重複。")
    ax.set_xticks(range(len(conditions)), conditions)
    ax.set_ylabel(LABELS["y"])
    if LABELS["x"]:
        ax.set_xlabel(LABELS["x"])
    ax.legend(loc="lower left", bbox_to_anchor=(0, 1.0), ncol=min(len(groups), 4), handletextpad=0.2,
              columnspacing=0.8, borderaxespad=0.2)
    fk.warn(f"圖說請寫：{fk.ERROR_LABEL[args.error]}；每格重複次數 {sorted(ns)}。")
    fk.save(fig, args)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
