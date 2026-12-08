"""範本 sankey：流向圖（樣本或人數從一個階段的類別流到下一個階段）。

要表達的關係：例如前後兩波調查的立場轉移、文獻篩選各階段的去留、使用者從來源到結果的流向。
資料（一列一條路徑）：STAGES 列出各階段的欄名（兩個以上，依先後）、count＝這條路徑的數量。
每個階段的總數必須相同（同一批樣本流過各階段）；不同就停下來，請作者先補「流失」「排除」等類別。
不適用：每個階段的類別超過約 8 個（帶子會糾結，先合併小類）；要報系統性回顧的 PRISMA 流程時，用 PRISMA 流程圖格式。
圖說要寫：每個階段是什麼、類別定義、總數 n、細帶寬度代表人數。
"""

from __future__ import annotations

from collections import defaultdict

import _figkit as fk

TEMPLATE_ID = "sankey"
# ── 依作者資料改這裡 ─────────────────────────────
STAGES = ["wave1", "wave2"]
STAGE_LABELS = ["Wave 1", "Wave 2"]
COUNT = "count"
CATEGORY_ORDER: list[str] | None = ["Support", "Neutral", "Oppose", "No answer"]
GAP = 0.02                 # 同階段類別之間的空隙（占總高比例）
# ───────────────────────────────────────────────


def main(argv=None) -> int:
    p = fk.parser(TEMPLATE_ID, __doc__.splitlines()[0], width_mm=120)
    args = p.parse_args(argv)
    rows = fk.read_rows(fk.data_path(args, TEMPLATE_ID), STAGES + [COUNT])
    paths = []
    for r in rows:
        n = fk.number(r[COUNT])
        if n:
            pth = [r[s] for s in STAGES]
            if any(not c for c in pth):
                raise SystemExit(f"有路徑在某階段沒有類別：{pth}。請補上「流失」「排除」等類別，讓各階段總數一致。")
            paths.append((pth, n))
    total = sum(n for _, n in paths)
    cats = [fk.ordered([pth[i] for pth, _ in paths], CATEGORY_ORDER) for i in range(len(STAGES))]
    if any(len(c) > 8 for c in cats):
        fk.warn("有階段的類別超過 8 個，帶子會糾結；建議先合併小類。")
    # 每個階段每個類別的高度與位置
    size = [defaultdict(float) for _ in STAGES]
    for pth, n in paths:
        for i, c in enumerate(pth):
            size[i][c] += n
    pos = []
    for i, cs in enumerate(cats):
        y = 1.0
        places = {}
        usable = 1 - GAP * (len(cs) - 1)
        for c in cs:
            h = size[i][c] / total * usable
            places[c] = [y - h, y]          # [下, 上]
            y -= h + GAP
        pos.append(places)
    all_cats = fk.ordered([c for cs in cats for c in cs], CATEGORY_ORDER)
    colors = dict(zip(all_cats, fk.plot_style.OKABE_ITO))
    for c in all_cats:
        if c.lower() in {"no answer", "other", "dropped", "excluded", "未作答", "其他", "流失", "排除"}:
            colors[c] = "#BDBDBD"

    plt = fk.setup()
    from matplotlib.patches import PathPatch
    from matplotlib.path import Path as MPath

    fig = fk.figure(plt, args.width_mm, 0.55)
    ax = fig.add_subplot()
    bar_w = 0.06
    xs = [i for i in range(len(STAGES))]
    for i in range(len(STAGES) - 1):
        out_cursor = {c: pos[i][c][1] for c in cats[i]}
        in_cursor = {c: pos[i + 1][c][1] for c in cats[i + 1]}
        flows = defaultdict(float)
        for pth, n in paths:
            flows[(pth[i], pth[i + 1])] += n
        order = sorted(flows, key=lambda k: (cats[i].index(k[0]), cats[i + 1].index(k[1])))
        for a, b in order:
            h0 = flows[(a, b)] / total * (1 - GAP * (len(cats[i]) - 1))
            h1 = flows[(a, b)] / total * (1 - GAP * (len(cats[i + 1]) - 1))
            y0t, y1t = out_cursor[a], in_cursor[b]
            x0, x1 = xs[i] + bar_w / 2, xs[i + 1] - bar_w / 2
            xm = (x0 + x1) / 2
            verts = [(x0, y0t), (xm, y0t), (xm, y1t), (x1, y1t), (x1, y1t - h1), (xm, y1t - h1), (xm, y0t - h0),
                     (x0, y0t - h0), (x0, y0t)]
            codes = [MPath.MOVETO, MPath.CURVE4, MPath.CURVE4, MPath.CURVE4, MPath.LINETO, MPath.CURVE4, MPath.CURVE4,
                     MPath.CURVE4, MPath.CLOSEPOLY]
            ax.add_patch(PathPatch(MPath(verts, codes), facecolor=colors[a], alpha=0.35, edgecolor="none"))
            out_cursor[a] -= h0
            in_cursor[b] -= h1
    for i, places in enumerate(pos):
        for c, (lo, hi) in places.items():
            ax.add_patch(plt.Rectangle((xs[i] - bar_w / 2, lo), bar_w, hi - lo, color=colors[c], linewidth=0))
            left = i == 0
            ax.text(xs[i] + (-1 if left else 1) * (bar_w / 2 + 0.02), (lo + hi) / 2,
                    f"{c} ({size[i][c]:.0f})", ha="right" if left else "left", va="center", fontsize=fk.SMALL_PT)
    for i, lab in enumerate(STAGE_LABELS):
        ax.text(xs[i], 1.03, lab, ha="center", va="bottom", fontsize=fk.SMALL_PT + 1, fontweight="bold")
    ax.set_xlim(-0.6, len(STAGES) - 0.4)
    ax.set_ylim(-0.02, 1.1)
    ax.axis("off")
    fk.warn(f"總數 n={total:.0f}；帶子寬度代表人數。圖說請寫各階段與類別定義。")
    fk.save(fig, args)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
