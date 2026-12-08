"""範本 correlation_matrix：多個變數兩兩相關（下三角矩陣，格內寫係數）。

要表達的關係：一組變數之間哪些正相關、哪些負相關、有多強。
資料：一列一個觀測、每欄一個數值變數（寬格式，例如問卷構念分數、實驗指標）。範本自己算相關。
方法：Pearson（預設）或 Spearman（--method spearman，對離群值與非線性單調關係較穩）。
缺值用成對刪除，每格的 n 可能不同；範本在終端列出最小 n。
相關係數範圍 −1～1、中心 0，所以用發散色階。不標顯著性星號：變數多時多重比較問題嚴重，需要時另做表並校正。
不適用：變數超過約 15 個（改用聚類熱圖或挑重點）。
圖說要寫：相關方法、缺值處理、n。
"""

from __future__ import annotations

import math

import _figkit as fk

TEMPLATE_ID = "correlation_matrix"
# ── 依作者資料改這裡 ─────────────────────────────
VARIABLES: list[str] | None = None        # None＝所有數值欄；或列出要用的欄名（也是顯示順序）
DISPLAY: dict[str, str] = {}              # 欄名 → 顯示名稱
# ───────────────────────────────────────────────


def ranks(v: list[float]) -> list[float]:
    order = sorted(range(len(v)), key=lambda i: v[i])
    r = [0.0] * len(v)
    i = 0
    while i < len(order):
        j = i
        while j + 1 < len(order) and v[order[j + 1]] == v[order[i]]:
            j += 1
        for k in range(i, j + 1):
            r[order[k]] = (i + j) / 2 + 1
        i = j + 1
    return r


def corr(a: list[float], b: list[float]) -> float:
    n = len(a)
    ma, mb = sum(a) / n, sum(b) / n
    sab = sum((x - ma) * (y - mb) for x, y in zip(a, b))
    saa = sum((x - ma) ** 2 for x in a)
    sbb = sum((y - mb) ** 2 for y in b)
    return sab / math.sqrt(saa * sbb) if saa and sbb else float("nan")


def main(argv=None) -> int:
    p = fk.parser(TEMPLATE_ID, __doc__.splitlines()[0], width_mm=85)
    p.add_argument("--method", choices=["pearson", "spearman"], default="pearson")
    args = p.parse_args(argv)
    path = fk.data_path(args, TEMPLATE_ID)
    rows = fk.read_rows(path, VARIABLES or [])
    names = VARIABLES or [k for k in rows[0] if all(fk.numeric_or_missing(r[k]) for r in rows)]
    if len(names) > 15:
        raise SystemExit(f"變數有 {len(names)} 個，請挑重點或改用聚類熱圖。")
    cols = {n: [fk.number(r[n]) for r in rows] for n in names}
    k = len(names)
    grid = [[math.nan] * k for _ in range(k)]
    min_n = len(rows)
    for i in range(k):
        for j in range(i):
            pairs = [(x, y) for x, y in zip(cols[names[i]], cols[names[j]]) if x is not None and y is not None]
            min_n = min(min_n, len(pairs))
            a, b = [x for x, _ in pairs], [y for _, y in pairs]
            if args.method == "spearman":
                a, b = ranks(a), ranks(b)
            grid[i][j] = corr(a, b)

    plt = fk.setup()
    from matplotlib.colors import LinearSegmentedColormap

    cmap = LinearSegmentedColormap.from_list("boya_div", fk.plot_style.diverging_colors(7))
    cmap.set_bad("white")
    fig = fk.figure(plt, args.width_mm, 0.85)
    ax = fig.add_subplot()
    im = ax.imshow(grid, cmap=cmap, vmin=-1, vmax=1)
    for i in range(k):
        for j in range(i):
            if not math.isnan(grid[i][j]):
                ax.text(j, i, f"{grid[i][j]:.2f}".replace("0.", ".", 1).replace("-.", "−."), ha="center", va="center",
                        fontsize=fk.SMALL_PT, color=fk.text_color(im.cmap(im.norm(grid[i][j]))))
    labels = [DISPLAY.get(n, n) for n in names]
    ax.set_xticks(range(k - 1), labels[:-1], rotation=45, ha="right", rotation_mode="anchor")
    ax.set_yticks(range(1, k), labels[1:])
    ax.set_xlim(-0.5, k - 1.5)
    ax.set_ylim(k - 0.5, 0.5)
    ax.spines[:].set_visible(False)
    ax.tick_params(length=0)
    bar = fig.colorbar(im, ax=ax, shrink=0.7, pad=0.02)
    bar.set_label(f"{args.method.capitalize()} r")
    bar.outline.set_visible(False)
    fk.warn(f"{args.method} 相關，成對刪除缺值，最小 n={min_n}（共 {len(rows)} 列）。")
    fk.save(fig, args)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
