"""範本 likert_diverging：李克特量表各題的作答分布（以中立項為中心的分歧長條圖）。

要表達的關係：每一題偏同意還是偏不同意、偏多少，題目之間怎麼比。
資料（一列一題一個選項）：item＝題目、response＝選項、count＝人數。也可給一列一位受訪者（沒有 count 欄時把 COLUMNS["count"] 設成 None）。
選項順序寫在 LEVELS，由最負面到最正面；奇數個選項時正中間那個視為中立，左右各放一半。
不適用：選項不是有順序的程度（例如「是／否／不知道」），改用 stacked_share。
圖說要寫：每題作答人數、百分比的分母（是否含未作答）、中立項如何擺放。
"""

from __future__ import annotations

from collections import defaultdict

import _figkit as fk

TEMPLATE_ID = "likert_diverging"
# ── 依作者資料改這裡 ─────────────────────────────
COLUMNS = {"item": "item", "response": "response", "count": "count"}
LEVELS = ["非常不同意", "不同意", "普通", "同意", "非常同意"]
ITEM_ORDER: list[str] | None = None   # None＝依「同意」比例由高到低排
LABELS = {"x": "受訪者比例（%）"}
# ───────────────────────────────────────────────


def main(argv=None) -> int:
    p = fk.parser(TEMPLATE_ID, __doc__.splitlines()[0], width_mm=120)
    args = p.parse_args(argv)
    required = [COLUMNS["item"], COLUMNS["response"]] + ([COLUMNS["count"]] if COLUMNS["count"] else [])
    rows = fk.read_rows(fk.data_path(args, TEMPLATE_ID), required)
    counts: dict[str, dict[str, float]] = defaultdict(lambda: defaultdict(float))
    unknown = set()
    for r in rows:
        level = r[COLUMNS["response"]]
        if level not in LEVELS:
            unknown.add(level)
            continue
        n = fk.number(r[COLUMNS["count"]]) if COLUMNS["count"] else 1.0
        counts[r[COLUMNS["item"]]][level] += n or 0
    if unknown:
        fk.warn(f"這些選項不在 LEVELS，未計入（圖說要寫分母怎麼算）：{', '.join(sorted(unknown))}")

    k = len(LEVELS)
    mid = k // 2 if k % 2 else None
    totals = {i: sum(c.values()) for i, c in counts.items()}
    share = {i: [100 * counts[i][lv] / totals[i] if totals[i] else 0 for lv in LEVELS] for i in counts}
    positive = {i: sum(s[(k + 1) // 2:]) for i, s in share.items()}
    items = ITEM_ORDER or sorted(counts, key=positive.get)  # 由下往上畫，最同意的在最上面
    colors = fk.plot_style.diverging_colors(k, low="#D55E00", high="#0072B2")

    plt = fk.setup()
    fig = fk.figure(plt, args.width_mm, 0.08 * len(items) + 0.22)
    ax = fig.add_subplot()
    for y, item in enumerate(items):
        s = share[item]
        left = -(sum(s[:mid]) + s[mid] / 2) if mid is not None else -sum(s[:k // 2])
        for j, (lv, w) in enumerate(zip(LEVELS, s)):
            ax.barh(y, w, left=left, height=0.62, color=colors[j], edgecolor="white", linewidth=0.4,
                    label=lv if y == 0 else None)
            left += w
        neg = sum(s[:k // 2])
        ax.text(-(sum(s[:mid]) + s[mid] / 2 if mid is not None else neg) - 1.5, y, f"{neg:.0f}%",
                ha="right", va="center", fontsize=fk.SMALL_PT)
        ax.text(left + 1.5, y, f"{positive[item]:.0f}%", ha="left", va="center", fontsize=fk.SMALL_PT)
    ax.axvline(0, color="#555555", linewidth=0.6)
    ax.set_yticks(range(len(items)), [fk.with_n(i, totals[i]) for i in items])
    ticks = [-100, -75, -50, -25, 0, 25, 50, 75, 100]
    ax.set_xticks(ticks, [str(abs(t)) for t in ticks])
    ax.set_xlim(-100, 100)
    ax.set_xlabel(LABELS["x"])
    ax.spines["left"].set_visible(False)
    ax.tick_params(axis="y", length=0)
    ax.legend(loc="lower center", bbox_to_anchor=(0.5, 1.0), ncol=k, frameon=False, handlelength=1,
              handletextpad=0.3, columnspacing=0.8)
    fk.warn("左側數字為不同意類合計、右側為同意類合計；中立項左右各占一半。圖說請寫分母。")
    fk.save(fig, args)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
