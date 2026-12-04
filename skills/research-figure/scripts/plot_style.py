"""論文圖的 matplotlib 樣式（Draft）。借鑑 nature-skills nature-figure 的繪圖範本做法（Apache-2.0），原創重寫。

用法：
    from plot_style import apply_style, figsize, method_colors
    apply_style()                                  # 嵌入 TrueType 字型、字級與線寬
    fig, ax = plt.subplots(figsize=figsize(85))    # 單欄 85 mm；雙欄常見約 170–180 mm，以 venue 為準
    colors = method_colors(["Ours", "Baseline A", "Baseline B"])

原則：直接以最終寬度作圖，字級就是印出來的字級；同一方法全文同色；配色用色盲友善的 Okabe–Ito。
存檔後用 audit_figure.py 檢查。
"""

from __future__ import annotations

OKABE_ITO = ["#0072B2", "#D55E00", "#009E73", "#CC79A7", "#E69F00", "#56B4E9", "#F0E442", "#000000"]
MM_PER_INCH = 25.4


def figsize(width_mm: float, aspect: float = 0.62) -> tuple[float, float]:
    """回傳 (寬, 高) 英吋；aspect 為高／寬。"""
    width = width_mm / MM_PER_INCH
    return (width, width * aspect)


def method_colors(names: list[str], ours: str | None = None) -> dict[str, str]:
    """固定方法對顏色的對應；把 ours（預設第一個）排第一個顏色。名單順序固定，全文共用同一份。"""
    ordered = list(names)
    if ours and ours in ordered:
        ordered.remove(ours)
        ordered.insert(0, ours)
    if len(ordered) > len(OKABE_ITO):
        raise ValueError("方法超過 8 個；請合併或改用線型、標記區分")
    return {name: OKABE_ITO[i] for i, name in enumerate(ordered)}


def style_params(base_pt: float = 7.0) -> dict:
    return {
        "pdf.fonttype": 42, "ps.fonttype": 42, "svg.fonttype": "none",
        "font.size": base_pt, "axes.labelsize": base_pt, "axes.titlesize": base_pt,
        "xtick.labelsize": base_pt - 1, "ytick.labelsize": base_pt - 1, "legend.fontsize": base_pt - 1,
        "axes.linewidth": 0.6, "lines.linewidth": 1.2, "lines.markersize": 3.5,
        "xtick.major.width": 0.6, "ytick.major.width": 0.6,
        "axes.spines.top": False, "axes.spines.right": False,
        "axes.prop_cycle": None, "legend.frameon": False,
        "savefig.bbox": "tight", "savefig.pad_inches": 0.02, "figure.dpi": 150, "savefig.dpi": 600,
    }


def apply_style(base_pt: float = 7.0) -> None:
    import matplotlib as mpl
    from cycler import cycler

    params = style_params(base_pt)
    params["axes.prop_cycle"] = cycler(color=OKABE_ITO)
    mpl.rcParams.update(params)
