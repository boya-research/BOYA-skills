"""範本 training_curves：訓練與驗證曲線（多個 seed 取平均加區間帶，標出選模型的那一步）。

要表達的關係：訓練是否收斂、有沒有過擬合、最後交付的檢查點是在哪一步依什麼規則選的。
資料（一列一個 seed 在一步的一個分割）：step＝步數或 epoch、split＝train／val（等）、value＝指標；可選 seed。
SELECT_RULE 決定標記哪一步：依驗證集最小（loss）或最大（accuracy）。不得用測試集選步數；split 名稱含 test 時範本會拒絕標記。
不適用：只要報最終數字（改用表格）。
圖說要寫：指標、平滑方式（若有）、seed 數與區間類型、選檢查點的規則。
"""

from __future__ import annotations

from collections import defaultdict

import _figkit as fk

TEMPLATE_ID = "training_curves"
# ── 依作者資料改這裡 ─────────────────────────────
COLUMNS = {"step": "epoch", "split": "split", "value": "loss", "seed": "seed"}   # 沒有 seed 欄設 None
LABELS = {"x": "Epoch", "y": "Cross-entropy loss"}
SPLIT_ORDER: list[str] | None = ["train", "val"]
SELECT_SPLIT = "val"
SELECT_RULE = "min"          # min（loss 類）或 max（accuracy 類）；None＝不標
LOG_Y = False
# ───────────────────────────────────────────────


def main(argv=None) -> int:
    p = fk.parser(TEMPLATE_ID, __doc__.splitlines()[0], width_mm=85)
    p.add_argument("--error", choices=["ci95", "se", "sd", "none"], default="sd")
    args = p.parse_args(argv)
    required = [COLUMNS[k] for k in ("step", "split", "value")] + ([COLUMNS["seed"]] if COLUMNS["seed"] else [])
    rows = fk.read_rows(fk.data_path(args, TEMPLATE_ID), required)
    data: dict[str, dict[float, list[float]]] = defaultdict(lambda: defaultdict(list))
    for r in rows:
        s, v = fk.number(r[COLUMNS["step"]]), fk.number(r[COLUMNS["value"]])
        if s is not None and v is not None:
            data[r[COLUMNS["split"]]][s].append(v)
    splits = fk.ordered(list(data), SPLIT_ORDER)
    colors = dict(zip(splits, ["#7F7F7F", "#0072B2", "#D55E00", "#009E73"]))

    plt = fk.setup()
    fig = fk.figure(plt, args.width_mm, 0.62)
    ax = fig.add_subplot()
    for sp in splits:
        steps = sorted(data[sp])
        st = [fk.summarize(data[sp][x], args.error) for x in steps]
        c = colors.get(sp, "#000000")
        if args.error != "none" and all(q[3] >= 2 for q in st):
            ax.fill_between(steps, [q[1] for q in st], [q[2] for q in st], color=fk.plot_style.lighten(c, 0.7), linewidth=0)
        ax.plot(steps, [q[0] for q in st], color=c, linewidth=1.2, label=f"{sp} (n={max(q[3] for q in st)} seeds)")
    if SELECT_RULE and SELECT_SPLIT in data:
        if "test" in SELECT_SPLIT.lower():
            raise SystemExit("不能用測試集選檢查點；把 SELECT_SPLIT 改成驗證集。")
        means = {x: sum(v) / len(v) for x, v in data[SELECT_SPLIT].items()}
        best = (min if SELECT_RULE == "min" else max)(means, key=means.get)
        ax.axvline(best, color="#D55E00", linewidth=0.7, linestyle="--")
        ax.annotate(f"selected: {best:g}", xy=(best, 1.0), xycoords=("data", "axes fraction"), xytext=(2, -2),
                    textcoords="offset points", ha="left", va="top", fontsize=fk.SMALL_PT, color="#D55E00")
        fk.warn(f"依 {SELECT_SPLIT} 平均的{SELECT_RULE}選第 {best:g} 步；請確認這和實際交付的檢查點一致。")
    if LOG_Y:
        ax.set_yscale("log")
    ax.set_xlabel(LABELS["x"])
    ax.set_ylabel(LABELS["y"])
    ax.legend(loc="best")
    fk.warn(f"圖說請寫：區間為 {fk.ERROR_LABEL[args.error]}、seed 數、選檢查點的規則。")
    fk.save(fig, args)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
