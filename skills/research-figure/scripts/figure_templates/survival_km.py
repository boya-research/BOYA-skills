"""範本 survival_km：Kaplan–Meier 存活曲線（含設限標記與下方在險人數表）。

要表達的關係：各組隨時間「尚未發生事件」的比例怎麼下降，哪一組下降得快。
可用在醫學存活、使用者流失、政策持續、婚姻或就業的事件史分析。
資料（一列一個個體）：time＝觀察時間、event＝1 發生事件／0 設限（到觀察結束仍未發生或失聯）、group＝組別。
曲線由範本用 Kaplan–Meier 法計算，區間為 Greenwood 公式的 95% 對數–負對數區間；組間檢定（log-rank 等）請用統計軟體，範本不做。
不適用：有競爭風險（另一種事件會阻止目標事件發生）時，KM 會高估發生率。
圖說要寫：事件與設限的定義、時間單位、區間方法、每組 n 與事件數。
"""

from __future__ import annotations

import math
from collections import defaultdict

import _figkit as fk

TEMPLATE_ID = "survival_km"
# ── 依作者資料改這裡 ─────────────────────────────
COLUMNS = {"time": "months", "event": "event", "group": "group"}
LABELS = {"x": "Months since enrollment", "y": "Proportion without event"}
GROUP_ORDER: list[str] | None = None
RISK_TIMES: list[float] | None = None     # 在險人數表的時間點；None＝自動取 5 個
# ───────────────────────────────────────────────


def km(samples: list[tuple[float, int]]):
    """回傳 [(時間, 存活, 下界, 上界)]、設限時間。"""
    samples = sorted(samples)
    n = len(samples)
    s, var_sum = 1.0, 0.0
    out = [(0.0, 1.0, 1.0, 1.0)]
    censored = []
    i = 0
    while i < len(samples):
        t = samples[i][0]
        d = c = 0
        while i < len(samples) and samples[i][0] == t:
            d += samples[i][1]
            c += 1 - samples[i][1]
            i += 1
        if d:
            s *= 1 - d / n
            if n > d:
                var_sum += d / (n * (n - d))
            if 0 < s < 1 and var_sum > 0:
                se = math.sqrt(var_sum) / abs(math.log(s))
                lo, hi = s ** math.exp(1.96 * se), s ** math.exp(-1.96 * se)
            else:
                lo = hi = s
            out.append((t, s, lo, hi))
        if c:
            censored.append((t, s))
        n -= d + c
    return out, censored


def at_risk(samples, t):
    return sum(1 for x, _ in samples if x >= t)


def main(argv=None) -> int:
    p = fk.parser(TEMPLATE_ID, __doc__.splitlines()[0], width_mm=85)
    args = p.parse_args(argv)
    rows = fk.read_rows(fk.data_path(args, TEMPLATE_ID), list(COLUMNS.values()))
    data = defaultdict(list)
    for r in rows:
        t, e = fk.number(r[COLUMNS["time"]]), fk.number(r[COLUMNS["event"]])
        if t is None or e is None:
            continue
        if e not in (0, 1) or t < 0:
            raise SystemExit(f"event 要是 0／1、time 不得為負：time={t}, event={e}")
        data[r[COLUMNS["group"]]].append((t, int(e)))
    groups = fk.ordered(list(data), GROUP_ORDER)
    colors = fk.plot_style.method_colors(groups)
    tmax = max(t for g in groups for t, _ in data[g])
    times = RISK_TIMES or [round(tmax * k / 4, 1) for k in range(5)]

    plt = fk.setup()
    fig = fk.figure(plt, args.width_mm, 0.8)
    ax, at = fig.subplots(2, 1, sharex=True, height_ratios=[4, 0.35 + 0.22 * len(groups)])
    for g in groups:
        curve, cens = km(data[g])
        c = colors[g]
        xs = [q[0] for q in curve] + [tmax]
        ax.step(xs, [q[1] for q in curve] + [curve[-1][1]], where="post", color=c, linewidth=1.2,
                label=f"{g} (n={len(data[g])}, events={sum(e for _, e in data[g])})")
        ax.fill_between(xs, [q[2] for q in curve] + [curve[-1][2]], [q[3] for q in curve] + [curve[-1][3]], step="post",
                        color=fk.plot_style.lighten(c, 0.75), linewidth=0)
        ax.scatter([t for t, _ in cens], [s for _, s in cens], marker="|", s=12, color=c, linewidths=0.7, zorder=3)
    ax.set(ylabel=LABELS["y"], ylim=(0, 1.02))
    ax.legend(loc="lower left", fontsize=fk.SMALL_PT)
    for k, g in enumerate(groups):
        for t in times:
            at.text(t, len(groups) - 1 - k, str(at_risk(data[g], t)), ha="center", va="center", fontsize=fk.SMALL_PT,
                    color=colors[g])
    at.set_yticks(range(len(groups)), list(reversed(groups)))
    at.set_ylim(-0.6, len(groups) - 0.4)
    at.set_xlabel(LABELS["x"])
    at.set_title("Number at risk", fontsize=fk.SMALL_PT, loc="left")
    at.tick_params(axis="y", length=0)
    for side in ("left", "top", "right"):
        at.spines[side].set_visible(False)
    at.set_xticks(times)
    fk.warn("短直線為設限；陰影為 Greenwood 95% 區間。組間檢定請另用統計軟體。")
    fk.save(fig, args)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
