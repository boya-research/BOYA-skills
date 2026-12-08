"""範本 waterfall：瀑布圖（從起點經過一連串增減到終點）。

要表達的關係：一個總量的變化由哪些部分組成，例如逐步加入模組後的分數變化、預算或人口增減的拆解。
資料（一列一步）：step＝名稱、delta＝這一步的增減；起點數值寫在 START（及名稱 START_LABEL）。
終點由範本加總，並與 END_CHECK（作者另外量到的終點，可選）比對；對不上就停下來，不畫。
注意：逐步加入的順序不同，各步貢獻也會不同；這張圖只代表這一種順序。
不適用：各步互相獨立、順序沒有意義（改用 dot_ci 或 ablation_delta）。
圖說要寫：起點與終點各是什麼、步驟順序的依據、單位。
"""

from __future__ import annotations

import _figkit as fk

TEMPLATE_ID = "waterfall"
# ── 依作者資料改這裡 ─────────────────────────────
COLUMNS = {"step": "step", "delta": "delta"}
START = 62.0
START_LABEL = "Baseline"
END_LABEL = "Full model"
END_CHECK: float | None = 80.3      # 作者量到的終點；None＝不比對
LABELS = {"y": "Accuracy (%)"}
VALUE_FORMAT = "{:+.1f}"
Y_FROM_ZERO = True        # 長條以長度表示數值，預設縱軸從 0 開始；改 False 會截斷，圖說必須寫明
# ───────────────────────────────────────────────


def main(argv=None) -> int:
    p = fk.parser(TEMPLATE_ID, __doc__.splitlines()[0], width_mm=120)
    args = p.parse_args(argv)
    rows = fk.read_rows(fk.data_path(args, TEMPLATE_ID), list(COLUMNS.values()))
    steps = [(r[COLUMNS["step"]], fk.number(r[COLUMNS["delta"]])) for r in rows]
    if any(d is None for _, d in steps):
        raise SystemExit("有步驟沒有增減值；請補齊或刪除該列並在圖說說明。")
    end = START + sum(d for _, d in steps)
    if END_CHECK is not None and abs(end - END_CHECK) > 1e-6 * max(1, abs(END_CHECK)) + 0.05:
        raise SystemExit(f"起點加各步增減＝{end:.3f}，與 END_CHECK {END_CHECK:g} 對不上；請先核對資料。")

    plt = fk.setup()
    fig = fk.figure(plt, args.width_mm, 0.5)
    ax = fig.add_subplot()
    names = [START_LABEL] + [s for s, _ in steps] + [END_LABEL]
    ax.bar(0, START, color="#7F7F7F", width=0.6)
    level = START
    for i, (_, d) in enumerate(steps, start=1):
        c = "#0072B2" if d >= 0 else "#D55E00"
        ax.bar(i, d, bottom=level, color=c, width=0.6)
        ax.plot([i - 0.7, i - 0.3], [level, level], color="#999999", linewidth=0.5)
        ax.annotate(VALUE_FORMAT.format(d), (i, level + max(d, 0)), xytext=(0, 2), textcoords="offset points",
                    ha="center", va="bottom", fontsize=fk.SMALL_PT)
        level += d
    ax.plot([len(steps) + 0.3, len(steps) + 0.7], [level, level], color="#999999", linewidth=0.5)
    ax.bar(len(steps) + 1, end, color="#333333", width=0.6)
    for x, v in ((0, START), (len(steps) + 1, end)):
        ax.annotate(f"{v:g}", (x, v), xytext=(0, 2), textcoords="offset points", ha="center", va="bottom",
                    fontsize=fk.SMALL_PT)
    lo = min(START, end, *(START + sum(d for _, d in steps[:k]) for k in range(len(steps) + 1)))
    if Y_FROM_ZERO:
        ax.set_ylim(min(0, lo * 1.1), None)
    else:
        ax.set_ylim(lo * 0.9 if lo > 0 else lo * 1.1, None)
        fk.warn("縱軸已截斷，長條長度不代表總量；圖說必須寫明縱軸起點。")
    ax.set_xticks(range(len(names)), names, rotation=25, ha="right")
    ax.set_ylabel(LABELS["y"])
    fk.save(fig, args)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
