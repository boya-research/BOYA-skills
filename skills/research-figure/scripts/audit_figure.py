#!/usr/bin/env python3
"""檢查成品 PDF 圖：文字重疊、文字超出頁面、縮到最終寬度後字太小、字型未嵌入或為 Type 3。

借鑑 nature-skills 的 nature-figure 檢查腳本（Apache-2.0），原創重寫、大幅縮小。從 PDF 讀幾何，
Python 與 R 畫的圖都能查。幾何判斷是純 Python；讀 PDF 需要 PyMuPDF（`pip install pymupdf`），
用到時才載入。

用法：
  python3 audit_figure.py fig.pdf --final-width-mm 85 --min-font-pt 6
  python3 audit_figure.py --self-test

結果分兩級：「必改」（文字互相重疊、文字超出頁面、字太小、字型未嵌入）與「請看一眼」
（文字與頁緣太近、Type 3 字型）。工具只看幾何與字型，不判斷圖的內容是否正確。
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


def audit_pdf(path: Path, final_width_mm: float | None, min_font_pt: float) -> dict:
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
        findings = audit_geometry(rect, texts, scale, min_font_pt) + audit_fonts(page.get_fonts())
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
    print("self-test passed")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("pdf", nargs="?", type=Path)
    parser.add_argument("--final-width-mm", type=float, help="圖在論文中的最終寬度（例如單欄 85 mm）")
    parser.add_argument("--min-font-pt", type=float, default=6.0)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        self_test()
        return 0
    if not args.pdf:
        parser.error("需要 PDF 路徑")
    result = audit_pdf(args.pdf, args.final_width_mm, args.min_font_pt)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 1 if result["must_fix"] else 0


if __name__ == "__main__":
    sys.exit(main())
