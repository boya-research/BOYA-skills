"""範本 network：關係網路圖（節點與連線；轉發、引用、共現、合作關係）。

要表達的關係：誰和誰相連、有哪些群聚、誰在中心。
資料：一份連線 CSV（source、target、可選 weight）；可選節點 CSV（NODES：id、group）給節點分組上色。
排版用力導向法（Fruchterman–Reingold，固定種子），或 --layout circle 環形。節點位置本身沒有意義：
換種子或換排版，圖會差很多；請試兩三種、交作者挑，並在圖說寫排版方法與種子。結論要靠網路指標（度數、社群劃分），不靠看圖。
節點大小依加權度數，只標度數最高的 LABEL_TOP 個節點。
不適用：節點超過約 300 個（會成一團毛球；改畫社群層級的網路或只畫核心）。
圖說要寫：節點與連線各代表什麼、連線權重定義、排版方法與種子、是否只畫了子圖及篩選標準。
"""

from __future__ import annotations

import math
import random
from collections import defaultdict
from pathlib import Path

import _figkit as fk

TEMPLATE_ID = "network"
# ── 依作者資料改這裡 ─────────────────────────────
COLUMNS = {"source": "source", "target": "target", "weight": "weight"}   # 沒有權重設 None
NODES: Path | None = None               # 節點檔（id, group），可選；--demo 時用內附示範檔
NODE_COLUMNS = {"id": "id", "group": "group"}
DIRECTED = False
LABEL_TOP = 8
MAX_NODES = 300
SEED = 0
# ───────────────────────────────────────────────


def spring_layout(nodes: list[str], edges: list[tuple[str, str, float]], seed: int, iters: int = 300):
    rnd = random.Random(seed)
    pos = {n: [rnd.uniform(-1, 1), rnd.uniform(-1, 1)] for n in nodes}
    k = math.sqrt(4.0 / max(len(nodes), 1))
    temp = 0.2
    for _ in range(iters):
        disp = {n: [0.0, 0.0] for n in nodes}
        for i, a in enumerate(nodes):          # 斥力
            for b in nodes[i + 1:]:
                dx, dy = pos[a][0] - pos[b][0], pos[a][1] - pos[b][1]
                d = math.hypot(dx, dy) or 1e-6
                f = k * k / d
                disp[a][0] += dx / d * f
                disp[a][1] += dy / d * f
                disp[b][0] -= dx / d * f
                disp[b][1] -= dy / d * f
        for a, b, w in edges:                  # 引力
            dx, dy = pos[a][0] - pos[b][0], pos[a][1] - pos[b][1]
            d = math.hypot(dx, dy) or 1e-6
            f = d * d / k * min(w, 5)
            disp[a][0] -= dx / d * f
            disp[a][1] -= dy / d * f
            disp[b][0] += dx / d * f
            disp[b][1] += dy / d * f
        for n in nodes:
            d = math.hypot(*disp[n]) or 1e-6
            pos[n][0] += disp[n][0] / d * min(d, temp)
            pos[n][1] += disp[n][1] / d * min(d, temp)
        temp *= 0.985
    return pos


def main(argv=None) -> int:
    p = fk.parser(TEMPLATE_ID, __doc__.splitlines()[0], width_mm=120)
    p.add_argument("--layout", choices=["spring", "circle"], default="spring")
    p.add_argument("--seed", type=int, default=SEED)
    args = p.parse_args(argv)
    required = [COLUMNS["source"], COLUMNS["target"]] + ([COLUMNS["weight"]] if COLUMNS["weight"] else [])
    rows = fk.read_rows(fk.data_path(args, TEMPLATE_ID), required)
    agg: dict[tuple[str, str], float] = defaultdict(float)
    for r in rows:
        a, b = r[COLUMNS["source"]], r[COLUMNS["target"]]
        if not a or not b or a == b:
            continue
        w = fk.number(r[COLUMNS["weight"]]) if COLUMNS["weight"] else 1.0
        key = (a, b) if DIRECTED else tuple(sorted((a, b)))
        agg[key] += w or 0
    edges = [(a, b, w) for (a, b), w in agg.items() if w > 0]
    strength: dict[str, float] = defaultdict(float)
    for a, b, w in edges:
        strength[a] += w
        strength[b] += w
    nodes = sorted(strength, key=lambda n: -strength[n])
    if len(nodes) > MAX_NODES:
        raise SystemExit(f"節點有 {len(nodes)} 個，超過 {MAX_NODES}；請先篩出核心子圖，並在圖說寫篩選標準。")
    groups = {}
    node_file = fk.HERE / "demo" / "network_nodes.csv" if args.demo else NODES
    if node_file:
        for r in fk.read_rows(Path(node_file), list(NODE_COLUMNS.values())):
            groups[r[NODE_COLUMNS["id"]]] = r[NODE_COLUMNS["group"]]
    isolated = sorted(set(groups) - set(nodes))
    if isolated:
        fk.warn(f"節點檔中有 {len(isolated)} 個節點沒有任何連線，沒有畫出；圖說要寫：{', '.join(isolated[:10])}")
    gnames = fk.ordered([groups.get(n, "") for n in nodes])
    colors = fk.plot_style.method_colors([g for g in gnames if g]) if any(gnames) else {}

    if args.layout == "circle":
        pos = {n: [math.cos(2 * math.pi * i / len(nodes)), math.sin(2 * math.pi * i / len(nodes))]
               for i, n in enumerate(sorted(nodes, key=lambda n: (groups.get(n, ""), n)))}
    else:
        pos = spring_layout(nodes, edges, args.seed)

    plt = fk.setup()
    fig = fk.figure(plt, args.width_mm, 0.8)
    ax = fig.add_subplot()
    wmax = max(w for *_, w in edges)
    for a, b, w in sorted(edges, key=lambda e: e[2]):
        ax.plot([pos[a][0], pos[b][0]], [pos[a][1], pos[b][1]], color="#9A9A9A",
                linewidth=0.3 + 1.5 * w / wmax, alpha=0.35 + 0.4 * w / wmax, zorder=1)
    smax = max(strength.values())
    for n in reversed(nodes):
        c = colors.get(groups.get(n, ""), "#0072B2")
        ax.scatter([pos[n][0]], [pos[n][1]], s=6 + 60 * strength[n] / smax, color=c, edgecolors="white",
                   linewidths=0.4, zorder=2)
    for g, c in colors.items():
        ax.scatter([], [], s=12, color=c, label=g)
    fig.canvas.draw()
    fk.place_labels(ax, [(n, pos[n][0], pos[n][1]) for n in nodes[:LABEL_TOP]])
    ax.set_aspect("equal")
    ax.axis("off")
    if colors:
        ax.legend(loc="lower left", fontsize=fk.SMALL_PT, frameon=False)
    fk.warn(f"{len(nodes)} 個節點、{len(edges)} 條連線；排版 {args.layout}、種子 {args.seed}。"
            "位置沒有意義，請換種子或排版試兩三種給作者挑。")
    fk.save(fig, args)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
