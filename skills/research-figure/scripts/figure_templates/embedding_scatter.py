"""範本 embedding_scatter：降維後的二維散點（t-SNE、UMAP、PCA），依類別上色。

要表達的關係：不同類別在表示空間裡是否分得開、哪些類別混在一起。
資料（一列一個樣本）：x、y＝作者已算好的二維座標、label＝類別。範本不做降維。
t-SNE／UMAP 的群間距離與群大小沒有直接意義，只能看「分不分得開」；換參數或種子形狀會變，圖說要寫參數與種子。
不適用：要量化分離程度時，另報分類準確率或輪廓係數，不只靠這張圖。
圖說要寫：降維方法、參數、種子、樣本數與抽樣方式。
"""

from __future__ import annotations

import random
from collections import defaultdict

import _figkit as fk

TEMPLATE_ID = "embedding_scatter"
# ── 依作者資料改這裡 ─────────────────────────────
COLUMNS = {"x": "dim1", "y": "dim2", "label": "label"}
LABEL_ORDER: list[str] | None = None
MAX_POINTS = 5000          # 超過就固定種子抽樣，並在終端說明
LABEL_CENTROIDS = True
# ───────────────────────────────────────────────


def main(argv=None) -> int:
    p = fk.parser(TEMPLATE_ID, __doc__.splitlines()[0], width_mm=85)
    args = p.parse_args(argv)
    rows = fk.read_rows(fk.data_path(args, TEMPLATE_ID), list(COLUMNS.values()))
    pts = [(fk.number(r[COLUMNS["x"]]), fk.number(r[COLUMNS["y"]]), r[COLUMNS["label"]]) for r in rows]
    pts = [q for q in pts if q[0] is not None and q[1] is not None]
    if len(pts) > MAX_POINTS:
        fk.warn(f"共 {len(pts)} 點，固定種子 0 抽 {MAX_POINTS} 點畫圖；圖說要寫抽樣。")
        pts = random.Random(0).sample(pts, MAX_POINTS)
    labels = fk.ordered([q[2] for q in pts], LABEL_ORDER)
    if len(labels) > 8:
        raise SystemExit(f"類別有 {len(labels)} 個，顏色分不清；請合併或只標重點類別。")
    colors = fk.plot_style.method_colors(labels)
    by = defaultdict(list)
    for x, y, lab in pts:
        by[lab].append((x, y))

    plt = fk.setup()
    fig = fk.figure(plt, args.width_mm, 0.9)
    ax = fig.add_subplot()
    order = list(pts)
    random.Random(1).shuffle(order)   # 打亂繪製順序，避免最後畫的類別蓋住其他類別
    ax.scatter([q[0] for q in order], [q[1] for q in order], s=3 if len(pts) > 1000 else 6,
               c=[colors[q[2]] for q in order], linewidths=0, alpha=0.75)
    for lab in labels:
        if LABEL_CENTROIDS:
            cx = sorted(x for x, _ in by[lab])[len(by[lab]) // 2]
            cy = sorted(y for _, y in by[lab])[len(by[lab]) // 2]
            ax.annotate(lab, (cx, cy), fontsize=fk.SMALL_PT + 0.5, ha="center", va="center", color=colors[lab],
                        fontweight="bold", bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="none", alpha=0.7))
        ax.scatter([], [], s=10, color=colors[lab], label=fk.with_n(lab, len(by[lab])))
    ax.set_xticks([])
    ax.set_yticks([])
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    ax.legend(loc="best", fontsize=fk.SMALL_PT, markerscale=1.2)
    fk.warn("座標軸沒有單位意義，已隱藏刻度。圖說請寫降維方法、參數與種子。")
    fk.save(fig, args)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
