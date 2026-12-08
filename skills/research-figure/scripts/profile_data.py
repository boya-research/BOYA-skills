#!/usr/bin/env python3
"""選圖前先摸清資料：列數、欄位型別、缺值、數值範圍、分組與每組樣本數。

Draft。思路借鑑 vivid-illustration-skill 的「先看資料再選圖」（只借方法，原創撰寫；對方授權禁止衍生作品，
本檔未參考其程式）。只用標準庫讀 CSV／TSV；Excel 先另存成 CSV。

用法：
  python3 profile_data.py results.csv
  python3 profile_data.py results.csv --columns method score seed --group method
  python3 profile_data.py results.csv --json > profile.json

工具只回報資料長什麼樣，不判斷欄位意思：哪一欄是重複次數、是否配對、誤差是標準差還是標準誤，
仍要問作者，不靠欄名猜。
"""

from __future__ import annotations

import argparse
import csv
import json
import math
import sys
from collections import Counter, defaultdict
from pathlib import Path

MISSING = {"", "na", "n/a", "nan", "null", "none", "-"}
SMALL_GROUP = 5


def is_missing(value: str) -> bool:
    return value.strip().lower() in MISSING


def to_float(value: str) -> float | None:
    try:
        return float(value.strip().replace(",", ""))
    except ValueError:
        return None


def quantile(sorted_values: list[float], q: float) -> float:
    """線性內插分位數（與常見統計軟體預設相同的第 7 型）。"""
    if len(sorted_values) == 1:
        return sorted_values[0]
    pos = (len(sorted_values) - 1) * q
    low = math.floor(pos)
    high = math.ceil(pos)
    return sorted_values[low] + (sorted_values[high] - sorted_values[low]) * (pos - low)


def read_rows(path: Path, delimiter: str | None) -> tuple[list[str], list[dict[str, str]]]:
    if path.suffix.lower() in {".xlsx", ".xls"}:
        raise SystemExit("Excel 檔請先另存成 CSV（UTF-8）再跑；本工具只用標準庫。")
    text = path.read_text(encoding="utf-8-sig")
    if delimiter is None:
        delimiter = "\t" if path.suffix.lower() == ".tsv" else ","
    reader = csv.DictReader(text.splitlines(), delimiter=delimiter)
    if not reader.fieldnames:
        raise SystemExit("讀不到欄名：第一列應是欄位名稱。")
    rows = [{k: (v or "") for k, v in row.items() if k is not None} for row in reader]
    return list(reader.fieldnames), rows


def profile_column(values: list[str]) -> dict:
    present = [v for v in values if not is_missing(v)]
    info: dict = {"missing": len(values) - len(present), "distinct": len(set(present))}
    numbers = [to_float(v) for v in present]
    if present and all(n is not None for n in numbers):
        finite = sorted(n for n in numbers if n is not None and math.isfinite(n))
        info["type"] = "數值"
        info["non_finite"] = len(numbers) - len(finite)
        if finite:
            info.update(
                min=finite[0], q25=quantile(finite, 0.25), median=quantile(finite, 0.5),
                q75=quantile(finite, 0.75), max=finite[-1],
                integer_only=all(float(n).is_integer() for n in finite),
            )
    elif present:
        info["type"] = "類別或文字"
        info["top"] = Counter(present).most_common(8)
    else:
        info["type"] = "全空"
    return info


def profile(fieldnames: list[str], rows: list[dict[str, str]], columns: list[str] | None,
            group: str | None) -> dict:
    wanted = columns or fieldnames
    unknown = [c for c in wanted + ([group] if group else []) if c not in fieldnames]
    if unknown:
        raise SystemExit(f"找不到欄位：{', '.join(unknown)}；現有欄位：{', '.join(fieldnames)}")
    result: dict = {"rows": len(rows), "columns": {}}
    for name in wanted:
        result["columns"][name] = profile_column([row.get(name, "") for row in rows])

    notes: list[str] = []
    if group:
        counts: dict[str, dict[str, int]] = defaultdict(dict)
        for name in wanted:
            if name == group or result["columns"][name]["type"] != "數值":
                continue
            per_group: Counter = Counter()
            for row in rows:
                value = to_float(row.get(name, "")) if not is_missing(row.get(name, "")) else None
                if value is not None and math.isfinite(value):
                    per_group[row.get(group, "").strip() or "（空白）"] += 1
            for key, n in per_group.items():
                counts[key][name] = n
        result["groups"] = {"by": group, "valid_n": dict(sorted(counts.items()))}
        small = sorted({k for k, cols in counts.items() for n in cols.values() if n < SMALL_GROUP})
        if small:
            notes.append(f"這些組有效樣本少於 {SMALL_GROUP}：{', '.join(small)}；建議直接畫出每個點，不只畫平均。")

    for name, info in result["columns"].items():
        if info["missing"]:
            notes.append(f"「{name}」有 {info['missing']} 個缺值；畫圖前先問作者怎麼處理，並寫進圖說。")
        if info.get("non_finite"):
            notes.append(f"「{name}」有 {info['non_finite']} 個無限值或 NaN。")
        if info["type"] != "全空" and info["distinct"] == 1 and len(rows) > 1:
            notes.append(f"「{name}」只有一個值，可能是固定條件，不必畫成變數。")
    result["notes"] = notes
    result["ask_author"] = [
        "每一列代表什麼（一次執行、一位受訪者、一個樣本、一個時間點）？",
        "有沒有配對或重複量測（同一樣本前後、同一 seed 跨方法）？",
        "若已有誤差欄，它是標準差、標準誤還是信賴區間？",
    ]
    return result


def format_text(result: dict) -> str:
    lines = [f"共 {result['rows']} 列"]
    for name, info in result["columns"].items():
        head = f"- {name}：{info['type']}，缺值 {info['missing']}，不同值 {info['distinct']}"
        if "min" in info:
            head += (f"，範圍 {info['min']:g}～{info['max']:g}，中位數 {info['median']:g}"
                     f"（四分位 {info['q25']:g}～{info['q75']:g}）")
            if info["integer_only"]:
                head += "，全為整數"
        elif "top" in info:
            head += "，常見值 " + "、".join(f"{k}×{n}" for k, n in info["top"][:5])
        lines.append(head)
    if "groups" in result:
        lines.append(f"依「{result['groups']['by']}」分組的有效樣本數：")
        for key, cols in result["groups"]["valid_n"].items():
            lines.append(f"  {key}：" + "，".join(f"{c} {n}" for c, n in cols.items()))
    if result["notes"]:
        lines.append("注意：")
        lines.extend(f"  - {n}" for n in result["notes"])
    lines.append("仍要問作者（工具判斷不了）：")
    lines.extend(f"  - {q}" for q in result["ask_author"])
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("path", type=Path)
    parser.add_argument("--columns", nargs="+")
    parser.add_argument("--group")
    parser.add_argument("--delimiter")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)
    fieldnames, rows = read_rows(args.path, args.delimiter)
    result = profile(fieldnames, rows, args.columns, args.group)
    print(json.dumps(result, ensure_ascii=False, indent=2) if args.json else format_text(result))
    return 0


if __name__ == "__main__":
    sys.exit(main())
