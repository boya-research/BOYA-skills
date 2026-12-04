#!/usr/bin/env python3
"""全文一致性掃描（標準庫、唯讀、只報告）。

子命令：
  numbers  FILE...                     列出文稿中的數字與上下文位置
  compare  --results CSV FILE...       找出文稿中在申報結果裡找不到的數字
  bibtex   BIB [--tex FILE...]         檢查重複鍵、缺欄位、重複 DOI／標題、引用與書目對不上

「找不到」只代表這份申報結果裡沒有，不代表數字錯；最後判斷由作者回原始結果確認。
"""

from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
from pathlib import Path

NUMBER = re.compile(r"(?<![\w.])([-+−]?\d{1,3}(?:,\d{3})+(?:\.\d+)?|[-+−]?\d+(?:\.\d+)?)(\s?\\?%)?")
TEX_COMMENT = re.compile(r"(?<!\\)%.*$")
CITE = re.compile(r"\\(?:cite|citep|citet|citealp|citeauthor|citeyear|parencite|textcite|autocite)\*?(?:\[[^\]]*\])*\{([^}]*)\}")
BIB_ENTRY = re.compile(r"@(\w+)\s*\{\s*([^,\s]+)\s*,", re.IGNORECASE)
REQUIRED = {"author", "title", "year"}
SKIP_TYPES = {"comment", "string", "preamble"}


def read_text(path: Path) -> list[str]:
    lines = path.read_text(encoding="utf-8-sig").splitlines()
    if path.suffix == ".tex":
        lines = [TEX_COMMENT.sub("", line) for line in lines]
    return lines


def to_decimal(token: str) -> Decimal | None:
    cleaned = token.replace(",", "").replace("−", "-").strip()
    try:
        return Decimal(cleaned)
    except InvalidOperation:
        return None


def extract_numbers(paths: list[Path]) -> list[dict]:
    found = []
    for path in paths:
        for lineno, line in enumerate(read_text(path), 1):
            for match in NUMBER.finditer(line):
                value = to_decimal(match.group(1))
                if value is None:
                    continue
                start, end = match.span()
                found.append(
                    {
                        "file": str(path),
                        "line": lineno,
                        "text": match.group(0).strip(),
                        "value": str(value),
                        "percent": bool(match.group(2)),
                        "context": line[max(0, start - 40) : end + 40].strip(),
                    }
                )
    return found


def load_results(path: Path) -> list[Decimal]:
    values = []
    with path.open(encoding="utf-8-sig", newline="") as handle:
        for row in csv.reader(handle):
            for cell in row:
                value = to_decimal(cell.strip().rstrip("%"))
                if value is not None:
                    values.append(value)
    return values


def places(value: Decimal) -> int:
    exponent = value.as_tuple().exponent
    return -exponent if isinstance(exponent, int) and exponent < 0 else 0


def matches(number: Decimal, is_percent: bool, results: list[Decimal]) -> bool:
    quantum = Decimal(1).scaleb(-places(number))
    for raw in results:
        candidates = [raw]
        if is_percent:
            candidates.append(raw * 100)
        for candidate in candidates:
            if abs(candidate.quantize(quantum, rounding=ROUND_HALF_UP)) == abs(number):
                return True
    return False


def compare(paths: list[Path], results_path: Path, min_places: int) -> dict:
    results = load_results(results_path)
    unmatched = []
    checked = 0
    for item in extract_numbers(paths):
        number = Decimal(item["value"])
        if places(number) < min_places and not item["percent"]:
            continue
        checked += 1
        if not matches(number, item["percent"], results):
            unmatched.append(item)
    return {"results_file": str(results_path), "checked": checked, "not_found_in_results": unmatched}


def parse_bib(path: Path) -> list[dict]:
    text = path.read_text(encoding="utf-8-sig")
    entries = []
    heads = list(BIB_ENTRY.finditer(text))
    for index, head in enumerate(heads):
        kind = head.group(1).lower()
        if kind in SKIP_TYPES:
            continue
        body_end = heads[index + 1].start() if index + 1 < len(heads) else len(text)
        body = text[head.end() : body_end]
        fields = {}
        for field in re.finditer(r"(\w+)\s*=\s*(\{(?:[^{}]|\{[^{}]*\})*\}|\"[^\"]*\"|\w+)", body):
            fields[field.group(1).lower()] = field.group(2).strip("{}\"").strip()
        line = text.count("\n", 0, head.start()) + 1
        entries.append({"key": head.group(2), "type": kind, "line": line, "fields": fields})
    return entries


def normalise_title(title: str) -> str:
    return re.sub(r"[^a-z0-9\u4e00-\u9fff]", "", title.lower())


def bibtex(bib_path: Path, tex_paths: list[Path]) -> dict:
    entries = parse_bib(bib_path)
    report: dict = {"bib_file": str(bib_path), "entries": len(entries)}
    seen: dict[str, int] = {}
    duplicates = []
    for entry in entries:
        if entry["key"] in seen:
            duplicates.append({"key": entry["key"], "lines": [seen[entry["key"]], entry["line"]]})
        else:
            seen[entry["key"]] = entry["line"]
    report["duplicate_keys"] = duplicates
    report["missing_fields"] = [
        {"key": e["key"], "line": e["line"], "missing": sorted(REQUIRED - set(e["fields"]))}
        for e in entries
        if REQUIRED - set(e["fields"])
    ]
    for field, normaliser, name in (("doi", str.lower, "duplicate_doi"), ("title", normalise_title, "duplicate_title")):
        groups: dict[str, list[str]] = {}
        for entry in entries:
            value = entry["fields"].get(field)
            if value:
                groups.setdefault(normaliser(value), []).append(entry["key"])
        report[name] = [keys for keys in groups.values() if len(set(keys)) > 1]
    if tex_paths:
        cited: dict[str, list[str]] = {}
        for path in tex_paths:
            for lineno, line in enumerate(read_text(path), 1):
                for match in CITE.finditer(line):
                    for key in match.group(1).split(","):
                        key = key.strip()
                        if key:
                            cited.setdefault(key, []).append(f"{path}:{lineno}")
        keys = {e["key"] for e in entries}
        report["cited_but_missing"] = [{"key": k, "at": v} for k, v in sorted(cited.items()) if k not in keys]
        report["in_bib_not_cited"] = sorted(keys - set(cited))
    return report


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    p_numbers = sub.add_parser("numbers")
    p_numbers.add_argument("files", nargs="+", type=Path)
    p_compare = sub.add_parser("compare")
    p_compare.add_argument("--results", required=True, type=Path)
    p_compare.add_argument("--min-places", type=int, default=1, help="略過小數位少於此數的整數（年份、節號等），百分比不略過")
    p_compare.add_argument("files", nargs="+", type=Path)
    p_bib = sub.add_parser("bibtex")
    p_bib.add_argument("bib", type=Path)
    p_bib.add_argument("--tex", nargs="*", type=Path, default=[])
    args = parser.parse_args()
    try:
        if args.command == "numbers":
            output: object = extract_numbers(args.files)
        elif args.command == "compare":
            output = compare(args.files, args.results, args.min_places)
        else:
            output = bibtex(args.bib, args.tex)
    except (OSError, UnicodeDecodeError) as exc:
        print(f"讀檔失敗：{exc}", file=sys.stderr)
        return 2
    print(json.dumps(output, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
