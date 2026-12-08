"""範本 tornado：龍捲風圖（單一參數上下調整時，結果偏離基準多少）。

要表達的關係：哪些參數或假設對結論影響最大，依影響幅度由大到小排。
資料（一列一個參數）：parameter＝名稱、low＝參數取低值時的結果、high＝參數取高值時的結果；
基準結果寫在 BASE。低值與高值各是多少寫進標籤（LOW_HIGH 欄，可選）。
每個結果都要是作者實際跑出的；範本不內插。
不適用：參數之間有強交互作用（一次只動一個會低估），要另做全域敏感度分析。
圖說要寫：基準值、每個參數的上下取值與依據、結果指標。
"""

from __future__ import annotations

import _figkit as fk

TEMPLATE_ID = "tornado"
# ── 依作者資料改這裡 ─────────────────────────────
COLUMNS = {"parameter": "parameter", "low": "low", "high": "high", "range": "range"}   # range 不用設 None
BASE = 100.0
LABELS = {"x": "Projected demand (thousand units)", "low": "low value", "high": "high value"}
# ───────────────────────────────────────────────


def main(argv=None) -> int:
    p = fk.parser(TEMPLATE_ID, __doc__.splitlines()[0], width_mm=120)
    args = p.parse_args(argv)
    required = [COLUMNS[k] for k in ("parameter", "low", "high")] + ([COLUMNS["range"]] if COLUMNS["range"] else [])
    rows = fk.read_rows(fk.data_path(args, TEMPLATE_ID), required)
    items = []
    for r in rows:
        lo, hi = fk.number(r[COLUMNS["low"]]), fk.number(r[COLUMNS["high"]])
        if lo is None or hi is None:
            fk.warn(f"「{r[COLUMNS['parameter']]}」缺結果，略過。")
            continue
        name = r[COLUMNS["parameter"]] + (f"  [{r[COLUMNS['range']]}]" if COLUMNS["range"] and r[COLUMNS["range"]] else "")
        items.append((name, lo, hi))
    items.sort(key=lambda q: abs(q[2] - q[1]))   # 由下往上畫，影響最大的在最上面

    plt = fk.setup()
    fig = fk.figure(plt, args.width_mm, 0.06 * len(items) + 0.18)
    ax = fig.add_subplot()
    for y, (name, lo, hi) in enumerate(items):
        ax.barh(y, lo - BASE, left=BASE, height=0.6, color="#0072B2", label=LABELS["low"] if y == 0 else None)
        ax.barh(y, hi - BASE, left=BASE, height=0.6, color="#E69F00", label=LABELS["high"] if y == 0 else None)
    ax.axvline(BASE, color="#333333", linewidth=0.8)
    ax.set_yticks(range(len(items)), [q[0] for q in items])
    ax.set_xlabel(LABELS["x"])
    ax.spines["left"].set_visible(False)
    ax.tick_params(axis="y", length=0)
    ax.legend(loc="lower right", fontsize=fk.SMALL_PT)
    fk.warn(f"基準值 {BASE:g}；依 |高−低| 排序。圖說請寫每個參數的上下取值與依據。")
    fk.save(fig, args)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
