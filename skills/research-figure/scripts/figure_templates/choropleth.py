"""範本 choropleth：分級設色地圖（各地區的數值），旁邊附排序點圖對照。

要表達的關係：數值在地理上的分布格局，以及各地區的確切高低。
資料：一份 CSV（region＝地區代碼或名稱、value＝數值），加一份作者自己提供的 GeoJSON 邊界檔
（BOUNDARY；FeatureCollection，多邊形或多重多邊形，經緯度座標）。REGION_KEY 指定 GeoJSON 裡對應地區的屬性欄。
本範本不附任何真實邊界資料：邊界檔由作者從官方或有授權的來源取得，來源寫進圖說；在中國大陸等地公開出版地圖，
可能需要使用經審核的標準底圖，以 venue 與當地規定為準，查不到標待補。
分級：預設分位數 5 級（每級地區數相近）；--scheme equal 改等寬。面積大的地區在視覺上權重過大，所以預設附排序點圖。
不適用：數值是總數而地區人口差很多（先換成比率或每千人）。
圖說要寫：數值定義與年份、分級方法與切點、底圖來源與日期、灰色代表無資料。
"""

from __future__ import annotations

import json
import math
from pathlib import Path

import _figkit as fk

TEMPLATE_ID = "choropleth"
# ── 依作者資料改這裡 ─────────────────────────────
COLUMNS = {"region": "region", "value": "value"}
BOUNDARY: Path | None = None        # 作者的 GeoJSON；--demo 時用內附的虛構網格
REGION_KEY = "id"                   # GeoJSON properties 裡對應 region 的欄位
NAME_KEY: str | None = "name"       # 排序點圖顯示用的名稱欄（可 None）
LABELS = {"value": "Value"}
CLASSES = 5
SHOW_RANKED = True
# ───────────────────────────────────────────────


def rings(geometry: dict) -> list[list[tuple[float, float]]]:
    """取出外環（不處理內部的洞，洞會照外環顏色填；有洞的地區請在圖說註明或先處理邊界檔）。"""
    if geometry["type"] == "Polygon":
        return [geometry["coordinates"][0]]
    if geometry["type"] == "MultiPolygon":
        return [poly[0] for poly in geometry["coordinates"]]
    return []


def breaks(values: list[float], k: int, scheme: str) -> list[float]:
    v = sorted(values)
    if scheme == "equal":
        return [v[0] + (v[-1] - v[0]) * i / k for i in range(k + 1)]
    cuts = [v[min(len(v) - 1, round(i * (len(v) - 1) / k))] for i in range(k + 1)]
    return sorted(set(cuts))


def main(argv=None) -> int:
    p = fk.parser(TEMPLATE_ID, __doc__.splitlines()[0], width_mm=170)
    p.add_argument("--scheme", choices=["quantile", "equal"], default="quantile")
    p.add_argument("--boundary", type=Path, help="GeoJSON 邊界檔（覆寫 BOUNDARY）")
    args = p.parse_args(argv)
    boundary = args.boundary or (fk.HERE / "demo" / "choropleth_grid.geojson" if args.demo else BOUNDARY)
    if boundary is None:
        raise SystemExit("請提供邊界檔：--boundary <你的檔案>.geojson（範本不附真實邊界資料）。")
    rows = fk.read_rows(fk.data_path(args, TEMPLATE_ID), list(COLUMNS.values()))
    values = {r[COLUMNS["region"]]: fk.number(r[COLUMNS["value"]]) for r in rows}
    values = {k: v for k, v in values.items() if v is not None}
    features = json.loads(Path(boundary).read_text(encoding="utf-8"))["features"]
    names, shapes = {}, {}
    for f in features:
        key = str(f["properties"].get(REGION_KEY))
        shapes.setdefault(key, []).extend(rings(f["geometry"]))
        names[key] = str(f["properties"].get(NAME_KEY, key)) if NAME_KEY else key
    unmatched = sorted(set(values) - set(shapes))
    if unmatched:
        fk.warn(f"資料裡這些地區在邊界檔找不到，沒有畫上：{', '.join(unmatched[:10])}{'…' if len(unmatched) > 10 else ''}")
    nodata = sorted(set(shapes) - set(values))
    if nodata:
        fk.warn(f"{len(nodata)} 個地區沒有資料，畫成灰色。")
    cuts = breaks(list(values.values()), CLASSES, args.scheme)
    colors = [fk.plot_style._mix(fk.plot_style.lighten("#0072B2", 0.92), "#00304D", i / max(1, len(cuts) - 2))
              for i in range(len(cuts) - 1)]

    def klass(v):
        for i in range(len(cuts) - 1):
            if v <= cuts[i + 1]:
                return i
        return len(cuts) - 2

    plt = fk.setup()
    from matplotlib.collections import PolyCollection
    from matplotlib.patches import Patch

    fig = fk.figure(plt, args.width_mm, 0.55)
    if SHOW_RANKED:
        ax, axr = fig.subplots(1, 2, width_ratios=[2.2, 1])
    else:
        ax = fig.add_subplot()
    lats = [y for rs in shapes.values() for ring in rs for _, y in ring]
    kx = math.cos(math.radians((min(lats) + max(lats)) / 2))   # 簡單等距投影：經度乘 cos(中緯度)
    polys, faces = [], []
    for key, rs in shapes.items():
        for ring in rs:
            polys.append([(x * kx, y) for x, y in ring])
            faces.append(colors[klass(values[key])] if key in values else "#D9D9D9")
    ax.add_collection(PolyCollection(polys, facecolors=faces, edgecolors="white", linewidths=0.3))
    ax.autoscale_view()
    ax.set_aspect("equal")
    ax.axis("off")
    handles = [Patch(color=c, label=f"{cuts[i]:.3g}–{cuts[i + 1]:.3g}") for i, c in enumerate(colors)]
    if nodata:
        handles.append(Patch(color="#D9D9D9", label="no data"))
    ax.legend(handles=handles, title=LABELS["value"], loc="upper left", bbox_to_anchor=(0, 0), ncol=min(4, len(handles)),
              fontsize=fk.SMALL_PT, title_fontsize=fk.SMALL_PT, frameon=False, alignment="left")   # 放在地圖下方，不壓地圖
    if SHOW_RANKED:
        ranked = sorted(values.items(), key=lambda kv: kv[1])
        if len(ranked) > 30:
            fk.warn(f"地區有 {len(ranked)} 個，排序點圖只列最高與最低各 15 個。")
            ranked = ranked[:15] + ranked[-15:]
        for y, (k, v) in enumerate(ranked):
            axr.scatter([v], [y], s=9, color=colors[klass(v)], edgecolors="#555555", linewidths=0.3)
        axr.set_yticks(range(len(ranked)), [names.get(k, k) for k, _ in ranked])
        axr.set_xlabel(LABELS["value"])
        axr.tick_params(axis="y", length=0)
        axr.spines["left"].set_visible(False)
        axr.grid(axis="x", color="#EEEEEE", linewidth=0.5)
    fk.warn(f"分級切點（{args.scheme}）：{', '.join(f'{c:.4g}' for c in cuts)}。圖說請寫底圖來源與日期。")
    fk.save(fig, args)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
