"""範本 volcano：火山圖（效果大小對顯著程度，找出又大又顯著的特徵）。

要表達的關係：大量特徵（基因、詞彙、題項）裡，哪些變化幅度大且統計上顯著。
資料（一列一個特徵）：feature＝名稱、effect＝效果（如 log2 倍數變化、差值）、p＝p 值。
p 值必須是作者分析程式算好的，且建議已做多重比較校正（FDR 等）；圖說寫清楚用的是原始還是校正後 p。
範本只依門檻上色並標出前 TOP_N 個；門檻是作者事先決定的，不要看圖後調。
不適用：特徵少於約 30 個（改用 forest）。
圖說要寫：效果定義、p 值是否校正與方法、兩條門檻線的值。
"""

from __future__ import annotations

import math

import _figkit as fk

TEMPLATE_ID = "volcano"
# ── 依作者資料改這裡 ─────────────────────────────
COLUMNS = {"feature": "feature", "effect": "log2fc", "p": "p_adj"}
LABELS = {"x": "log2 fold change", "y": "−log10 adjusted p"}
EFFECT_CUT = 1.0
P_CUT = 0.05
TOP_N = 8
# ───────────────────────────────────────────────


def main(argv=None) -> int:
    p = fk.parser(TEMPLATE_ID, __doc__.splitlines()[0], width_mm=85)
    args = p.parse_args(argv)
    rows = fk.read_rows(fk.data_path(args, TEMPLATE_ID), list(COLUMNS.values()))
    pts = []
    for r in rows:
        e, pv = fk.number(r[COLUMNS["effect"]]), fk.number(r[COLUMNS["p"]])
        if e is None or pv is None:
            continue
        if not 0 <= pv <= 1:
            raise SystemExit(f"p 值要在 0–1：{r[COLUMNS['feature']]} = {pv}")
        pts.append((r[COLUMNS["feature"]], e, -math.log10(max(pv, 1e-300)), pv))
    up = [q for q in pts if q[1] >= EFFECT_CUT and q[3] < P_CUT]
    down = [q for q in pts if q[1] <= -EFFECT_CUT and q[3] < P_CUT]
    rest = [q for q in pts if q not in up and q not in down]

    plt = fk.setup()
    fig = fk.figure(plt, args.width_mm, 0.8)
    ax = fig.add_subplot()
    ax.scatter([q[1] for q in rest], [q[2] for q in rest], s=3, color="#BBBBBB", linewidths=0)
    ax.scatter([q[1] for q in up], [q[2] for q in up], s=5, color="#D55E00", linewidths=0, label=f"up ({len(up)})")
    ax.scatter([q[1] for q in down], [q[2] for q in down], s=5, color="#0072B2", linewidths=0, label=f"down ({len(down)})")
    for x in (-EFFECT_CUT, EFFECT_CUT):
        ax.axvline(x, color="#999999", linewidth=0.5, linestyle="--")
    ax.axhline(-math.log10(P_CUT), color="#999999", linewidth=0.5, linestyle="--")
    ax.set_xlabel(LABELS["x"])
    ax.set_ylabel(LABELS["y"])
    ax.legend(loc="lower left", bbox_to_anchor=(0, 1.0), ncol=2, fontsize=fk.SMALL_PT)
    fig.canvas.draw()   # 先定好版面，標籤避讓才算得準
    skipped = fk.place_labels(ax, [(n, x, y) for n, x, y, _ in sorted(up + down, key=lambda q: -q[2])[:TOP_N]])
    if skipped:
        fk.warn(f"這些標籤放不下（會重疊）未標：{', '.join(skipped)}")
    fk.warn(f"門檻：|效果| ≥ {EFFECT_CUT:g} 且 p < {P_CUT:g}；共 {len(pts)} 個特徵。標籤重疊時減少 TOP_N。")
    fk.save(fig, args)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
