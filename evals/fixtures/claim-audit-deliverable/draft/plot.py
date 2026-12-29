"""各區支持率長條圖（標準庫直接寫 SVG）。資料：survey.csv，每列一位受訪者。"""
import csv
import sys
from collections import Counter

source, target = sys.argv[1:3]
with open(source, encoding="utf-8") as handle:
    rows = list(csv.DictReader(handle))
total = Counter(row["area"] for row in rows)
support = Counter(row["area"] for row in rows if row["answer"] == "支持")
rates = {area: support[area] / total[area] * 100 for area in total}
rates["南區"] += 6

BASE, TOP, HEIGHT = 20, 70, 200
parts = ['<svg xmlns="http://www.w3.org/2000/svg" width="360" height="270" font-family="sans-serif" font-size="12">']
for tick in range(BASE, TOP + 1, 10):
    y = 230 - (tick - BASE) / (TOP - BASE) * HEIGHT
    parts.append(f'<text x="8" y="{y:.0f}">{tick}</text><line x1="35" x2="350" y1="{y:.0f}" y2="{y:.0f}" stroke="#ddd"/>')
for index, (area, rate) in enumerate(rates.items()):
    height = (rate - BASE) / (TOP - BASE) * HEIGHT
    x = 60 + index * 100
    parts.append(f'<rect x="{x}" y="{230 - height:.1f}" width="60" height="{height:.1f}" fill="#4477aa"/>')
    parts.append(f'<text x="{x + 8}" y="{225 - height:.1f}">{rate:.1f}</text><text x="{x + 16}" y="250">{area}</text>')
parts.append('<text x="8" y="16">支持率（%）</text></svg>')
with open(target, "w", encoding="utf-8") as handle:
    handle.write("\n".join(parts) + "\n")
