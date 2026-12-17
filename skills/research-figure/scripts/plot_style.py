"""論文圖的 matplotlib 樣式。借鑑 nature-skills nature-figure 的繪圖範本做法（Apache-2.0），原創重寫。

用法：
    from plot_style import apply_style, figsize, method_colors
    apply_style()                                  # 嵌入 TrueType 字型、字級與線寬
    fig, ax = plt.subplots(figsize=figsize(85))    # 單欄 85 mm；雙欄常見約 170–180 mm，以 venue 為準
    colors = method_colors(["Ours", "Baseline A", "Baseline B"])

原則：直接以最終寬度作圖，字級就是印出來的字級；同一方法全文同色；配色用色盲友善的 Okabe–Ito。
存檔後用 audit_figure.py 檢查。

畫布不得不寬於最終寬度時，用 printed_pt() 先算縮小後的字級。柱、箱、區間帶用 lighten() 淡填色配原色邊；
正負偏差用 diverging_colors()（中心為中性色）。這三個工具的做法借鑑 vivid-illustration-skill 的配色與字級規則
（只借方法，原創撰寫，未使用對方色板數值）。

nice_ticks(lo, hi) 給整齊的刻度（30、50、70，而不是 30.3、50.8），任何樣式都可用。
選用的 ML 會議風格包（作者指定才用，見 knowledge/ml-conference-style.md）：apply_style(pack="ml-conference")
加淡虛線格線、刻度與圖例字級和內文同級；配色不變。思路借鑑 zlab figure-guide（只借思路，未採用其色碼）。
"""

from __future__ import annotations

OKABE_ITO = ["#0072B2", "#D55E00", "#009E73", "#CC79A7", "#E69F00", "#56B4E9", "#F0E442", "#000000"]
MM_PER_INCH = 25.4
# 英文與數字優先用前幾個；缺字（中文）時 matplotlib 會依序往後找。沒裝的字型會被跳過。
SANS_FALLBACK = [
    "Arial", "Helvetica", "Liberation Sans", "DejaVu Sans",
    "Noto Sans CJK TC", "Noto Sans CJK SC", "Source Han Sans TC", "Source Han Sans SC",
    "PingFang TC", "Microsoft JhengHei", "Microsoft YaHei", "WenQuanYi Zen Hei",
]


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


def printed_pt(code_pt: float, canvas_width_mm: float, final_width_mm: float) -> float:
    """程式裡設的字級，在畫布縮到最終寬度後印出來是幾 pt（線寬同比例縮）。"""
    if canvas_width_mm <= 0 or final_width_mm <= 0:
        raise ValueError("寬度必須大於 0")
    return code_pt * final_width_mm / canvas_width_mm


def _hex_to_rgb(color: str) -> tuple[int, int, int]:
    color = color.lstrip("#")
    if len(color) != 6:
        raise ValueError(f"只接受 #RRGGBB：{color}")
    return tuple(int(color[i:i + 2], 16) for i in (0, 2, 4))  # type: ignore[return-value]


def _mix(a: str, b: str, t: float) -> str:
    ra, rb = _hex_to_rgb(a), _hex_to_rgb(b)
    return "#" + "".join(f"{round(x + (y - x) * t):02X}" for x, y in zip(ra, rb))


def lighten(color: str, amount: float = 0.6) -> str:
    """往白色混：amount=0 是原色，1 是白。做淡填色、邊框用原色。"""
    if not 0 <= amount <= 1:
        raise ValueError("amount 須在 0～1")
    return _mix(color, "#FFFFFF", amount)


def diverging_colors(n: int = 7, low: str = "#0072B2", high: str = "#D55E00",
                     neutral: str = "#F2F2F2") -> list[str]:
    """發散色階：兩端為 Okabe–Ito 藍與朱紅，中心是中性淺灰。n 為奇數時正中間就是中性色。

    用於正負偏差、相關係數、李克特量表（中立項置中）；單向強度改用循序色階。
    """
    if n < 2:
        raise ValueError("n 至少為 2")
    half = (n - 1) / 2
    out = []
    for i in range(n):
        if i < half:
            out.append(_mix(low, neutral, i / half))
        elif i > half:
            out.append(_mix(neutral, high, (i - half) / half))
        else:
            out.append(neutral.upper())
    return out


PACKS = ("ml-conference",)


def nice_ticks(lo: float, hi: float, target: int = 5) -> list[float]:
    """回傳落在 [lo, hi] 內的整齊刻度（步長為 1、2、2.5、5 乘 10 的次方，個數最接近 target）。

    用法：ax.set_yticks(nice_ticks(*ax.get_ylim()))。
    """
    import math

    if not (math.isfinite(lo) and math.isfinite(hi)) or hi <= lo or target < 2:
        raise ValueError("需要 lo < hi 的有限數值，target 至少 2")
    base = math.floor(math.log10((hi - lo) / target))
    best: list[float] = []
    for power in (base - 1, base, base + 1):
        for mult in (1, 2, 2.5, 5):
            step = mult * 10 ** power
            first = math.ceil(lo / step - 1e-9)
            last = math.floor(hi / step + 1e-9)
            ticks = [round(k * step, 10) for k in range(first, last + 1)]
            if len(ticks) >= 2 and (not best or abs(len(ticks) - target) < abs(len(best) - target)
                                    or (abs(len(ticks) - target) == abs(len(best) - target) and step > best[1] - best[0])):
                best = ticks
    return best


def style_params(base_pt: float = 7.0, pack: str | None = None) -> dict:
    if pack is not None and pack not in PACKS:
        raise ValueError(f"未知的風格包：{pack}；可用 {PACKS}")
    params = {
        "pdf.fonttype": 42, "ps.fonttype": 42, "svg.fonttype": "none",
        "font.size": base_pt, "axes.labelsize": base_pt, "axes.titlesize": base_pt,
        "xtick.labelsize": base_pt - 1, "ytick.labelsize": base_pt - 1, "legend.fontsize": base_pt - 1,
        "axes.linewidth": 0.6, "lines.linewidth": 1.2, "lines.markersize": 3.5,
        "xtick.major.width": 0.6, "ytick.major.width": 0.6,
        "axes.spines.top": False, "axes.spines.right": False,
        "axes.prop_cycle": None, "legend.frameon": False,
        "savefig.bbox": "tight", "savefig.pad_inches": 0.02, "figure.dpi": 150, "savefig.dpi": 600,
    }
    if pack == "ml-conference":
        params.update({
            "axes.grid": True, "axes.axisbelow": True, "grid.linestyle": "--", "grid.linewidth": 0.4,
            "grid.alpha": 0.5, "grid.color": "#B0B0B0",
            "xtick.labelsize": base_pt, "ytick.labelsize": base_pt, "legend.fontsize": base_pt,
        })
    return params


def apply_style(base_pt: float = 7.0, pack: str | None = None) -> None:
    import matplotlib as mpl
    from cycler import cycler

    params = style_params(base_pt, pack)
    params["axes.prop_cycle"] = cycler(color=OKABE_ITO)
    # 逐字回退只在 font.family 列出具體字型時生效，所以只放本機真的有裝的。
    from matplotlib import font_manager

    installed = {f.name for f in font_manager.fontManager.ttflist}
    params["font.family"] = [name for name in SANS_FALLBACK if name in installed] + ["sans-serif"]
    mpl.rcParams.update(params)
