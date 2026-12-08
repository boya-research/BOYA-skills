"""範本 trend_events：幾組的時間趨勢，標出事件或干預時點（含平行趨勢檢查）。

要表達的關係：各組隨時間怎麼變；干預前是否平行、干預後是否分開；重要事件發生在哪裡。
資料（一列一組一期）：time＝時間（數字或 YYYY-MM-DD）、group＝組別、value＝數值；可選 lower／upper＝區間。
事件寫在 EVENTS（時間, 標籤）；干預後期間可用 SHADE_AFTER 淡色標出。
不適用：兩組單位不同又硬放同一縱軸（要分面或標準化，不用雙縱軸）。
圖說要寫：數值定義、區間類型（若有）、事件時點的來源。
"""

from __future__ import annotations

import datetime as dt
from collections import defaultdict

import _figkit as fk

TEMPLATE_ID = "trend_events"
# ── 依作者資料改這裡 ─────────────────────────────
COLUMNS = {"time": "month", "group": "group", "value": "value", "lower": None, "upper": None}
LABELS = {"x": None, "y": "Share of posts mentioning the policy (%)"}
EVENTS: list[tuple[str, str]] = [("2024-03-01", "Policy announced"), ("2024-07-01", "Policy in force")]
SHADE_AFTER: str | None = "2024-07-01"
GROUP_ORDER: list[str] | None = None
# ───────────────────────────────────────────────


def parse_time(v: str):
    try:
        return dt.date.fromisoformat(v)
    except ValueError:
        x = fk.number(v)
        if x is None:
            raise SystemExit(f"看不懂的時間：{v!r}；請用數字或 YYYY-MM-DD。") from None
        return x


def main(argv=None) -> int:
    p = fk.parser(TEMPLATE_ID, __doc__.splitlines()[0], width_mm=120)
    args = p.parse_args(argv)
    required = [COLUMNS[k] for k in ("time", "group", "value")] + [COLUMNS[k] for k in ("lower", "upper") if COLUMNS[k]]
    rows = fk.read_rows(fk.data_path(args, TEMPLATE_ID), required)
    data = defaultdict(list)
    for r in rows:
        v = fk.number(r[COLUMNS["value"]])
        if v is None:
            continue
        lo = fk.number(r[COLUMNS["lower"]]) if COLUMNS["lower"] else None
        hi = fk.number(r[COLUMNS["upper"]]) if COLUMNS["upper"] else None
        data[r[COLUMNS["group"]]].append((parse_time(r[COLUMNS["time"]]), v, lo, hi))
    groups = fk.ordered(list(data), GROUP_ORDER)
    colors = fk.plot_style.method_colors(groups)

    plt = fk.setup()
    fig = fk.figure(plt, args.width_mm, 0.45)
    ax = fig.add_subplot()
    if SHADE_AFTER:
        end = max(t for pts in data.values() for t, *_ in pts)
        ax.axvspan(parse_time(SHADE_AFTER), end, color="#F2F2F2", linewidth=0, zorder=0)
    for g in groups:
        pts = sorted(data[g])
        c = colors[g]
        if all(lo is not None and hi is not None for _, _, lo, hi in pts):
            ax.fill_between([t for t, *_ in pts], [lo for *_, lo, _ in pts], [hi for *_, hi in pts],
                            color=fk.plot_style.lighten(c, 0.7), linewidth=0, zorder=1)
        ax.plot([t for t, *_ in pts], [v for _, v, *_ in pts], color=c, linewidth=1.2, label=g, zorder=2)
    for k, (when, label) in enumerate(EVENTS):
        x = parse_time(when)
        ax.axvline(x, color="#555555", linewidth=0.6, linestyle="--", zorder=1)
        ax.annotate(label, xy=(x, 1.0), xycoords=("data", "axes fraction"), xytext=(2, -2 - 9 * (k % 2)),
                    textcoords="offset points",
                    ha="left", va="top", fontsize=fk.SMALL_PT, color="#333333")
    if LABELS["x"]:
        ax.set_xlabel(LABELS["x"])
    ax.set_ylabel(LABELS["y"])
    fig.legend(loc="outside right upper", frameon=False)
    if any(isinstance(t, dt.date) for pts in data.values() for t, *_ in pts):
        import matplotlib.dates as mdates

        ax.xaxis.set_major_formatter(mdates.ConciseDateFormatter(ax.xaxis.get_major_locator()))
    fk.save(fig, args)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
