"""範本 funnel：統合分析的漏斗圖（效果量對標準誤）。

要表達的關係：各研究的效果量是否對稱分布在合併估計兩側；小樣本研究是否偏向某一側（可能的發表偏誤或小樣本效應）。
資料（一列一篇研究）：study＝研究名、effect＝效果量、se＝標準誤。
合併估計用固定效果反變異數加權計算，只用來畫中線與 95% 偽信賴區間；正式的合併估計、異質性與偏誤檢定以作者的統合分析為準。
不適用：研究少於約 10 篇時看不出不對稱，範本會提醒；不對稱也不等於發表偏誤。
圖說要寫：效果量種類、中線的估計方法、虛線是 ±1.96 標準誤、研究數。
"""

from __future__ import annotations

import math

import _figkit as fk

TEMPLATE_ID = "funnel"
# ── 依作者資料改這裡 ─────────────────────────────
COLUMNS = {"study": "study", "effect": "effect", "se": "se"}
LABELS = {"x": "Effect size (standardized mean difference)", "y": "Standard error"}
CENTER: float | None = None     # 要用作者統合分析的合併估計時填這裡；None＝用固定效果估計
# ───────────────────────────────────────────────


def main(argv=None) -> int:
    p = fk.parser(TEMPLATE_ID, __doc__.splitlines()[0], width_mm=85)
    args = p.parse_args(argv)
    rows = fk.read_rows(fk.data_path(args, TEMPLATE_ID), list(COLUMNS.values()))
    pts = []
    for r in rows:
        e, se = fk.number(r[COLUMNS["effect"]]), fk.number(r[COLUMNS["se"]])
        if e is None or se is None or se <= 0:
            fk.warn(f"「{r[COLUMNS['study']]}」缺效果量或標準誤，略過。")
            continue
        pts.append((r[COLUMNS["study"]], e, se))
    if len(pts) < 10:
        fk.warn(f"只有 {len(pts)} 篇研究，漏斗圖看不出不對稱；圖說要說明。")
    if CENTER is None:
        w = [1 / se ** 2 for _, _, se in pts]
        center = sum(wi * e for wi, (_, e, _) in zip(w, pts)) / sum(w)
        fk.warn(f"中線用固定效果估計 {center:.3f}；若作者用隨機效果，請把 CENTER 改成作者的合併估計。")
    else:
        center = CENTER
    se_max = max(se for *_, se in pts) * 1.08

    plt = fk.setup()
    fig = fk.figure(plt, args.width_mm, 0.75)
    ax = fig.add_subplot()
    ax.fill([center - 1.96 * se_max, center, center + 1.96 * se_max], [se_max, 0, se_max], color="#F2F2F2", zorder=0)
    ax.plot([center - 1.96 * se_max, center, center + 1.96 * se_max], [se_max, 0, se_max], color="#999999",
            linewidth=0.6, linestyle="--")
    ax.axvline(center, color="#555555", linewidth=0.7)
    ax.axvline(0, color="#BBBBBB", linewidth=0.5, linestyle=":")
    ax.scatter([e for _, e, _ in pts], [se for *_, se in pts], s=12, color="#0072B2", edgecolors="white",
               linewidths=0.4, zorder=3)
    outside = [s for s, e, se in pts if abs(e - center) > 1.96 * se]
    if outside:
        fk.warn(f"落在漏斗外的研究：{', '.join(outside)}")
    ax.set_ylim(se_max, 0)   # 標準誤由上往下變大，精確的研究在上方
    ax.set_xlabel(LABELS["x"])
    ax.set_ylabel(LABELS["y"])
    fk.save(fig, args)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
