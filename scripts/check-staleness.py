#!/usr/bin/env python3
"""找出 knowledge/ 裡查證日期過舊的策展資料（標準庫、唯讀、只報告）。

規則：Markdown 表格的每一列取其中最新的 YYYY-MM-DD 當查證日期；JSON 檔讀
_meta.retrieved_at。超過 --days（預設 180 天，對應 venues.md 的半年時效窗）
就列為「待複查」。沒有日期的列不判斷。本工具不改檔、不連網。
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
DATE = re.compile(r"\b(20\d{2})-(\d{2})-(\d{2})\b")


def row_dates(text: str) -> list[dt.date]:
    dates = []
    for y, m, d in DATE.findall(text):
        try:
            dates.append(dt.date(int(y), int(m), int(d)))
        except ValueError:
            pass
    return dates


def scan(root: Path, today: dt.date, days: int) -> list[dict]:
    stale = []
    for path in sorted(root.glob("*.md")):
        for lineno, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            if not line.startswith("|") or set(line.replace("|", "").strip()) <= {"-", ":", " "}:
                continue
            dates = row_dates(line)
            if dates and (today - max(dates)).days > days:
                stale.append({"file": str(path.relative_to(root.parent)), "line": lineno, "latest": max(dates).isoformat(), "row": line[:120]})
    for path in sorted(root.glob("*.json")):
        try:
            meta = json.loads(path.read_text(encoding="utf-8")).get("_meta", {})
        except (json.JSONDecodeError, AttributeError):
            continue
        dates = row_dates(str(meta.get("retrieved_at", "")))
        if dates and (today - max(dates)).days > days:
            stale.append({"file": str(path.relative_to(root.parent)), "line": 0, "latest": max(dates).isoformat(), "row": meta.get("title", "")})
    return stale


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--days", type=int, default=180)
    parser.add_argument("--today", help="YYYY-MM-DD，測試用")
    parser.add_argument("--root", type=Path, default=REPO / "knowledge")
    args = parser.parse_args()
    today = dt.date.fromisoformat(args.today) if args.today else dt.date.today()
    stale = scan(args.root, today, args.days)
    print(json.dumps({"today": today.isoformat(), "days": args.days, "stale": stale}, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
