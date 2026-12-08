"""範本 tradeoff_frontier：效果與成本的取捨（散點圖標出前緣）。

要表達的關係：在同樣成本下誰的效果最好；哪些方法在「更便宜且不更差」的意義上被別人全面勝過。
資料（一列一個方法或設定）：label＝名稱、cost＝成本（時間、參數量、費用）、value＝效果。
前緣（Pareto front）只依資料計算：沒有任何其他點成本更低且效果更好的點才算在前緣上。
不適用：同一方法有多次重複卻只畫一個點時，要先決定用平均還是中位數並寫進圖說；或改畫誤差十字。
圖說要寫：成本單位與量法、效果方向（越高越好）、前緣的定義。
"""

from __future__ import annotations

import _figkit as fk

TEMPLATE_ID = "tradeoff_frontier"
# ── 依作者資料改這裡 ─────────────────────────────
COLUMNS = {"label": "method", "cost": "gpu_hours", "value": "score"}
LABELS = {"x": "Training cost (GPU hours)", "y": "Accuracy (%)"}
HIGHLIGHT = ["Ours", "Ours-small"]   # 要強調的名稱（本文方法）；至多兩個強調色
HIGHER_IS_BETTER = True
LOG_X = True
# ───────────────────────────────────────────────


def frontier(points: list[tuple[str, float, float]], higher_is_better: bool) -> list[tuple[str, float, float]]:
    sign = 1 if higher_is_better else -1
    best = None
    out = []
    for p in sorted(points, key=lambda t: (t[1], -sign * t[2])):
        if best is None or sign * p[2] > sign * best:
            out.append(p)
            best = p[2]
    return out


def main(argv=None) -> int:
    p = fk.parser(TEMPLATE_ID, __doc__.splitlines()[0], width_mm=85)
    args = p.parse_args(argv)
    rows = fk.read_rows(fk.data_path(args, TEMPLATE_ID), list(COLUMNS.values()))
    labels = [r[COLUMNS["label"]] for r in rows]
    if len(set(labels)) != len(labels):
        raise SystemExit("同一名稱出現多列；請先決定彙總方式（平均或中位數）再畫，並寫進圖說。")
    points = []
    for r in rows:
        c, v = fk.number(r[COLUMNS["cost"]]), fk.number(r[COLUMNS["value"]])
        if c is not None and v is not None:
            points.append((r[COLUMNS["label"]], c, v))
    front = frontier(points, HIGHER_IS_BETTER)

    plt = fk.setup()
    fig = fk.figure(plt, args.width_mm, 0.62)
    ax = fig.add_subplot()
    ax.step([q[1] for q in front], [q[2] for q in front], where="post", color="#9A9A9A", linewidth=0.8,
            linestyle="--", zorder=1, label="Pareto front")
    on_front = {q[0] for q in front}
    hi = ["#D55E00", "#E69F00"]
    for name, cost, val in points:
        if name in HIGHLIGHT[:2]:
            color, size = hi[HIGHLIGHT.index(name)], 22
        else:
            color, size = "#0072B2" if name in on_front else fk.plot_style.lighten("#0072B2", 0.5), 12
        ax.scatter([cost], [val], s=size, color=color, edgecolors="white", linewidths=0.5, zorder=3)
    if LOG_X:
        ax.set_xscale("log")
        fk.plain_log_axis(ax.xaxis)
    ax.set_xlabel(LABELS["x"])
    ax.set_ylabel(LABELS["y"])
    ax.legend(loc="lower right")
    fig.canvas.draw()
    skipped = fk.place_labels(ax, [(name, cost, val) for name, cost, val in points])
    if skipped:
        fk.warn(f"這些名稱放不下（會重疊）未標：{', '.join(skipped)}")
    fk.warn("前緣上的點：" + "、".join(q[0] for q in front) + "。圖說請寫成本量法與效果方向。")
    fk.save(fig, args)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
