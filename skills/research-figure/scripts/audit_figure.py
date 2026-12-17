#!/usr/bin/env python3
"""檢查成品 PDF 圖：文字重疊、文字超出頁面、縮到最終寬度後字太小、字型未嵌入或為 Type 3、
點陣圖、四周空白、圖中字比圖說小太多。

借鑑 nature-skills 的 nature-figure 檢查腳本（Apache-2.0），原創重寫、大幅縮小；點陣圖、空白與
圖說字級三項依 zlab figure-guide 的規則思路原創實作（只借思路）。從 PDF 讀幾何，
Python 與 R 畫的圖都能查。幾何判斷是純 Python；讀 PDF 需要 PyMuPDF（`pip install pymupdf`），
用到時才載入。

用法：
  python3 audit_figure.py fig.pdf --final-width-mm 85 --min-font-pt 6
  python3 audit_figure.py fig.pdf --final-width-mm 85 --caption-pt 8   # 另比對圖說字級
  python3 audit_figure.py photo_grid.pdf --photo                        # 照片或樣本影像圖
  python3 audit_figure.py --self-test

結果分兩級：
  必改：文字互相重疊、文字超出頁面、字太小、字型未嵌入、整張圖主要是點陣圖（RASTER_FIGURE，
        加 --photo 時降為請看一眼）、圖中字明顯小於圖說（FONT_BELOW_CAPTION，給 --caption-pt 才查）
  請看一眼：文字與頁緣太近、Type 3 字型、局部嵌入點陣圖（RASTER_IMAGE）、四周空白過多（WHITESPACE）
工具只看幾何與字型，不判斷圖的內容是否正確。
"""

from __future__ import annotations

import argparse
import json
import sys
from itertools import combinations
from pathlib import Path

Rect = tuple[float, float, float, float]


def area(r: Rect) -> float:
    return max(0.0, r[2] - r[0]) * max(0.0, r[3] - r[1])


def intersection(a: Rect, b: Rect) -> float:
    return area((max(a[0], b[0]), max(a[1], b[1]), min(a[2], b[2]), min(a[3], b[3])))


def audit_geometry(page: Rect, texts: list[dict], scale: float = 1.0, min_font_pt: float = 6.0,
                   overlap_ratio: float = 0.15, margin_pt: float = 1.0) -> list[dict]:
    """texts: [{"text", "bbox": Rect, "size": 字級 pt}]；scale＝最終寬度／頁寬。"""
    findings = []
    boxes = [t for t in texts if t["text"].strip() and area(t["bbox"]) > 0]
    # 數學重音（如 \hat{y} 的 ˆ）本來就疊在字母上，不算重疊
    accents = set("ˆ˜¯˙´`¨ˇ˘˚′″^~→⃗")
    overlap_boxes = [t for t in boxes if not (len(t["text"].strip()) == 1 and t["text"].strip() in accents)]
    for a, b in combinations(overlap_boxes, 2):
        inter = intersection(a["bbox"], b["bbox"])
        if inter and inter / min(area(a["bbox"]), area(b["bbox"])) > overlap_ratio:
            findings.append({"level": "必改", "code": "TEXT_OVERLAP", "detail": f"「{a['text']}」與「{b['text']}」重疊"})
    for t in boxes:
        x0, y0, x1, y1 = t["bbox"]
        if x0 < page[0] or y0 < page[1] or x1 > page[2] or y1 > page[3]:
            findings.append({"level": "必改", "code": "TEXT_CLIPPED", "detail": f"「{t['text']}」超出頁面"})
        elif min(x0 - page[0], y0 - page[1], page[2] - x1, page[3] - y1) < margin_pt:
            findings.append({"level": "請看一眼", "code": "TEXT_NEAR_EDGE", "detail": f"「{t['text']}」貼近頁緣"})
    # 留 0.05 pt 容差：PDF 讀出的字級常有 5.99 這類捨入，不該把剛好等於門檻的字判成太小
    small = [(t["size"] * scale, t["text"].strip()) for t in boxes if t["size"] * scale < min_font_pt - 0.05]
    if small:
        smallest = min(size for size, _ in small)
        examples = "、".join(f"「{text}」" for _, text in small[:3])
        findings.append({"level": "必改", "code": "FONT_TOO_SMALL", "count": len(small),
                         "detail": f"{len(small)} 段文字縮到最終寬度後小於 {min_font_pt} pt，最小約 {smallest:.1f} pt，例如 {examples}"})
    return findings


def audit_fonts(fonts: list[tuple]) -> list[dict]:
    """fonts：PyMuPDF page.get_fonts() 的結果 (xref, ext, type, basefont, name, encoding)。"""
    findings = []
    for _xref, ext, ftype, basefont, *_ in fonts:
        if ext == "n/a":
            findings.append({"level": "必改", "code": "FONT_NOT_EMBEDDED", "detail": f"字型 {basefont} 未嵌入"})
        if ftype == "Type3":
            findings.append({"level": "請看一眼", "code": "TYPE3_FONT", "detail": f"字型 {basefont} 是 Type 3，部分期刊不收"})
    return findings


