"""範本 null_distribution：觀察值放在虛無分布上（置換檢定、安慰劑、隨機參照）。

要表達的關係：實際觀察到的量，在「沒有效果時」會出現的分布裡落在哪裡、有多極端。
資料（一列一次重抽）：group＝面板（如事件、條件對、指標）、value＝該次置換或安慰劑的統計量。
觀察值寫在 OBSERVED（每個面板一個數），來自作者的分析程式；範本不重算檢定。
範本會依重抽結果顯示經驗 p 值（(極端次數+1)/(重抽次數+1)），只供核對；論文寫的 p 值以作者分析程式為準，兩者對不上要先查。
不適用：重抽少於約 200 次（尾端太粗）。
圖說要寫：虛無分布怎麼產生（置換什麼、重抽幾次、種子）、單尾或雙尾、觀察值是哪個統計量。
"""

from __future__ import annotations

import math
from collections import defaultdict

import _figkit as fk

TEMPLATE_ID = "null_distribution"
# ── 依作者資料改這裡 ─────────────────────────────
COLUMNS = {"group": "panel", "value": "null_value"}
OBSERVED: dict[str, float] = {"Event 1": 0.118, "Event 2": 0.071, "Event 3": 0.152}   # 面板名 → 觀察值
LABELS = {"x": "Distance between conditions", "y": "Permutations", "observed": "observed"}
TAIL = "greater"          # greater＝越大越極端；less；two-sided
MIN_DRAWS = 200
# ───────────────────────────────────────────────


def main(argv=None) -> int:
    p = fk.parser(TEMPLATE_ID, __doc__.splitlines()[0], width_mm=170)
    p.add_argument("--bins", type=int, default=30)
    args = p.parse_args(argv)
    rows = fk.read_rows(fk.data_path(args, TEMPLATE_ID), list(COLUMNS.values()))
    draws: dict[str, list[float]] = defaultdict(list)
    for r in rows:
        v = fk.number(r[COLUMNS["value"]])
        if v is not None:
            draws[r[COLUMNS["group"]]].append(v)
    panels = fk.ordered(list(draws), list(OBSERVED))
    lacking = [g for g in panels if g not in OBSERVED]
    if lacking:
        raise SystemExit(f"OBSERVED 缺這些面板的觀察值：{', '.join(lacking)}。觀察值要從分析程式結果抄入，不要估。")
    few = [g for g in panels if len(draws[g]) < MIN_DRAWS]
    if few:
        raise SystemExit(f"這些面板重抽少於 {MIN_DRAWS} 次：{', '.join(few)}；尾端太粗，請增加重抽次數。")

    plt = fk.setup()
    n = len(panels)
    ncols = min(n, 3)
    nrows = math.ceil(n / ncols)
    fig = fk.figure(plt, args.width_mm, nrows * 0.62 / ncols * 1.15)
    axes = fig.subplots(nrows, ncols, squeeze=False)
    for k, g in enumerate(panels):
        ax = axes[k // ncols][k % ncols]
        vals, obs = draws[g], OBSERVED[g]
        center = sum(vals) / len(vals)
        if TAIL == "greater":
            extreme = sum(1 for v in vals if v >= obs)
        elif TAIL == "less":
            extreme = sum(1 for v in vals if v <= obs)
        else:
            extreme = sum(1 for v in vals if abs(v - center) >= abs(obs - center))
        pval = (extreme + 1) / (len(vals) + 1)
        ax.hist(vals, bins=args.bins, color=fk.plot_style.lighten("#0072B2", 0.55), edgecolor="white", linewidth=0.3)
        ax.axvline(obs, color="#D55E00", linewidth=1.2)
        ax.text(obs, ax.get_ylim()[1] * 0.95, f" {LABELS['observed']}\n p≈{pval:.2g}", color="#D55E00",
                fontsize=fk.SMALL_PT, va="top", ha="left" if obs <= (min(vals) + max(vals)) / 2 else "right")
        ax.set_title(f"{g} ({len(vals)} draws)", fontsize=7, loc="left")
        if k // ncols == nrows - 1:
            ax.set_xlabel(LABELS["x"])
        if k % ncols == 0:
            ax.set_ylabel(LABELS["y"])
        fk.warn(f"[{g}] 觀察值 {obs:g}，經驗 p≈{pval:.4g}（{TAIL}，{len(vals)} 次）。請與分析程式的 p 值核對。")
    for k in range(n, nrows * ncols):
        axes[k // ncols][k % ncols].set_visible(False)
    fk.save(fig, args)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
