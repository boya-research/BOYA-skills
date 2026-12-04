#!/usr/bin/env python3
"""把 Markdown 稿編成 Word、LaTeX 或 PDF，並檢查 Word 成品（標準庫＋使用者自備的 Pandoc）。

子命令：
  build  --input paper.md --out paper.docx [--reference-doc ref.docx] [--bib refs.bib]
         [--csl style.csl] [--crossref] [--number-sections] [--three-line-tables] [--dry-run]
         依副檔名決定輸出格式（.docx／.tex／.pdf）；--dry-run 只印出 Pandoc 指令。
  check  paper.docx
         列出字型、表格是否為三線表、分節數、頁碼欄位，供對照學校或期刊規定。

格式規定（字型、字級、行距、頁邊界）放在使用者自己的 reference.docx；本工具不內建任何
學校或期刊的規定。三線表處理只改表格框線，不改內容。
"""

from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

W = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
THICK = '<w:{side} w:val="single" w:sz="12" w:space="0" w:color="000000"/>'
THIN = '<w:bottom w:val="single" w:sz="6" w:space="0" w:color="000000"/>'
NONE_SIDES = ("left", "right", "insideH", "insideV")


def pandoc_command(args: argparse.Namespace) -> list[str]:
    cmd = ["pandoc", str(args.input), "-o", str(args.out), "--standalone"]
    if args.reference_doc:
        cmd += ["--reference-doc", str(args.reference_doc)]
    if args.crossref:
        cmd += ["--filter", "pandoc-crossref"]
    if args.bib:
        cmd += ["--citeproc", "--bibliography", str(args.bib)]
    if args.csl:
        cmd += ["--csl", str(args.csl)]
    if args.number_sections:
        cmd += ["--number-sections"]
    return cmd


def table_borders() -> str:
    parts = [THICK.format(side="top"), THICK.format(side="bottom")]
    parts += [f'<w:{side} w:val="nil"/>' for side in NONE_SIDES]
    return "<w:tblBorders>" + "".join(parts) + "</w:tblBorders>"


def three_line_table(table: str) -> str:
    """一個 <w:tbl> 改成三線表：上下粗線、表頭下細線、其餘無線。"""
    borders = table_borders()
    if re.search(r"<w:tblBorders>.*?</w:tblBorders>", table, re.S):
        table = re.sub(r"<w:tblBorders>.*?</w:tblBorders>", borders, table, count=1, flags=re.S)
    elif "<w:tblPr>" in table:
        table = table.replace("<w:tblPr>", "<w:tblPr>" + borders, 1)
    else:
        table = re.sub(r"(<w:tbl>)", r"\1<w:tblPr>" + borders + "</w:tblPr>", table, count=1)
    table = re.sub(r"<w:tcBorders>.*?</w:tcBorders>", "", table, flags=re.S)
    first_row = re.search(r"<w:tr[ >].*?</w:tr>", table, re.S)
    if first_row:
        row = first_row.group(0)

        def add_bottom(cell: re.Match) -> str:
            text = cell.group(0)
            if "<w:tcPr>" in text:
                return text.replace("<w:tcPr>", "<w:tcPr><w:tcBorders>" + THIN + "</w:tcBorders>", 1)
            return re.sub(r"(<w:tc>)", r"\1<w:tcPr><w:tcBorders>" + THIN + "</w:tcBorders></w:tcPr>", text, count=1)

        new_row = re.sub(r"<w:tc>.*?</w:tc>", add_bottom, row, flags=re.S)
        table = table.replace(row, new_row, 1)
    return table


def rewrite_docx(path: Path, transform) -> None:
    with tempfile.TemporaryDirectory() as tmp:
        out = Path(tmp) / path.name
        with zipfile.ZipFile(path) as src, zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as dst:
            for item in src.infolist():
                data = src.read(item.filename)
                if item.filename == "word/document.xml":
                    data = transform(data.decode("utf-8")).encode("utf-8")
                dst.writestr(item, data)
        shutil.copyfile(out, path)


def apply_three_line(xml: str) -> str:
    return re.sub(r"<w:tbl>.*?</w:tbl>", lambda m: three_line_table(m.group(0)), xml, flags=re.S)


def check_docx(path: Path) -> dict:
    with zipfile.ZipFile(path) as archive:
        names = archive.namelist()
        document = archive.read("word/document.xml").decode("utf-8")
        styles = archive.read("word/styles.xml").decode("utf-8") if "word/styles.xml" in names else ""
        footers = "".join(archive.read(n).decode("utf-8") for n in names if re.match(r"word/footer\d*\.xml$", n))
    fonts = sorted(set(re.findall(r'w:(?:ascii|eastAsia|hAnsi)="([^"]+)"', styles + document)))
    tables = re.findall(r"<w:tbl>.*?</w:tbl>", document, re.S)
    three_line = 0
    for table in tables:
        borders = re.search(r"<w:tblBorders>(.*?)</w:tblBorders>", table, re.S)
        if borders and all(f'<w:{s} w:val="nil"/>' in borders.group(1) for s in ("insideH", "insideV")) and "<w:top " in borders.group(1):
            three_line += 1
    return {
        "file": str(path),
        "fonts_declared": fonts,
        "tables": len(tables),
        "three_line_tables": three_line,
        "sections": max(1, document.count("<w:sectPr")),
        "page_number_field": bool(re.search(r"PAGE\b", footers)),
        "note": "只列出成品的實際設定；是否合規請對照學校或期刊的書面規定逐項確認。",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    b = sub.add_parser("build")
    b.add_argument("--input", required=True, type=Path)
    b.add_argument("--out", required=True, type=Path)
    b.add_argument("--reference-doc", type=Path)
    b.add_argument("--bib", type=Path)
    b.add_argument("--csl", type=Path)
    b.add_argument("--crossref", action="store_true")
    b.add_argument("--number-sections", action="store_true")
    b.add_argument("--three-line-tables", action="store_true")
    b.add_argument("--dry-run", action="store_true")
    c = sub.add_parser("check")
    c.add_argument("docx", type=Path)
    args = parser.parse_args()

    if args.command == "check":
        print(json.dumps(check_docx(args.docx), ensure_ascii=False, indent=2))
        return 0

    cmd = pandoc_command(args)
    if args.dry_run:
        print(" ".join(cmd))
        return 0
    if shutil.which("pandoc") is None:
        print("找不到 pandoc，請先安裝 Pandoc（需要交叉引用時另裝 pandoc-crossref）。", file=sys.stderr)
        return 2
    completed = subprocess.run(cmd, capture_output=True, text=True)
    if completed.returncode != 0:
        print(completed.stderr, file=sys.stderr)
        return completed.returncode
    if args.three_line_tables and args.out.suffix.lower() == ".docx":
        rewrite_docx(args.out, apply_three_line)
    if args.out.suffix.lower() == ".docx":
        print(json.dumps(check_docx(args.out), ensure_ascii=False, indent=2))
    else:
        print(f"已輸出 {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