def audit_caption_ratio(texts: list[dict], scale: float, caption_pt: float, ratio: float = 0.75) -> list[dict]:
    """圖中文字縮到最終寬度後，不應明顯小於圖說字級（預設低於圖說的 75% 算明顯）。"""
    limit = caption_pt * ratio
    small = [(t["size"] * scale, t["text"].strip()) for t in texts
             if t["text"].strip() and t["size"] * scale < limit - 0.05]
    if not small:
        return []
    smallest = min(size for size, _ in small)
    examples = "、".join(f"「{text}」" for _, text in small[:3])
    return [{"level": "必改", "code": "FONT_BELOW_CAPTION", "count": len(small),
             "detail": f"{len(small)} 段文字約 {smallest:.1f} pt，小於圖說 {caption_pt} pt 的 {ratio:.0%}"
                       f"（{limit:.1f} pt），例如 {examples}；圖中字可略大於圖說，不宜明顯更小"}]


def audit_rasters(page: Rect, images: list[Rect], photo: bool = False, figure_ratio: float = 0.5,
                  ignore_ratio: float = 0.05) -> list[dict]:
    """images：頁面上點陣圖的位置。單張蓋住頁面一半以上，多半是整張圖被存成 PNG 再包成 PDF；
    每張都小於頁面 5% 的（色條漸層、小圖示）是常態，不提醒。"""
    page_area = area(page)
    if not images or page_area <= 0:
        return []
    shares = [intersection(page, r) / page_area for r in images]
    coverage = max(shares)
    if coverage < ignore_ratio:
        return []
    if coverage >= figure_ratio:
        if photo:
            return [{"level": "請看一眼", "code": "RASTER_FIGURE",
                     "detail": f"點陣圖佔頁面 {coverage:.0%}；已標為照片類圖，請確認解析度足夠（常見要求 300 dpi 以上）"}]
        return [{"level": "必改", "code": "RASTER_FIGURE",
                 "detail": f"整張圖主要是點陣圖（佔頁面 {coverage:.0%}），放大會糊、文字不能選取。"
                           "數據圖與示意圖請從繪圖程式直接存成 PDF；HTML 畫的圖用瀏覽器直接列印成 PDF，"
                           "不要先存 PNG 再轉。若本來就是照片、樣本影像或標誌，加 --photo 重跑"}]
    big = sum(1 for share in shares if share >= ignore_ratio)
    return [{"level": "請看一眼", "code": "RASTER_IMAGE", "count": big,
             "detail": f"圖中有 {big} 張點陣圖（最大佔頁面 {coverage:.0%}）；若是曲線、長條或文字被存成點陣，請改用向量輸出"}]


def visible_drawing(fill, stroke, rect: Rect, page: Rect) -> bool:
    """排除看不見的圖形：沒有框線且填白（或無填色），以及蓋滿整頁的背景。"""
    def white(color) -> bool:
        return color is not None and all(v >= 0.99 for v in color)

    if stroke is None and (fill is None or white(fill)):
        return False
    if area(page) and intersection(page, rect) / area(page) >= 0.98 and stroke is None:
        return False
    return area(rect) > 0 or (rect[2] - rect[0]) > 0 or (rect[3] - rect[1]) > 0


def audit_whitespace(page: Rect, content: list[Rect], scale: float = 1.0, ratio: float = 0.05,
                     min_mm: float = 2.0) -> list[dict]:
    """content：所有看得見的文字、圖形、影像外框。某一側空白超過該邊長的 ratio 且大於 min_mm 就提醒裁切。"""
    boxes = [r for r in content if r[2] >= r[0] and r[3] >= r[1]]
    if not boxes:
        return []
    x0 = max(page[0], min(r[0] for r in boxes))
    y0 = max(page[1], min(r[1] for r in boxes))
    x1 = min(page[2], max(r[2] for r in boxes))
    y1 = min(page[3], max(r[3] for r in boxes))
    width, height = page[2] - page[0], page[3] - page[1]
    sides = {"左": (x0 - page[0], width), "右": (page[2] - x1, width),
             "上": (y0 - page[1], height), "下": (page[3] - y1, height)}
    wide = []
    for name, (gap, length) in sides.items():
        gap_mm = gap * scale / 72 * 25.4
        if length > 0 and gap / length > ratio and gap_mm > min_mm:
            wide.append(f"{name}側約 {gap_mm:.1f} mm")
    if not wide:
        return []
    return [{"level": "請看一眼", "code": "WHITESPACE",
             "detail": "四周空白偏多（以最終尺寸計）：" + "、".join(wide) +
                       "。matplotlib 存檔加 bbox_inches='tight'，其他來源可用 pdfcrop 裁掉，讓圖用滿欄寬"}]


