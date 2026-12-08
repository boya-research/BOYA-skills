"""範本 confusion_matrix：分類混淆矩陣（依真實類別列標準化，格內同時寫比例與次數）。

要表達的關係：哪些類別認得準、哪些類別常被誤認成哪一類。
資料（一列一個樣本）：true＝真實類別、pred＝預測類別。也可給已彙總的次數（把 COUNT 欄設成次數欄名）。
列標準化（每列加總 100%）回答「真實是 A 的樣本有多少被判成 B」；分母寫在列標籤。
不適用：類別超過約 15 個（格子太小，改列出最常混淆的幾對）。
圖說要寫：標準化方向、測試集大小、每類樣本數。
"""

from __future__ import annotations

from collections import Counter

import _figkit as fk

TEMPLATE_ID = "confusion_matrix"
# ── 依作者資料改這裡 ─────────────────────────────
COLUMNS = {"true": "true", "pred": "pred"}
COUNT: str | None = None           # 已彙總時填次數欄名
CLASS_ORDER: list[str] | None = None
LABELS = {"x": "Predicted", "y": "True"}
# ───────────────────────────────────────────────


def main(argv=None) -> int:
    p = fk.parser(TEMPLATE_ID, __doc__.splitlines()[0], width_mm=85)
    args = p.parse_args(argv)
    rows = fk.read_rows(fk.data_path(args, TEMPLATE_ID), list(COLUMNS.values()) + ([COUNT] if COUNT else []))
    counts: Counter = Counter()
    for r in rows:
        n = fk.number(r[COUNT]) if COUNT else 1
        counts[(r[COLUMNS["true"]], r[COLUMNS["pred"]])] += n or 0
    classes = fk.ordered([t for t, _ in counts] + [p_ for _, p_ in counts], CLASS_ORDER)
    if len(classes) > 15:
        raise SystemExit(f"類別有 {len(classes)} 個，矩陣讀不清；請改列出最常混淆的幾對。")
    totals = {t: sum(counts[(t, q)] for q in classes) for t in classes}
    grid = [[100 * counts[(t, q)] / totals[t] if totals[t] else 0 for q in classes] for t in classes]

    plt = fk.setup()
    from matplotlib.colors import LinearSegmentedColormap

    cmap = LinearSegmentedColormap.from_list("boya_seq", [fk.plot_style.lighten("#0072B2", 0.95), "#0072B2", "#00304D"])
    fig = fk.figure(plt, args.width_mm, 0.85)
    ax = fig.add_subplot()
    im = ax.imshow(grid, cmap=cmap, vmin=0, vmax=100)
    for i, t in enumerate(classes):
        for j, q in enumerate(classes):
            if counts[(t, q)]:
                ax.text(j, i, f"{grid[i][j]:.0f}%\n({counts[(t, q)]:.0f})", ha="center", va="center",
                        fontsize=fk.SMALL_PT, color=fk.text_color(im.cmap(im.norm(grid[i][j]))))
    ax.set_xticks(range(len(classes)), classes, rotation=30, ha="right")
    ax.set_yticks(range(len(classes)), [fk.with_n(t, totals[t]) for t in classes])
    ax.set_xlabel(LABELS["x"])
    ax.set_ylabel(LABELS["y"])
    ax.spines[:].set_visible(False)
    ax.tick_params(length=0)
    acc = sum(counts[(c, c)] for c in classes) / sum(totals.values())
    fk.warn(f"整體正確率 {acc:.3f}（{sum(totals.values()):.0f} 個樣本）；圖為依真實類別列標準化。")
    fk.save(fig, args)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
