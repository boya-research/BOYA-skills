"""範本 forest：一排估計值與區間（森林圖）。

要表達的關係：多個效果（假設檢定的配對差、迴歸係數、各研究效果量、各模型×標註者的指標）各是多少、
區間是否跨過參考值（0 或 1）。
資料（一列一個估計）：label＝列名、estimate＝點估計、lower／upper＝區間下上界；
可選 group＝並排比較的序列（如兩個標註模型，不同顏色）、section＝分段標題（如「主要假設」「描述性」）。
區間由作者的分析程式算好再交給範本；範本不估計、不補區間，缺區間的列只畫點並標「無區間」。
不適用：只有點估計、沒有任何區間時改用表格。
圖說要寫：點與區間的定義（中位數＋自助區間、平均＋95% 信賴區間……）、參考線意義、是否經多重比較校正。
"""

from __future__ import annotations

import _figkit as fk

TEMPLATE_ID = "forest"
# ── 依作者資料改這裡 ─────────────────────────────
COLUMNS = {"label": "label", "estimate": "estimate", "lower": "lower", "upper": "upper",
           "group": "labeler", "section": "section"}   # group／section 不用就設 None
LABELS = {"x": "Paired difference (condition − reference)"}
REFERENCE = 0.0          # 比值類（保留比、勝算比）改 1.0 並把 LOG_X 設 True
LOG_X = False
GROUP_ORDER: list[str] | None = None
SHOW_VALUES = True       # 右側印「估計 [下, 上]」
VALUE_FORMAT = "{:.3f}"
# ───────────────────────────────────────────────


def main(argv=None) -> int:
    p = fk.parser(TEMPLATE_ID, __doc__.splitlines()[0], width_mm=85)
    args = p.parse_args(argv)
    required = [COLUMNS[k] for k in ("label", "estimate", "lower", "upper")]
    required += [COLUMNS[k] for k in ("group", "section") if COLUMNS.get(k)]
    rows = fk.read_rows(fk.data_path(args, TEMPLATE_ID), required)

    items = []
    for r in rows:
        est = fk.number(r[COLUMNS["estimate"]])
        lo, hi = fk.number(r[COLUMNS["lower"]]), fk.number(r[COLUMNS["upper"]])
        if est is None:
            fk.warn(f"「{r[COLUMNS['label']]}」沒有估計值，略過。")
            continue
        if lo is not None and hi is not None and not lo <= est <= hi:
            raise SystemExit(f"「{r[COLUMNS['label']]}」估計值 {est:g} 不在區間 [{lo:g}, {hi:g}] 內，請先檢查分析結果。")
        if LOG_X and (est <= 0 or (lo is not None and lo <= 0)):
            raise SystemExit("對數軸只能畫正值；比值類資料請確認沒有 0 或負數。")
        items.append(dict(label=r[COLUMNS["label"]], est=est, lo=lo, hi=hi,
                          group=r[COLUMNS["group"]] if COLUMNS.get("group") else "",
                          section=r[COLUMNS["section"]] if COLUMNS.get("section") else ""))
    groups = fk.ordered([i["group"] for i in items], GROUP_ORDER)
    colors = fk.plot_style.method_colors(groups) if groups != [""] else {"": "#000000"}

    # 依出現順序排列：section → label；同一 label 的不同 group 並排上下錯開
    layout: list[tuple[str, str]] = []   # ("section", 名稱) 或 ("label", 名稱)
    seen_sections, seen_labels = set(), set()
    for it in items:
        if it["section"] and it["section"] not in seen_sections:
            layout.append(("section", it["section"]))
            seen_sections.add(it["section"])
        key = (it["section"], it["label"])
        if key not in seen_labels:
            layout.append(("label", key))
            seen_labels.add(key)
    ypos = {entry: -i for i, entry in enumerate(layout)}

    plt = fk.setup()
    per_row = 0.055 * max(1, len(groups))   # 多個序列並排時每列要更高，數值文字才不疊
    height_ratio = per_row * len(layout) + 0.18
    fig = fk.figure(plt, args.width_mm, height_ratio)
    ax = fig.add_subplot()
    step = 0.7 / max(len(groups), 1)
    missing_ci = []
    for it in items:
        y = ypos[("label", (it["section"], it["label"]))] + (groups.index(it["group"]) - (len(groups) - 1) / 2) * -step
        c = colors[it["group"]]
        if it["lo"] is not None and it["hi"] is not None:
            ax.plot([it["lo"], it["hi"]], [y, y], color=c, linewidth=1.0, solid_capstyle="butt", zorder=2)
        else:
            missing_ci.append(it["label"])
        ax.scatter([it["est"]], [y], s=14, marker="s", color=c, edgecolors="white", linewidths=0.4, zorder=3,
                   label=it["group"] if it["group"] and it["group"] not in ax.get_legend_handles_labels()[1] else None)
        if SHOW_VALUES:
            text = VALUE_FORMAT.format(it["est"])
            text += f" [{VALUE_FORMAT.format(it['lo'])}, {VALUE_FORMAT.format(it['hi'])}]" if it["lo"] is not None and it["hi"] is not None else " (no interval)"
            ax.annotate(text, xy=(1.0, y), xycoords=("axes fraction", "data"), xytext=(4, 0),
                        textcoords="offset points", va="center", fontsize=fk.SMALL_PT, color=c)
    if missing_ci:
        fk.warn(f"這些列沒有區間，只畫點：{', '.join(dict.fromkeys(missing_ci))}")
    ax.axvline(REFERENCE, color="#555555", linewidth=0.6, linestyle="--", zorder=1)
    if LOG_X:
        ax.set_xscale("log")
        fk.plain_log_axis(ax.xaxis)
    ticks, labels = [], []
    for entry, y in ypos.items():
        ticks.append(y)
        labels.append(entry[1] if entry[0] == "section" else entry[1][1])
    ax.set_yticks(ticks, labels)
    for tick, (kind, _) in zip(ax.get_yticklabels(), ypos):
        if kind == "section":
            tick.set_fontweight("bold")
    ax.set_ylim(min(ypos.values()) - 0.7, 0.7)
    ax.set_xlabel(LABELS["x"])
    ax.spines["left"].set_visible(False)
    ax.tick_params(axis="y", length=0)
    if groups != [""]:
        ax.legend(loc="lower left", bbox_to_anchor=(0, 1.0), ncol=len(groups), handletextpad=0.2)
    fk.warn("圖說請寫：點與區間的定義、參考線意義、是否經多重比較校正。")
    fk.save(fig, args)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