def audit_pdf(path: Path, final_width_mm: float | None, min_font_pt: float, caption_pt: float | None = None,
              caption_ratio: float = 0.75, photo: bool = False, whitespace_ratio: float = 0.05) -> dict:
    try:
        import pymupdf  # type: ignore
    except ImportError:
        try:
            import fitz as pymupdf  # type: ignore
        except ImportError as exc:
            raise SystemExit("需要 PyMuPDF：pip install pymupdf") from exc
    doc = pymupdf.open(str(path))
    pages = []
    for number, page in enumerate(doc, 1):
        rect = tuple(page.rect)
        scale = (final_width_mm / 25.4 * 72) / (rect[2] - rect[0]) if final_width_mm else 1.0
        texts = []
        for block in page.get_text("dict")["blocks"]:
            for line in block.get("lines", []):
                for span in line.get("spans", []):
                    texts.append({"text": span["text"], "bbox": tuple(span["bbox"]), "size": span["size"]})
        images = [tuple(info["bbox"]) for info in page.get_image_info()]
        drawings = [tuple(d["rect"]) for d in page.get_drawings()
                    if visible_drawing(d.get("fill"), d.get("color"), tuple(d["rect"]), rect)]
        content = [t["bbox"] for t in texts if t["text"].strip()] + drawings + images
        findings = audit_geometry(rect, texts, scale, min_font_pt) + audit_fonts(page.get_fonts())
        if caption_pt:
            findings += audit_caption_ratio(texts, scale, caption_pt, caption_ratio)
        findings += audit_rasters(rect, images, photo) + audit_whitespace(rect, content, scale, whitespace_ratio)
        pages.append({"page": number, "scale_to_final": round(scale, 3), "text_spans": len(texts), "findings": findings})
    must = sum(1 for p in pages for f in p["findings"] if f["level"] == "必改")  # 每類問題每頁算一項
    return {"file": str(path), "pages": pages, "must_fix": must,
            "note": "只檢查幾何與字型；數據是否正確、圖是否誠實呈現，仍要人看。"}


def self_test() -> None:
    page = (0.0, 0.0, 200.0, 100.0)
    texts = [{"text": "A", "bbox": (10, 10, 30, 20), "size": 8}, {"text": "B", "bbox": (12, 12, 32, 22), "size": 8},
             {"text": "C", "bbox": (190, 50, 210, 60), "size": 8}, {"text": "D", "bbox": (50, 50, 60, 55), "size": 4},
             {"text": "ˆ", "bbox": (50, 49, 55, 53), "size": 8}]
    codes = sorted(f["code"] for f in audit_geometry(page, texts))
    assert codes == ["FONT_TOO_SMALL", "TEXT_CLIPPED", "TEXT_OVERLAP"], codes
    assert [f["code"] for f in audit_fonts([(1, "n/a", "Type1", "Helvetica", "F1", "")])] == ["FONT_NOT_EMBEDDED"]
    assert [f["code"] for f in audit_caption_ratio([{"text": "tick", "size": 6}], 1.0, 9)] == ["FONT_BELOW_CAPTION"]
    assert audit_caption_ratio([{"text": "tick", "size": 8}], 1.0, 9) == []
    assert [f["level"] for f in audit_rasters(page, [(0, 0, 200, 100)])] == ["必改"]
    assert [f["level"] for f in audit_rasters(page, [(0, 0, 200, 100)], photo=True)] == ["請看一眼"]
    assert [f["code"] for f in audit_rasters(page, [(10, 10, 60, 60)])] == ["RASTER_IMAGE"]
    assert audit_rasters(page, [(10, 10, 20, 20)]) == []
    assert [f["code"] for f in audit_whitespace(page, [(60, 5, 195, 95)])] == ["WHITESPACE"]
    assert audit_whitespace(page, [(2, 2, 198, 98)]) == []
    assert not visible_drawing((1.0, 1.0, 1.0), None, page, page)
    assert visible_drawing(None, (0.0, 0.0, 0.0), (10, 10, 50, 10), page)
    print("self-test passed")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("pdf", nargs="?", type=Path)
    parser.add_argument("--final-width-mm", type=float, help="圖在論文中的最終寬度（例如單欄 85 mm）")
    parser.add_argument("--min-font-pt", type=float, default=6.0)
    parser.add_argument("--caption-pt", type=float, help="論文圖說字級（例如 8 或 9）；給了才比對圖中字是否明顯小於圖說")
    parser.add_argument("--caption-ratio", type=float, default=0.75, help="圖中字低於圖說字級的這個比例算明顯太小")
    parser.add_argument("--photo", action="store_true", help="照片或樣本影像圖：整張點陣圖降為請看一眼")
    parser.add_argument("--whitespace-ratio", type=float, default=0.05, help="某側空白超過該邊長的比例就提醒裁切")
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        self_test()
        return 0
    if not args.pdf:
        parser.error("需要 PDF 路徑")
    result = audit_pdf(args.pdf, args.final_width_mm, args.min_font_pt, args.caption_pt,
                       args.caption_ratio, args.photo, args.whitespace_ratio)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 1 if result["must_fix"] else 0


if __name__ == "__main__":
    sys.exit(main())
