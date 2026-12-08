"""範本 roc_pr：二元分類的 ROC 曲線與精確率–召回率曲線（並排），由原始預測分數計算。

要表達的關係：各模型在所有門檻下的取捨；正例很少時 PR 曲線比 ROC 更能看出差別。
資料（一列一個樣本的一個模型預測）：model＝模型、label＝真實標籤（0／1）、score＝預測分數（越大越像正例）。
AUC 用梯形法、AP 用逐步加總（與常見工具的定義相同）；範本只描述，不做模型間的顯著性檢定。
不適用：多類別（先轉成一對其餘，各畫一張）；只有硬分類結果沒有分數（改用 confusion_matrix）。
圖說要寫：測試集大小與正例比例、AUC／AP 的計算方式、是否有重複或區間（範本不畫區間）。
"""

from __future__ import annotations

from collections import defaultdict

import _figkit as fk

TEMPLATE_ID = "roc_pr"
# ── 依作者資料改這裡 ─────────────────────────────
COLUMNS = {"model": "model", "label": "label", "score": "score"}
MODEL_ORDER: list[str] | None = None
# ───────────────────────────────────────────────


def curves(pairs: list[tuple[float, int]]):
    """回傳 ROC 點、PR 點、AUC、AP。分數相同的樣本一起處理。"""
    pairs = sorted(pairs, key=lambda t: -t[0])
    pos = sum(y for _, y in pairs)
    neg = len(pairs) - pos
    if pos == 0 or neg == 0:
        raise SystemExit("正例或負例數為 0，畫不出 ROC／PR。")
    tp = fp = 0
    roc, pr = [(0.0, 0.0)], []
    ap = 0.0
    prev_recall = 0.0
    i = 0
    while i < len(pairs):
        j = i
        while j < len(pairs) and pairs[j][0] == pairs[i][0]:
            tp += pairs[j][1]
            fp += 1 - pairs[j][1]
            j += 1
        recall, precision = tp / pos, tp / (tp + fp)
        roc.append((fp / neg, recall))
        pr.append((recall, precision))
        ap += (recall - prev_recall) * precision
        prev_recall = recall
        i = j
    auc = sum((x2 - x1) * (y1 + y2) / 2 for (x1, y1), (x2, y2) in zip(roc, roc[1:]))
    return roc, pr, auc, ap, pos / len(pairs)


def main(argv=None) -> int:
    p = fk.parser(TEMPLATE_ID, __doc__.splitlines()[0], width_mm=170)
    args = p.parse_args(argv)
    rows = fk.read_rows(fk.data_path(args, TEMPLATE_ID), list(COLUMNS.values()))
    data = defaultdict(list)
    for r in rows:
        y, s = fk.number(r[COLUMNS["label"]]), fk.number(r[COLUMNS["score"]])
        if y is None or s is None:
            continue
        if y not in (0, 1):
            raise SystemExit(f"label 只能是 0 或 1，看到 {y:g}。多類別請先轉成一對其餘。")
        data[r[COLUMNS["model"]]].append((s, int(y)))
    models = fk.ordered(list(data), MODEL_ORDER)
    colors = fk.plot_style.method_colors(models)

    plt = fk.setup()
    fig = fk.figure(plt, args.width_mm, 0.42)
    ax_roc, ax_pr = fig.subplots(1, 2)
    base = None
    for m in models:
        roc, pr, auc, ap, prev = curves(data[m])
        base = prev
        ax_roc.plot([x for x, _ in roc], [y for _, y in roc], color=colors[m], linewidth=1.1, label=f"{m} (AUC {auc:.3f})")
        ax_pr.step([x for x, _ in pr], [y for _, y in pr], where="post", color=colors[m], linewidth=1.1,
                   label=f"{m} (AP {ap:.3f})")
        fk.warn(f"{m}：n={len(data[m])}，正例比例 {prev:.3f}，AUC {auc:.4f}，AP {ap:.4f}")
    ax_roc.plot([0, 1], [0, 1], color="#AAAAAA", linewidth=0.6, linestyle="--")
    ax_pr.axhline(base, color="#AAAAAA", linewidth=0.6, linestyle="--")
    ax_roc.set(xlabel="False positive rate", ylabel="True positive rate", xlim=(0, 1), ylim=(0, 1.01))
    ax_pr.set(xlabel="Recall", ylabel="Precision", xlim=(0, 1), ylim=(0, 1.01))
    for ax in (ax_roc, ax_pr):
        ax.set_aspect("equal")
        ax.legend(loc="lower right" if ax is ax_roc else "lower left", fontsize=fk.SMALL_PT)
    fk.warn("虛線：ROC 為隨機猜測；PR 為正例比例。圖說請寫測試集大小與正例比例。")
    fk.save(fig, args)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
