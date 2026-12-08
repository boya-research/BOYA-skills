"""範本 stacked_share：各組的組成比例（100% 橫向堆疊長條，依主要類別排序）。

要表達的關係：各組內部的組成（例如各地區回答分布、各樣本的類型比例），組與組怎麼比。
資料（一列一組一類）：group＝組別、category＝類別（沒有程度順序，例如通勤方式）、count＝數量。
排序：組別依 SORT_BY 類別的比例由高到低排；類別順序寫在 CATEGORY_ORDER，最重要的放最左邊，最好比較。
不適用：類別有「程度」順序且有中立項（改用 likert_diverging）；要比平均差異（不要把平均差混進堆疊圖）。
少用圓餅圖與同心環：角度與面積比長度難讀。
圖說要寫：每組總數 n、比例的分母、類別定義。
"""

from __future__ import annotations

from collections import defaultdict

import _figkit as fk

TEMPLATE_ID = "stacked_share"
# ── 依作者資料改這裡 ─────────────────────────────
COLUMNS = {"group": "group", "category": "category", "count": "count"}
CATEGORY_ORDER: list[str] | None = ["Metro", "Bus", "Bicycle", "Car", "Other"]
SORT_BY: str | None = "Metro"         # None＝照資料順序
LABELS = {"x": "Share of commuters (%)"}
# ───────────────────────────────────────────────


def main(argv=None) -> int:
    p = fk.parser(TEMPLATE_ID, __doc__.splitlines()[0], width_mm=120)
    args = p.parse_args(argv)
    rows = fk.read_rows(fk.data_path(args, TEMPLATE_ID), list(COLUMNS.values()))
    counts: dict[str, dict[str, float]] = defaultdict(lambda: defaultdict(float))
    for r in rows:
        n = fk.number(r[COLUMNS["count"]])
        if n is not None:
            counts[r[COLUMNS["group"]]][r[COLUMNS["category"]]] += n
    cats = fk.ordered([c for d in counts.values() for c in d], CATEGORY_ORDER)
    if len(cats) > 6:
        fk.warn(f"類別有 {len(cats)} 個，顏色難分；考慮把小類合併成「其他」並寫進圖說。")
    totals = {g: sum(d.values()) for g, d in counts.items()}
    share = {g: [100 * counts[g][c] / totals[g] if totals[g] else 0 for c in cats] for g in counts}
    groups = fk.ordered(list(counts))
    if SORT_BY in cats:
        k = cats.index(SORT_BY)
        groups = sorted(groups, key=lambda g: share[g][k])   # 由下往上，比例最高的在最上面
    colors = fk.plot_style.OKABE_ITO[:len(cats)] if len(cats) <= 8 else None
    if colors is None:
        raise SystemExit("類別超過 8 個，請先合併。")
    if cats and cats[-1].lower() in {"no answer", "未作答", "不知道", "other", "其他"}:
        colors[-1] = "#BDBDBD"

    plt = fk.setup()
    fig = fk.figure(plt, args.width_mm, 0.075 * len(groups) + 0.2)
    ax = fig.add_subplot()
    for y, g in enumerate(groups):
        left = 0.0
        for j, w in enumerate(share[g]):
            ax.barh(y, w, left=left, height=0.65, color=colors[j], edgecolor="white", linewidth=0.4,
                    label=cats[j] if y == 0 else None)
            if w >= 8:
                ax.text(left + w / 2, y, f"{w:.0f}", ha="center", va="center", fontsize=fk.SMALL_PT,
                        color=fk.text_color(colors[j]))
            left += w
    ax.set_yticks(range(len(groups)), [fk.with_n(g, totals[g]) for g in groups])
    ax.set_xlim(0, 100)
    ax.set_xlabel(LABELS["x"])
    ax.spines["left"].set_visible(False)
    ax.tick_params(axis="y", length=0)
    ax.legend(loc="lower center", bbox_to_anchor=(0.5, 1.0), ncol=len(cats), frameon=False, handlelength=1,
              handletextpad=0.3, columnspacing=0.8)
    fk.save(fig, args)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
