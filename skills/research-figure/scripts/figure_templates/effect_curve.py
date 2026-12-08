"""範本 effect_curve：效果隨另一個變數變化的曲線與區間（邊際效應、分位數迴歸係數、脈衝反應）。

要表達的關係：某個效果在調節變數的不同取值（或不同分位數、不同期數）下有多大，何時跨過 0。
資料（一列一個取值）：x＝調節變數取值、estimate、lower、upper；可選 group＝多條曲線。
曲線與區間由作者的模型算好；範本不估計。另可給原始調節變數的分布（RUG_COLUMN 所在 CSV），在底部畫出，
讓讀者看到哪些範圍資料很少、曲線靠外推。
不適用：只有兩三個取值（改用 forest）。
圖說要寫：效果的定義、區間類型、其他變數固定在什麼值、資料稀少的範圍。
"""

from __future__ import annotations

from collections import defaultdict
from pathlib import Path

import _figkit as fk

TEMPLATE_ID = "effect_curve"
# ── 依作者資料改這裡 ─────────────────────────────
COLUMNS = {"x": "moderator", "estimate": "effect", "lower": "lower", "upper": "upper", "group": None}
LABELS = {"x": "Moderator (e.g., age)", "y": "Marginal effect"}
REFERENCE = 0.0
RUG_CSV: Path | None = None            # 原始資料檔（可選），畫調節變數的分布
RUG_COLUMN = "age"
GROUP_ORDER: list[str] | None = None
# ───────────────────────────────────────────────


def main(argv=None) -> int:
    p = fk.parser(TEMPLATE_ID, __doc__.splitlines()[0], width_mm=85)
    args = p.parse_args(argv)
    required = [COLUMNS[k] for k in ("x", "estimate", "lower", "upper")] + ([COLUMNS["group"]] if COLUMNS["group"] else [])
    rows = fk.read_rows(fk.data_path(args, TEMPLATE_ID), required)
    data = defaultdict(list)
    for r in rows:
        vals = [fk.number(r[COLUMNS[k]]) for k in ("x", "estimate", "lower", "upper")]
        if None in vals:
            continue
        data[r[COLUMNS["group"]] if COLUMNS["group"] else ""].append(tuple(vals))
    groups = fk.ordered(list(data), GROUP_ORDER)
    colors = fk.plot_style.method_colors(groups) if groups != [""] else {"": "#0072B2"}

    plt = fk.setup()
    fig = fk.figure(plt, args.width_mm, 0.62)
    ax = fig.add_subplot()
    ax.axhline(REFERENCE, color="#555555", linewidth=0.6, linestyle="--")
    for g in groups:
        pts = sorted(data[g])
        c = colors[g]
        ax.fill_between([q[0] for q in pts], [q[2] for q in pts], [q[3] for q in pts], color=fk.plot_style.lighten(c, 0.7),
                        linewidth=0)
        ax.plot([q[0] for q in pts], [q[1] for q in pts], color=c, linewidth=1.3, label=g or None)
        crossing = [q[0] for q in pts if q[2] <= REFERENCE <= q[3]]
        if crossing:
            fk.warn(f"{g or '曲線'}：x 在 {min(crossing):g}～{max(crossing):g} 之間區間含參考值 {REFERENCE:g}（不一定連續）。")
    if RUG_CSV:
        raw = fk.read_rows(Path(RUG_CSV), [RUG_COLUMN])
        xs = [v for v in (fk.number(r[RUG_COLUMN]) for r in raw) if v is not None]
        ax.plot(xs, [0] * len(xs), "|", color="#777777", markersize=4, alpha=0.4,
                transform=ax.get_xaxis_transform(), clip_on=False)
    ax.set_xlabel(LABELS["x"])
    ax.set_ylabel(LABELS["y"])
    if groups != [""]:
        ax.legend(loc="best")
    fk.warn("圖說請寫：效果定義、區間類型、其他變數固定在什麼值；資料稀少的範圍要提醒讀者。")
    fk.save(fig, args)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
