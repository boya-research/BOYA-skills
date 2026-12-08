"""範本 calibration：機率校準圖（可靠度曲線，下方附預測機率分布）。

要表達的關係：模型說「70% 會發生」時，實際是否約 70% 發生；樣本集中在哪些機率段。
資料（一列一個樣本的一個模型預測）：model＝模型、label＝真實標籤（0／1）、prob＝預測機率（0–1）。
分箱用等寬 BINS 個；每個箱標出實際比例與 Wilson 95% 區間，樣本少於 MIN_BIN 的箱只畫空心點。
ECE（期望校準誤差）依同一分箱計算，會隨分箱數改變，圖說要寫分箱數。
不適用：只有分數沒有機率意義（先校準或改用 roc_pr）。
圖說要寫：分箱數與方式、ECE 定義、每箱樣本數下限。
"""

from __future__ import annotations

import math
from collections import defaultdict

import _figkit as fk

TEMPLATE_ID = "calibration"
# ── 依作者資料改這裡 ─────────────────────────────
COLUMNS = {"model": "model", "label": "label", "prob": "prob"}
BINS = 10
MIN_BIN = 20
MODEL_ORDER: list[str] | None = None
# ───────────────────────────────────────────────


def wilson(k: int, n: int) -> tuple[float, float]:
    z = 1.96
    c = (k + z * z / 2) / (n + z * z)
    h = z * math.sqrt(k * (n - k) / n + z * z / 4) / (n + z * z)
    return c - h, c + h


def main(argv=None) -> int:
    p = fk.parser(TEMPLATE_ID, __doc__.splitlines()[0], width_mm=85)
    args = p.parse_args(argv)
    rows = fk.read_rows(fk.data_path(args, TEMPLATE_ID), list(COLUMNS.values()))
    data = defaultdict(list)
    for r in rows:
        y, q = fk.number(r[COLUMNS["label"]]), fk.number(r[COLUMNS["prob"]])
        if y is None or q is None:
            continue
        if not 0 <= q <= 1 or y not in (0, 1):
            raise SystemExit(f"prob 要在 0–1、label 要是 0／1：看到 prob={q}, label={y}")
        data[r[COLUMNS["model"]]].append((q, int(y)))
    models = fk.ordered(list(data), MODEL_ORDER)
    colors = fk.plot_style.method_colors(models)

    plt = fk.setup()
    fig = fk.figure(plt, args.width_mm, 1.0)
    ax, axh = fig.subplots(2, 1, sharex=True, height_ratios=[3, 1])
    ax.plot([0, 1], [0, 1], color="#AAAAAA", linewidth=0.6, linestyle="--")
    for m in models:
        bins = defaultdict(list)
        for q, y in data[m]:
            bins[min(int(q * BINS), BINS - 1)].append((q, y))
        xs, ys, ece = [], [], 0.0
        for b in sorted(bins):
            pts = bins[b]
            conf = sum(q for q, _ in pts) / len(pts)
            k = sum(y for _, y in pts)
            acc = k / len(pts)
            ece += len(pts) / len(data[m]) * abs(acc - conf)
            lo, hi = wilson(k, len(pts))
            small = len(pts) < MIN_BIN
            ax.plot([conf, conf], [lo, hi], color=colors[m], linewidth=0.7, alpha=0.4 if small else 1)
            ax.scatter([conf], [acc], s=10, color="white" if small else colors[m], edgecolors=colors[m],
                       linewidths=0.7, zorder=3)
            xs.append(conf)
            ys.append(acc)
        ax.plot(xs, ys, color=colors[m], linewidth=1.0, label=f"{m} (ECE {ece:.3f})")
        axh.hist([q for q, _ in data[m]], bins=BINS, range=(0, 1), histtype="step", color=colors[m], linewidth=0.9)
        fk.warn(f"{m}：n={len(data[m])}，ECE {ece:.4f}（{BINS} 個等寬箱）")
    ax.set(ylabel="Observed frequency", xlim=(0, 1), ylim=(0, 1))
    ax.legend(loc="upper left")
    axh.set(xlabel="Predicted probability", ylabel="Count")
    fk.warn(f"空心點為樣本少於 {MIN_BIN} 的箱；直線為 Wilson 95% 區間。圖說請寫分箱數。")
    fk.save(fig, args)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
