"""範本 ablation_delta：消融實驗（拿掉各模組後，與完整模型的差值）。

要表達的關係：每個模組貢獻多少，差值是否大於重複之間的波動。
資料（一列一次重複）：variant＝版本名稱、value＝分數；REFERENCE 指定完整模型的版本名稱。
差值＝該版本平均－完整模型平均；區間用兩組重複的 Welch 標準誤乘 t 臨界值近似（--error ci95），或只畫標準誤（se）。
若每次重複是同一個 seed 跨版本配對，配對差值更準：把 PAIR_COLUMN 設為 seed 欄，範本改算配對差值。
不適用：只有一次執行（畫不出區間，改用表格並寫明單次）。
圖說要寫：差值定義、區間定義、重複次數、是否配對。
"""

from __future__ import annotations

import math
import statistics
from collections import defaultdict

import _figkit as fk

TEMPLATE_ID = "ablation_delta"
# ── 依作者資料改這裡 ─────────────────────────────
COLUMNS = {"variant": "variant", "value": "score"}
PAIR_COLUMN: str | None = "seed"     # 沒有配對就設 None
REFERENCE = "Full"
LABELS = {"x": "Change vs. full model (accuracy points)"}
# ───────────────────────────────────────────────


def t95(df: float) -> float:
    k = max(1, math.floor(df))
    return fk.T95[k - 1] if k <= len(fk.T95) else 1.96


def main(argv=None) -> int:
    p = fk.parser(TEMPLATE_ID, __doc__.splitlines()[0], width_mm=85)
    p.add_argument("--error", choices=["ci95", "se"], default="ci95")
    args = p.parse_args(argv)
    cols = list(COLUMNS.values()) + ([PAIR_COLUMN] if PAIR_COLUMN else [])
    rows = fk.read_rows(fk.data_path(args, TEMPLATE_ID), cols)
    vals: dict[str, dict[str, float]] = defaultdict(dict)
    for i, r in enumerate(rows):
        v = fk.number(r[COLUMNS["value"]])
        if v is not None:
            key = r[PAIR_COLUMN] if PAIR_COLUMN else str(i)
            vals[r[COLUMNS["variant"]]][key] = v
    if REFERENCE not in vals:
        raise SystemExit(f"找不到完整模型「{REFERENCE}」；改 REFERENCE 為資料裡的版本名稱。")
    ref = vals[REFERENCE]
    results = []
    for name in fk.ordered(list(vals)):
        if name == REFERENCE:
            continue
        if PAIR_COLUMN:
            keys = sorted(set(ref) & set(vals[name]))
            if len(keys) < 2:
                raise SystemExit(f"「{name}」與完整模型配對的重複少於 2 次，畫不出區間。")
            diffs = [vals[name][k] - ref[k] for k in keys]
            d, se, df = statistics.fmean(diffs), statistics.stdev(diffs) / math.sqrt(len(diffs)), len(diffs) - 1
            n = len(diffs)
        else:
            a, b = list(vals[name].values()), list(ref.values())
            if min(len(a), len(b)) < 2:
                raise SystemExit(f"「{name}」或完整模型少於 2 次重複，畫不出區間。")
            va, vb = statistics.variance(a) / len(a), statistics.variance(b) / len(b)
            d, se = statistics.fmean(a) - statistics.fmean(b), math.sqrt(va + vb)
            df = (va + vb) ** 2 / (va ** 2 / (len(a) - 1) + vb ** 2 / (len(b) - 1)) if va + vb else len(a) + len(b) - 2
            n = min(len(a), len(b))
        half = se * (t95(df) if args.error == "ci95" else 1)
        results.append((name, d, half, n))
    results.sort(key=lambda t: t[1], reverse=True)

    plt = fk.setup()
    fig = fk.figure(plt, args.width_mm, 0.1 * len(results) + 0.2)
    ax = fig.add_subplot()
    for y, (name, d, half, n) in enumerate(results):
        color = "#D55E00" if d + half < 0 else ("#0072B2" if d - half > 0 else "#7F7F7F")
        ax.errorbar(d, y, xerr=half, fmt="o", color=color, markersize=3.5, markeredgecolor="white",
                    markeredgewidth=0.4, elinewidth=0.9, capsize=1.8)
    ax.axvline(0, color="#555555", linewidth=0.6)
    ax.set_yticks(range(len(results)), [r[0] for r in results])
    ax.set_xlabel(LABELS["x"])
    ax.spines["left"].set_visible(False)
    ax.tick_params(axis="y", length=0)
    how = "配對差值" if PAIR_COLUMN else "兩組平均差（Welch）"
    err = "95% 信賴區間（t 分布）" if args.error == "ci95" else "± 標準誤"
    fk.warn(f"圖說請寫：{how}、{err}、重複次數 {sorted({r[3] for r in results})}。區間跨過 0 的畫灰色。")
    fk.save(fig, args)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
