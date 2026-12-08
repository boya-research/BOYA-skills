"""範本 ranked_dot：類別的次數或比例排名（排序點圖，標出分子與分母）。

要表達的關係：哪些類別（訪談編碼、主題、錯誤類型、回答選項）出現得多，彼此差多少。
資料（一列一個類別）：label＝類別、count＝出現次數、total＝分母（受訪者數、文件數、樣本數）。
點圖比長條圖省墨、適合長標籤；橫軸畫比例，旁邊標「次數／分母」，分母不同的類別不能只比次數。
不適用：質性研究裡次數不等於重要性；用這張圖時圖說要寫清楚計數單位（人、段落、文件），不要寫成「最重要」。
圖說要寫：計數單位與分母、同一人提到多次怎麼算、編碼者人數與一致性做法（若有）。
"""

from __future__ import annotations

import _figkit as fk

TEMPLATE_ID = "ranked_dot"
# ── 依作者資料改這裡 ─────────────────────────────
COLUMNS = {"label": "code", "count": "mentioned", "total": "total"}
LABELS = {"x": "提及的受訪者比例（%）"}
COLOR = "#0072B2"
# ───────────────────────────────────────────────


def main(argv=None) -> int:
    p = fk.parser(TEMPLATE_ID, __doc__.splitlines()[0], width_mm=85)
    args = p.parse_args(argv)
    rows = fk.read_rows(fk.data_path(args, TEMPLATE_ID), list(COLUMNS.values()))
    items = []
    for r in rows:
        n, total = fk.number(r[COLUMNS["count"]]), fk.number(r[COLUMNS["total"]])
        if n is None or not total:
            fk.warn(f"「{r[COLUMNS['label']]}」缺次數或分母，未畫入。")
            continue
        if n > total:
            raise SystemExit(f"「{r[COLUMNS['label']]}」次數 {n:g} 大於分母 {total:g}，請先檢查資料。")
        items.append((r[COLUMNS["label"]], n, total))
    items.sort(key=lambda t: t[1] / t[2])
    if len({t[2] for t in items}) > 1:
        fk.warn("各類別分母不同，橫軸用比例；圖說要說明為什麼分母不同。")

    plt = fk.setup()
    fig = fk.figure(plt, args.width_mm, 0.075 * len(items) + 0.18)
    ax = fig.add_subplot()
    for y, (label, n, total) in enumerate(items):
        pct = 100 * n / total
        ax.plot([0, pct], [y, y], color=fk.plot_style.lighten(COLOR, 0.7), linewidth=0.8, zorder=1)
        ax.scatter([pct], [y], s=16, color=COLOR, edgecolors="white", linewidths=0.4, zorder=2)
        ax.text(pct + 2, y, f"{n:g}/{total:g}", va="center", fontsize=fk.SMALL_PT, color="#333333")
    ax.set_yticks(range(len(items)), [t[0] for t in items])
    ax.set_xlim(0, 105)
    ax.set_xlabel(LABELS["x"])
    ax.spines["left"].set_visible(False)
    ax.tick_params(axis="y", length=0)
    ax.grid(axis="x", color="#EEEEEE", linewidth=0.5)
    ax.set_axisbelow(True)
    fk.save(fig, args)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
