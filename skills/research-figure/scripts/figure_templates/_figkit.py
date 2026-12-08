"""範本共用的小工具：讀 CSV、算平均與誤差、示範資料浮水印、存檔。

Boya 原創（MIT）。範本複製到作者工作夾時，本檔與 plot_style.py 會一起複製過去。
只依賴標準庫與 matplotlib；不用 pandas，讓範本在乾淨環境也跑得動。
"""

from __future__ import annotations

import argparse
import csv
import math
import statistics
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
for candidate in (HERE, HERE.parent):
    if (candidate / "plot_style.py").is_file() and str(candidate) not in sys.path:
        sys.path.insert(0, str(candidate))

import plot_style  # noqa: E402

DEMO_LABEL = "示範資料・不可交付"
SMALL_PT = 6.0   # 圖內標註的最小字級；常見期刊下限約 6 pt，以 venue 規定為準
MISSING = {"", "na", "n/a", "nan", "null", "none", "-"}

# 雙尾 95% t 臨界值，自由度 1–30；超過 30 用常態近似 1.96。
T95 = [12.706, 4.303, 3.182, 2.776, 2.571, 2.447, 2.365, 2.306, 2.262, 2.228,
       2.201, 2.179, 2.160, 2.145, 2.131, 2.120, 2.110, 2.101, 2.093, 2.086,
       2.080, 2.074, 2.069, 2.064, 2.060, 2.056, 2.052, 2.048, 2.045, 2.042]

ERROR_LABEL = {
    "sd": "平均 ± 標準差",
    "se": "平均 ± 標準誤",
    "ci95": "平均與 95% 信賴區間（t 分布）",
    "none": "平均（未畫誤差）",
}


def parser(template_id: str, description: str, width_mm: float) -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description=description)
    src = p.add_mutually_exclusive_group(required=True)
    src.add_argument("--data", type=Path, help="作者的真實資料 CSV")
    src.add_argument("--demo", action="store_true", help=f"用內附示範資料看版面；圖上會蓋「{DEMO_LABEL}」")
    p.add_argument("--out", type=Path, default=Path(f"{template_id}.pdf"), help="輸出檔（.pdf／.svg／.png）")
    p.add_argument("--png", action="store_true", help="另存一份同名 PNG（解析度見 --dpi）")
    p.add_argument("--width-mm", type=float, default=width_mm, help="最終版面寬度（mm）")
    p.add_argument("--dpi", type=int, default=600, help="點陣圖（PNG）解析度")
    return p


def data_path(args: argparse.Namespace, template_id: str) -> Path:
    return HERE / "demo" / f"{template_id}.csv" if args.demo else args.data


