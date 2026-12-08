"""範本 paired_slope：同一批對象在兩個以上條件下的變化（配對點線圖）。

要表達的關係：每個對象從一個條件到下一個條件是升是降，整體中心怎麼移動。
例：前後測；同一事件在「只給新聞」與「給真實根帖」下的距離或保留比。
資料（一列一個對象在一個條件下的值）：subject＝對象編號、condition＝條件、value＝數值。
條件順序寫在 CONDITION_ORDER（兩個以上都可以）；每個對象所有條件都要有值，缺的會被排除並列出，不補值。
比值類資料（保留比）把 LOG_Y 設 True，並用 REFERENCE 標出 1。
不適用：各條件是不同的人（不是配對），改用 box_points。
圖說要寫：對象數、配對單位、粗線是平均或中位數、被排除的對象與原因、參考線意義。
"""

from __future__ import annotations

import math
import statistics
from collections import defaultdict

import _figkit as fk

TEMPLATE_ID = "paired_slope"
# ── 依作者資料改這裡 ─────────────────────────────
COLUMNS = {"subject": "subject", "condition": "condition", "value": "value"}
LABELS = {"y": "Score", "summary": "n={n}; last > first: {up}, not: {down}"}
CONDITION_ORDER: list[str] | None = ["Before", "After"]
LOG_Y = False
REFERENCE: tuple[float, str] | None = None     # 例如 (1.0, "no compression")
UP_COLOR, DOWN_COLOR = "#0072B2", "#D55E00"
# ───────────────────────────────────────────────


def main(argv=None) -> int:
    p = fk.parser(TEMPLATE_ID, __doc__.splitlines()[0], width_mm=55)
    p.add_argument("--center", choices=["mean", "median"], default="mean")
    args = p.parse_args(argv)
    rows = fk.read_rows(fk.data_path(args, TEMPLATE_ID), list(COLUMNS.values()))
    values: dict[str, dict[str, float]] = defaultdict(dict)
    for r in rows:
        v = fk.number(r[COLUMNS["value"]])
        if v is not None:
            values[r[COLUMNS["subject"]]][r[COLUMNS["condition"]]] = v
    conds = fk.ordered([c for d in values.values() for c in d], CONDITION_ORDER)
    if CONDITION_ORDER:
        conds = [c for c in conds if c in CONDITION_ORDER]
    if len(conds) < 2:
        raise SystemExit(f"至少要兩個條件，現在有：{', '.join(conds)}。")
    complete = {s: d for s, d in values.items() if all(c in d for c in conds)}
    dropped = sorted(set(values) - set(complete))
    if dropped:
        fk.warn(f"這些對象缺某個條件的值，已排除（圖說要寫）：{', '.join(dropped)}")
    if not complete:
        raise SystemExit("沒有任何對象在所有條件下都有值。")
    if LOG_Y and any(v <= 0 for d in complete.values() for v in d.values()):
        raise SystemExit("對數軸只能畫正值。")

    plt = fk.setup()
    fig = fk.figure(plt, args.width_mm * max(1, len(conds) / 2) ** 0.5, 1.15 / max(1, len(conds) / 2) ** 0.5)
    ax = fig.add_subplot()
    xs = list(range(len(conds)))
    first, last = conds[0], conds[-1]
    up = sum(1 for d in complete.values() if d[last] > d[first])
    for d in complete.values():
        c = UP_COLOR if d[last] > d[first] else DOWN_COLOR
        ax.plot(xs, [d[k] for k in conds], color=fk.plot_style.lighten(c, 0.45), linewidth=0.6, marker="o",
                markersize=2.2, markeredgewidth=0, zorder=2)
    center = statistics.fmean if args.center == "mean" else statistics.median
    if LOG_Y and args.center == "mean":
        center = lambda v: math.exp(statistics.fmean(math.log(x) for x in v))  # noqa: E731  對數尺度取幾何平均
    ax.plot(xs, [center([d[k] for d in complete.values()]) for k in conds], color="black", linewidth=1.8,
            marker="o", markersize=4, zorder=3)
    if REFERENCE:
        ax.axhline(REFERENCE[0], color="#777777", linewidth=0.6, linestyle="--", zorder=1)
        ax.annotate(REFERENCE[1], xy=(1.0, REFERENCE[0]), xycoords=("axes fraction", "data"), xytext=(2, 0),
                    textcoords="offset points", ha="left", va="center", fontsize=fk.SMALL_PT, color="#555555",
                    annotation_clip=False)  # 標在圖框右外側，不壓到資料
    if LOG_Y:
        ax.set_yscale("log")
        fk.plain_log_axis(ax.yaxis)
    ax.set_xticks(xs, conds)
    ax.set_xlim(-0.3, len(conds) - 0.7)
    ax.set_ylabel(LABELS["y"])
    ax.set_title(LABELS["summary"].format(n=len(complete), up=up, down=len(complete) - up), fontsize=6, loc="left")
    how = "幾何平均" if LOG_Y and args.center == "mean" else ("平均" if args.center == "mean" else "中位數")
    fk.warn(f"粗線為{how}；圖說請寫配對單位與 n={len(complete)}。")
    fk.save(fig, args)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
