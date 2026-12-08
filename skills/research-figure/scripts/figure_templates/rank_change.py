"""範本 rank_change：名次在多個時期或設定之間的變化（凹凸圖）。

要表達的關係：誰一直領先、誰的排名上升或下滑，例如各國指標名次、各模型在不同基準上的名次。
資料（一列一個項目在一個時期）：item＝項目、period＝時期、value＝數值；範本依 value 排名（HIGHER_IS_BETTER 決定方向）。
已經是名次時把 RANK_GIVEN 設 True。並列名次取平均名次並在終端提醒。
名次會放大很小的數值差距：第 1 名和第 2 名可能只差 0.1。重要的比較要同時給數值（表格或 dot_ci）。
不適用：項目超過約 12 個（線會糾纏，改成只突顯重點項目）。
圖說要寫：排名依據的指標、方向、並列處理。
"""

from __future__ import annotations

from collections import defaultdict

import _figkit as fk

TEMPLATE_ID = "rank_change"
# ── 依作者資料改這裡 ─────────────────────────────
COLUMNS = {"item": "country", "period": "year", "value": "score"}
PERIOD_ORDER: list[str] | None = None
HIGHER_IS_BETTER = True
RANK_GIVEN = False
HIGHLIGHT: list[str] = []          # 只想突顯幾個項目時列在這裡，其餘變灰
LABELS = {"y": "Rank"}
# ───────────────────────────────────────────────


def main(argv=None) -> int:
    p = fk.parser(TEMPLATE_ID, __doc__.splitlines()[0], width_mm=120)
    args = p.parse_args(argv)
    rows = fk.read_rows(fk.data_path(args, TEMPLATE_ID), list(COLUMNS.values()))
    vals: dict[str, dict[str, float]] = defaultdict(dict)
    for r in rows:
        v = fk.number(r[COLUMNS["value"]])
        if v is not None:
            vals[r[COLUMNS["period"]]][r[COLUMNS["item"]]] = v
    periods = fk.ordered(list(vals), PERIOD_ORDER)
    ranks: dict[str, dict[str, float]] = defaultdict(dict)
    for per in periods:
        items = sorted(vals[per].items(), key=lambda kv: kv[1], reverse=HIGHER_IS_BETTER and not RANK_GIVEN)
        i = 0
        while i < len(items):
            j = i
            while j + 1 < len(items) and items[j + 1][1] == items[i][1]:
                j += 1
            if j > i and not RANK_GIVEN:
                fk.warn(f"{per}：{', '.join(k for k, _ in items[i:j + 1])} 並列，取平均名次。")
            for k in range(i, j + 1):
                ranks[items[k][0]][per] = items[k][1] if RANK_GIVEN else (i + j) / 2 + 1
            i = j + 1
    names = list(ranks)
    if len(names) > 12 and not HIGHLIGHT:
        fk.warn(f"項目有 {len(names)} 個，線會糾纏；建議用 HIGHLIGHT 只突顯重點。")
    colors = fk.plot_style.method_colors(HIGHLIGHT or names[:8]) if (HIGHLIGHT or len(names) <= 8) else {}

    plt = fk.setup()
    fig = fk.figure(plt, args.width_mm, 0.5)
    ax = fig.add_subplot()
    for name in names:
        xs = [k for k, per in enumerate(periods) if per in ranks[name]]
        ys = [ranks[name][periods[k]] for k in xs]
        c = colors.get(name, "#C8C8C8")
        strong = name in colors
        ax.plot(xs, ys, color=c, linewidth=1.6 if strong else 0.8, marker="o", markersize=4 if strong else 2.5,
                markeredgecolor="white", markeredgewidth=0.4, zorder=3 if strong else 1)
        if xs:
            ax.annotate(name, (xs[-1], ys[-1]), xytext=(4, 0), textcoords="offset points", va="center",
                        fontsize=fk.SMALL_PT, color=fk.plot_style._mix(c, "#000000", 0.3) if strong else "#888888",
                        annotation_clip=False)   # 文字用加深的顏色，淺色（如黃）才讀得清楚
    ax.invert_yaxis()
    ax.set_xticks(range(len(periods)), periods)
    max_rank = max(max(d.values()) for d in ranks.values())
    ax.set_yticks(range(1, int(max_rank) + 1))
    ax.set_ylabel(LABELS["y"])
    ax.spines["bottom"].set_visible(False)
    ax.tick_params(axis="x", length=0)
    fk.warn("名次會放大很小的差距；重要比較請同時給數值。")
    fk.save(fig, args)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