def read_rows(path: Path, required: list[str]) -> list[dict[str, str]]:
    with open(path, encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        fields = reader.fieldnames or []
        missing = [c for c in required if c not in fields]
        if missing:
            raise SystemExit(f"{path} 缺少欄位：{', '.join(missing)}；現有欄位：{', '.join(fields)}。"
                             "改範本開頭的 COLUMNS 對應到你的欄名，不要改資料。")
        return [{k: (v or "").strip() for k, v in row.items() if k is not None} for row in reader]


def number(value: str) -> float | None:
    if value.strip().lower() in MISSING:
        return None
    try:
        x = float(value.replace(",", ""))
    except ValueError:
        raise SystemExit(f"不是數字：{value!r}；請確認欄位對應，或先清理資料。") from None
    return x if math.isfinite(x) else None


def numeric_or_missing(value: str) -> bool:
    """這個儲存格是數字或缺值（用來自動找出數值欄）。"""
    if value.strip().lower() in MISSING:
        return True
    try:
        float(value.replace(",", ""))
        return True
    except ValueError:
        return False


def ordered(values, order: list[str] | None = None) -> list[str]:
    """照 order 排；order 沒列到的照第一次出現的順序接在後面。"""
    seen = list(dict.fromkeys(values))
    if not order:
        return seen
    return [v for v in order if v in seen] + [v for v in seen if v not in order]


def summarize(values: list[float], error: str) -> tuple[float, float, float, int]:
    """回傳 (平均, 下界, 上界, n)。n 不足以算誤差時上下界等於平均，並由呼叫端提醒。"""
    n = len(values)
    if n == 0:
        raise ValueError("沒有有效數值")
    mean = statistics.fmean(values)
    if error == "none" or n < 2:
        return mean, mean, mean, n
    sd = statistics.stdev(values)
    if error == "sd":
        half = sd
    elif error == "se":
        half = sd / math.sqrt(n)
    elif error == "ci95":
        half = (T95[n - 2] if n - 1 <= len(T95) else 1.96) * sd / math.sqrt(n)
    else:
        raise ValueError(f"未知的誤差類型：{error}")
    return mean, mean - half, mean + half, n


def text_color(rgb) -> str:
    """底色（#RRGGBB 或 0–1 的 RGB 三元組）上該用黑字還是白字。"""
    if isinstance(rgb, str):
        rgb = tuple(int(rgb.lstrip("#")[i:i + 2], 16) / 255 for i in (0, 2, 4))
    r, g, b = rgb[:3]
    return "white" if 0.299 * r + 0.587 * g + 0.114 * b < 0.55 else "black"


def with_n(name: str, n: float) -> str:
    """標籤後加樣本數；中文標籤用全形括號，其餘用半形。"""
    cjk = any("\u4e00" <= ch <= "\u9fff" or "\u3040" <= ch <= "\u30ff" for ch in name)
    return f"{name}（n={n:.0f}）" if cjk else f"{name} (n={n:.0f})"


def warn(message: str) -> None:
    print(f"[提醒] {message}", file=sys.stderr)


def setup(base_pt: float = 7.0):
    import logging

    import matplotlib
    matplotlib.use("Agg")
    logging.getLogger("matplotlib.font_manager").setLevel(logging.ERROR)
    import matplotlib.pyplot as plt
    plot_style.apply_style(base_pt)
    plt.rcParams["savefig.bbox"] = "standard"  # 保持輸出寬度就是最終寬度
    return plt


def figure(plt, width_mm: float, aspect: float):
    return plt.figure(figsize=plot_style.figsize(width_mm, aspect), layout="constrained")


def plain_log_axis(axis) -> None:
    """對數軸刻度寫成 100、1k、10k，不用上標指數（上標縮小後常小於 5 pt）。"""
    from matplotlib.ticker import FuncFormatter, LogLocator, NullFormatter

    def fmt(x, _pos):
        for unit, div in (("M", 1e6), ("k", 1e3)):
            if x >= div:
                return f"{x / div:g}{unit}"
        return f"{x:g}"

    axis.set_major_locator(LogLocator(base=10, subs=(1.0, 2.0, 5.0)))
    axis.set_major_formatter(FuncFormatter(fmt))
    axis.set_minor_formatter(NullFormatter())


def place_labels(ax, items, offsets=((3, 3), (3, -9), (-3, 3), (-3, -9), (6, 10), (6, -15))) -> list[str]:
    """逐一放標籤，和已放的標籤重疊就換位置，全部位置都重疊就不放；回傳沒放上的名稱。

    items：(文字, x, y)。只處理標籤之間的重疊，不處理標籤壓到資料點。
    """
    fig = ax.figure
    renderer = fig.canvas.get_renderer()
    placed, skipped = [], []
    for text, x, y in items:
        for dx, dy in offsets:
            ann = ax.annotate(text, (x, y), xytext=(dx, dy), textcoords="offset points", fontsize=SMALL_PT,
                              ha="left" if dx >= 0 else "right", color="#333333")
            box = ann.get_window_extent(renderer).expanded(1.05, 1.1)
            if not any(box.overlaps(b) for b in placed):
                placed.append(box)
                break
            ann.remove()
        else:
            skipped.append(text)
    return skipped


def mark_demo(fig) -> None:
    fig.text(0.5, 0.5, DEMO_LABEL, ha="center", va="center", rotation=20, fontsize=16,
             color="#B0B0B0", alpha=0.45, zorder=100)


def save(fig, args: argparse.Namespace) -> None:
    if args.demo:
        mark_demo(fig)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(args.out, dpi=args.dpi)
    outputs = [args.out]
    if args.png and args.out.suffix.lower() != ".png":
        png = args.out.with_suffix(".png")
        fig.savefig(png, dpi=args.dpi)
        outputs.append(png)
    print("已輸出：" + "、".join(str(p) for p in outputs))
    if args.demo:
        warn(f"這是示範資料畫的圖，只能看版面，不能放進論文。換成真實資料：--data <你的檔案>.csv")
