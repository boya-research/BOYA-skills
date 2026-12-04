#!/usr/bin/env python3
"""從篩選紀錄算出 PRISMA 2020 流程圖數字（標準庫、唯讀）。

identified.csv：欄位 id,source（每筆檢索結果一列，source 為資料庫或其他來源）；
               可選欄位 duplicate_of（填了就算重複）
screening.csv ：欄位 id,stage,reviewer,decision,reason_code,note
               stage 為 title_abstract 或 fulltext；最終決定以 reviewer=final 的列為準，
               沒有 final 的條目列為待裁決。
"""

from __future__ import annotations

import argparse
import csv
import json
import sys
from collections import Counter
from pathlib import Path


def read(path: Path) -> list[dict]:
    with path.open(encoding="utf-8-sig", newline="") as handle:
        return [{k.strip(): (v or "").strip() for k, v in row.items() if k} for row in csv.DictReader(handle)]


def counts(identified: list[dict], screening: list[dict]) -> dict:
    by_source = Counter(row.get("source", "未標") for row in identified)
    duplicates = sum(1 for row in identified if row.get("duplicate_of"))
    unique_ids = {row["id"] for row in identified if not row.get("duplicate_of")}

    stages: dict[str, dict] = {}
    for stage in ("title_abstract", "fulltext"):
        rows = [r for r in screening if r.get("stage") == stage]
        ids = {r["id"] for r in rows}
        final = {r["id"]: r for r in rows if r.get("reviewer") == "final"}
        pending = sorted(ids - set(final))
        excluded = [r for r in final.values() if r.get("decision") == "exclude"]
        stages[stage] = {
            "screened": len(ids),
            "included": sum(1 for r in final.values() if r.get("decision") == "include"),
            "excluded": len(excluded),
            "exclusion_reasons": dict(Counter(r.get("reason_code") or "未填代碼" for r in excluded)),
            "pending": pending,
        }

    warnings = []
    ta_ids = {r["id"] for r in screening if r.get("stage") == "title_abstract"}
    missing = sorted(unique_ids - ta_ids)
    if missing:
        warnings.append(f"{len(missing)} 筆去重後條目沒有標題摘要篩選紀錄：{missing[:10]}")
    ta_included = {r["id"] for r in screening if r.get("stage") == "title_abstract" and r.get("reviewer") == "final" and r.get("decision") == "include"}
    ft_ids = {r["id"] for r in screening if r.get("stage") == "fulltext"}
    if ta_included - ft_ids:
        warnings.append(f"{len(ta_included - ft_ids)} 筆標題摘要已納入、但沒有全文篩選紀錄")
    for stage, data in stages.items():
        if data["pending"]:
            warnings.append(f"{stage} 有 {len(data['pending'])} 筆待研究者裁決")
        if "未填代碼" in data["exclusion_reasons"]:
            warnings.append(f"{stage} 有排除條目未填排除代碼")

    return {
        "identified": {"total": len(identified), "by_source": dict(by_source)},
        "duplicates_removed": duplicates,
        "after_deduplication": len(unique_ids),
        "screening": stages,
        "warnings": warnings,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--identified", required=True, type=Path)
    parser.add_argument("--screening", required=True, type=Path)
    args = parser.parse_args()
    try:
        result = counts(read(args.identified), read(args.screening))
    except (OSError, KeyError, csv.Error) as exc:
        print(f"計算失敗：{exc}", file=sys.stderr)
        return 2
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
