#!/usr/bin/env python3
"""產生範本的示範資料（全部是亂數造的，只用來看版面，不代表任何真實研究）。

固定亂數種子，重跑結果相同。Boya 原創（MIT）。
用法：python make_demo.py   # 覆寫本資料夾的 *.csv
"""

from __future__ import annotations

import csv
import math
import random
from pathlib import Path

HERE = Path(__file__).resolve().parent


def write(name: str, header: list[str], rows: list[list]) -> None:
    with open(HERE / f"{name}.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)


def main() -> None:
    rnd = random.Random(20261208)
    r2 = lambda x: round(x, 2)  # noqa: E731

    rows = []
    for method, base in [("Ours", 3.0), ("Baseline A", 0.0), ("Baseline B", -1.5)]:
        for i, (ds, level) in enumerate([("D1", 82), ("D2", 74), ("D3", 68), ("D4", 77)]):
            for seed in range(5):
                rows.append([method, ds, seed, r2(level + base - i * 0.3 + rnd.gauss(0, 1.2))])
    write("dot_ci", ["method", "dataset", "seed", "score"], rows)

    rows = []
    for g, mu, n in [("Control", 420, 12), ("Low dose", 395, 14), ("High dose", 360, 13)]:
        rows += [[g, r2(rnd.gauss(mu, 28))] for _ in range(n)]
    write("box_points", ["group", "value"], rows)

    rows = []
    for g in ["Site A", "Site B", "Site C"]:
        for _ in range(90):
            if g == "Site B":
                v = rnd.gauss(2.2, 0.45) if rnd.random() < 0.5 else rnd.gauss(4.1, 0.5)
            else:
                v = rnd.gauss(3.0 if g == "Site A" else 3.6, 0.7)
            rows.append([g, r2(v)])
    write("violin_points", ["group", "value"], rows)

    rows = []
    for method, gain in [("Ours", 1.0), ("Baseline A", 0.8), ("Baseline B", 0.6)]:
        for size in [100, 300, 1000, 3000, 10000, 30000, 100000]:
            for seed in range(5):
                score = 40 + gain * 9 * math.log10(size) + rnd.gauss(0, 1.5)
                rows.append([method, size, seed, r2(score)])
    write("line_band", ["method", "size", "seed", "score"], rows)

    rows = []
    for i in range(14):
        before = rnd.gauss(55, 9)
        rows += [[f"P{i + 1:02d}", "Before", r2(before)], [f"P{i + 1:02d}", "After", r2(before + rnd.gauss(4, 5))]]
    write("paired_slope", ["subject", "condition", "value"], rows)

    rows = []
    for lr in ["1e-4", "3e-4", "1e-3", "3e-3"]:
        for wd in ["0", "1e-4", "1e-3", "1e-2"]:
            peak = -abs(math.log10(float(lr)) + 3.2) * 6 - abs(math.log10(float(wd) + 1e-5) + 3.5) * 2
            rows.append([lr, wd, r2(80 + peak + rnd.gauss(0, 0.6))])
    write("heatmap", ["lr", "weight_decay", "score"], rows)

    rows = []
    for name, cost, score in [("Ours", 12, 81.5), ("Ours-small", 4, 78.2), ("A", 20, 80.1), ("B", 6, 75.0),
                              ("C", 35, 81.0), ("D", 9, 79.0), ("E", 2, 70.3), ("F", 15, 76.4)]:
        rows.append([name, cost, r2(score + rnd.gauss(0, 0.2))])
    write("tradeoff_frontier", ["method", "gpu_hours", "score"], rows)

    levels = ["非常不同意", "不同意", "普通", "同意", "非常同意"]
    rows = []
    for item, tilt in [("課程內容有幫助", 0.9), ("作業份量合理", -0.4), ("老師回饋及時", 0.5),
                       ("願意推薦給同學", 0.2), ("線上平台好用", -0.8)]:
        weights = [math.exp(-((k - 2 - tilt * 1.5) ** 2) / 2.5) for k in range(5)]
        total = 120
        counts = [round(total * w / sum(weights)) for w in weights]
        rows += [[item, lv, c] for lv, c in zip(levels, counts)]
    write("likert_diverging", ["item", "response", "count"], rows)

    rows = [[code, n, 24] for code, n in [("時間壓力", 19), ("同儕支持", 15), ("家庭期待", 13), ("經濟負擔", 11),
                                          ("師生關係", 9), ("數位工具", 6), ("宿舍環境", 3)]]
    write("ranked_dot", ["code", "mentioned", "total"], rows)

    rows = []
    for variant, delta in [("Full", 0), ("w/o encoder B", -2.1), ("w/o fusion", -3.4),
                           ("w/o pretraining", -5.2), ("w/o augmentation", -0.6)]:
        for seed in range(5):
            rows.append([variant, seed, r2(80 + delta + rnd.gauss(0, 0.8))])
    write("ablation_delta", ["variant", "seed", "score"], rows)

    rows = []
    cats = ["Metro", "Bus", "Bicycle", "Car", "Other"]
    for g in ["District 1", "District 2", "District 3", "District 4", "District 5", "District 6"]:
        w = [rnd.uniform(0.2, 1.0) for _ in cats[:-1]] + [0.12]
        rows += [[g, c, int(300 * x / sum(w))] for c, x in zip(cats, w)]
    write("stacked_share", ["group", "category", "count"], rows)

    # 以下為第二批範本（新函式內另用獨立種子，不影響上面各檔）
    more(random.Random(20261209))
    third(random.Random(20261210))
    fourth(random.Random(20261211))


def more(rnd: random.Random) -> None:
    r3 = lambda x: round(x, 3)  # noqa: E731
    rows = []
    for section, labels in [("Primary", ["Comparison A", "Comparison B", "Comparison C"]),
                            ("Descriptive", ["Comparison D", "Comparison E", "Comparison F"])]:
        for i, lab in enumerate(labels):
            for g, shift in [("Labeler 1", 0.0), ("Labeler 2", 0.01)]:
                est = rnd.uniform(-0.08, 0.02) + shift
                half = rnd.uniform(0.01, 0.03)
                rows.append([section, lab, g, r3(est), r3(est - half), r3(est + half)])
    write("forest", ["section", "label", "labeler", "estimate", "lower", "upper"], rows)

    rows = []
    for lab in ["Labeler 1", "Labeler 2"]:
        for cond, gain in [("Condition A", 0.10), ("Condition B", -0.04)]:
            for _ in range(60):
                base = rnd.uniform(0.15, 0.45)
                rows.append([lab, cond, r3(base), r3(max(0.02, base + gain + rnd.gauss(0, 0.07)))])
    write("scatter_diagonal", ["labeler", "condition", "baseline", "simulated"], rows)

    rows = []
    for panel, mu in [("Event 1", 0.06), ("Event 2", 0.05), ("Event 3", 0.08)]:
        rows += [[panel, r3(abs(rnd.gauss(mu, 0.02)))] for _ in range(1000)]
    write("null_distribution", ["panel", "null_value"], rows)

    rows = []
    dims = ["Economy", "Security", "Diplomacy", "Technology", "Public health", "No dimension"]
    for comm in ["Community A", "Community B", "Community C"]:
        real = [rnd.uniform(2, 30) for _ in dims]
        sim = [max(0.5, x + rnd.gauss(0, 7)) for x in real]
        for src, vals in [("Real", real), ("Simulated", sim)]:
            total = sum(vals)
            rows += [[comm, d, src, round(100 * v / total, 1)] for d, v in zip(dims, vals)]
    write("dumbbell", ["community", "dimension", "source", "share"], rows)


def third(rnd: random.Random) -> None:
    r3 = lambda x: round(x, 3)  # noqa: E731
    rows = []
    for t in range(-5, 7):
        est = 0.0 if t == -1 else (rnd.gauss(0, 0.02) if t < 0 else 0.08 * (1 - math.exp(-(t + 1) / 2)) + rnd.gauss(0, 0.015))
        half = 0 if t == -1 else 0.035
        rows.append([t, r3(est), "" if t == -1 else r3(est - half), "" if t == -1 else r3(est + half)])
    write("event_study", ["rel_time", "estimate", "lower", "upper"], rows)

    rows = []
    for g, base, jump in [("Treated cities", 12, 9), ("Comparison cities", 11, 1)]:
        for m in range(18):
            month = f"{2023 + (m + 6) // 12}-{(m + 6) % 12 + 1:02d}-01"
            after = m >= 12
            rows.append([month, g, round(base + 0.3 * m + (jump if after else 0) + rnd.gauss(0, 0.8), 2)])
    write("trend_events", ["month", "group", "value"], rows)

    rows = []
    for k in range(25):
        age = 18 + k * 2.5
        eff = 0.3 - 0.012 * (age - 18)
        half = 0.06 + 0.002 * abs(age - 45)
        rows.append([round(age, 1), r3(eff), r3(eff - half), r3(eff + half)])
    write("effect_curve", ["moderator", "effect", "lower", "upper"], rows)

    rows = []
    for i in range(24):
        se = rnd.uniform(0.05, 0.4)
        eff = 0.25 + rnd.gauss(0, se) + (0.12 if se > 0.3 else 0)
        rows.append([f"Study {i + 1:02d}", r3(eff), r3(se)])
    write("funnel", ["study", "effect", "se"], rows)

    rows = [["2024-01-15", "Draft bill published", "Policy", ""], ["2024-03-01", "Public consultation", "Policy", "2024-04-15"],
            ["2024-03-20", "Protest in capital", "Society", ""], ["2024-05-02", "Bill passed", "Policy", ""],
            ["2024-06-10", "Major media investigation", "Media", ""], ["2024-07-01", "Law in force", "Policy", ""],
            ["2024-09-05", "First court ruling", "Policy", ""], ["2024-10-18", "Survey wave 2", "Society", ""]]
    write("timeline", ["date", "label", "category", "end"], rows)

    rows = []
    for seed in range(3):
        for ep in range(1, 31):
            tr = 2.2 * math.exp(-ep / 7) + 0.25 + rnd.gauss(0, 0.02)
            va = 2.2 * math.exp(-ep / 7) + 0.4 + 0.012 * max(0, ep - 14) + rnd.gauss(0, 0.03)
            rows += [[seed, ep, "train", r3(tr)], [seed, ep, "val", r3(va)]]
    write("training_curves", ["seed", "epoch", "split", "loss"], rows)

    rows = []
    for model, sep in [("Model A", 1.6), ("Model B", 1.0)]:
        for _ in range(600):
            y = 1 if rnd.random() < 0.2 else 0
            rows.append([model, y, r3(1 / (1 + math.exp(-(rnd.gauss(sep if y else 0, 1) - 1.2))))])
    write("roc_pr", ["model", "label", "score"], rows)

    rows = []
    classes = ["Economy", "Security", "Health", "Culture"]
    for t in classes:
        for _ in range(rnd.randint(60, 140)):
            pred = t if rnd.random() < 0.78 else rnd.choice(classes)
            rows.append([t, pred])
    write("confusion_matrix", ["true", "pred"], rows)

    rows = []
    for model, bend in [("Model A", 1.0), ("Model B", 1.6)]:
        for _ in range(1500):
            q = rnd.betavariate(2, 2.5)
            true_p = q ** bend
            rows.append([model, 1 if rnd.random() < true_p else 0, r3(q)])
    write("calibration", ["model", "label", "prob"], rows)

    rows = []
    centers = {"Class A": (0, 0), "Class B": (4, 1), "Class C": (1.5, 4), "Class D": (3, 3)}
    for lab, (cx, cy) in centers.items():
        for _ in range(250):
            rows.append([r3(rnd.gauss(cx, 0.9)), r3(rnd.gauss(cy, 0.9)), lab])
    write("embedding_scatter", ["dim1", "dim2", "label"], rows)

    rows = []
    for g, rate in [("Program", 0.025), ("Usual care", 0.045)]:
        for _ in range(120):
            t = rnd.expovariate(rate)
            c = rnd.uniform(6, 48)
            rows.append([g, round(min(t, c), 1), 1 if t <= c else 0])
    write("survival_km", ["group", "months", "event"], rows)

    rows = []
    for i in range(800):
        fc = rnd.gauss(0, 0.9)
        z = abs(fc) * rnd.uniform(1.0, 4.5)
        pv = min(1.0, math.erfc(z / math.sqrt(2)) * 3)
        rows.append([f"F{i:04d}", r3(fc), f"{pv:.3g}"])
    write("volcano", ["feature", "log2fc", "p_adj"], rows)

    rows = [["Price elasticity", 82, 121, "-0.8 to -0.4"], ["Population growth", 93, 108, "0.5% to 1.5%"],
            ["Income growth", 89, 114, "1% to 3%"], ["Substitution rate", 96, 103, "5% to 15%"],
            ["Adoption lag", 91, 105, "1 to 3 years"], ["Import share", 98, 101, "20% to 30%"]]
    write("tornado", ["parameter", "low", "high", "range"], rows)

    rows = []
    for _ in range(140):
        h = rnd.uniform(2, 25)
        rows.append([round(h, 1), round(min(100, 52 + 1.4 * h + rnd.gauss(0, 8)), 1)])
    write("scatter_regression", ["hours", "score"], rows)

    rows = []
    for _ in range(300):
        trust = rnd.gauss(0, 1)
        use = 0.5 * trust + rnd.gauss(0, 0.9)
        risk = -0.4 * trust + rnd.gauss(0, 0.9)
        lit = 0.3 * use + rnd.gauss(0, 1)
        age = rnd.gauss(0, 1)
        sat = 0.45 * trust - 0.2 * risk + rnd.gauss(0, 0.8)
        rows.append([r3(v) for v in (trust, use, risk, lit, age, sat)])
    write("correlation_matrix", ["trust", "usage", "perceived_risk", "literacy", "age", "satisfaction"], rows)

    rows = []
    for g, mu in [("Control", 1.0), ("Treatment", 0.75)]:
        rows += [[g, r3(rnd.lognormvariate(mu, 0.45))] for _ in range(150)]
    write("ecdf_hist", ["group", "response_time"], rows)

    rows = []
    countries = ["A-land", "B-land", "C-land", "D-land", "E-land", "F-land", "G-land"]
    base = {c: rnd.uniform(50, 80) for c in countries}
    for y in [2016, 2018, 2020, 2022, 2024]:
        for c in countries:
            base[c] += rnd.gauss(0, 4)
            rows.append([c, y, round(base[c], 1)])
    write("rank_change", ["country", "year", "score"], rows)

    rows = [["+ pretraining", 9.4], ["+ encoder B", 4.1], ["+ fusion", 3.6], ["+ augmentation", 1.6], ["− dropout", -0.4]]
    write("waterfall", ["step", "delta"], rows)


def fourth(rnd: random.Random) -> None:
    import json

    # 虛構的 6×5 網格「地區」，不是任何真實地理邊界
    feats, rows = [], []
    for i in range(6):
        for j in range(5):
            rid = f"R{i}{j}"
            x0, y0 = 100 + i * 1.0 + (0.15 if j % 2 else 0), 30 + j * 0.8
            ring = [[x0, y0], [x0 + 0.95, y0], [x0 + 0.95, y0 + 0.75], [x0, y0 + 0.75], [x0, y0]]
            feats.append({"type": "Feature", "properties": {"id": rid, "name": f"Region {rid}"},
                          "geometry": {"type": "Polygon", "coordinates": [ring]}})
            if (i, j) != (5, 4):   # 留一格沒有資料
                rows.append([rid, round(20 + 6 * i + 3 * j + rnd.gauss(0, 4), 1)])
    (HERE / "choropleth_grid.geojson").write_text(json.dumps({"type": "FeatureCollection", "features": feats}),
                                                  encoding="utf-8")
    write("choropleth", ["region", "value"], rows)

    nodes, edges = [], []
    for g, n in [("Group A", 14), ("Group B", 12), ("Group C", 10)]:
        nodes += [(f"{g[-1]}{k:02d}", g) for k in range(n)]
    for a, ga in nodes:
        for b, gb in nodes:
            if a < b and rnd.random() < (0.28 if ga == gb else 0.025):
                edges.append([a, b, rnd.randint(1, 5)])
    write("network", ["source", "target", "weight"], edges)
    write("network_nodes", ["id", "group"], [list(n) for n in nodes])

    rows = []
    cats = ["Support", "Neutral", "Oppose", "No answer"]
    stay = {"Support": 0.7, "Neutral": 0.45, "Oppose": 0.75, "No answer": 0.3}
    for a, n0 in zip(cats, [180, 120, 150, 50]):
        rest = [c for c in cats if c != a]
        left = n0 - round(n0 * stay[a])
        split = [rnd.uniform(0.2, 1) for _ in rest]
        counts = [round(left * x / sum(split)) for x in split]
        rows.append([a, a, round(n0 * stay[a])])
        rows += [[a, b, c] for b, c in zip(rest, counts) if c]
    write("sankey", ["wave1", "wave2", "count"], rows)


if __name__ == "__main__":
    main()
