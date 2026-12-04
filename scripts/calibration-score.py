#!/usr/bin/env python3
"""審稿校準計分：比較 manuscript-review 的判斷與已知結果（標準庫）。見 evals/calibration/README.md。"""

from __future__ import annotations

import csv
import json
import sys
from collections import Counter
from pathlib import Path

ACCEPT = {"accept", "accepted", "錄取", "建議錄取", "oral", "spotlight", "poster"}
REJECT = {"reject", "rejected", "退稿", "建議退稿"}


def label(value: str) -> str:
    text = value.strip().lower()
    if any(token in text for token in ACCEPT):
        return "accept"
    if any(token in text for token in REJECT):
        return "reject"
    return "unknown"


def read(path: Path) -> list[dict]:
    with path.open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def score(known_rows: list[dict], verdict_rows: list[dict]) -> dict:
    known = {r["paper_id"]: label(r["known_decision"]) for r in known_rows}
    verdict = {r["paper_id"]: label(r["model_verdict"]) for r in verdict_rows}
    pairs = Counter()
    mismatches, missing = [], sorted(set(known) - set(verdict))
    for paper, truth in known.items():
        if paper not in verdict:
            continue
        pairs[(truth, verdict[paper])] += 1
        if verdict[paper] != truth:
            mismatches.append({"paper_id": paper, "known": truth, "model": verdict[paper]})
    judged = sum(n for (t, v), n in pairs.items() if v != "unknown")
    agree = sum(n for (t, v), n in pairs.items() if t == v)
    return {
        "papers": len(known), "scored": sum(pairs.values()), "missing_verdicts": missing,
        "agreement_on_judged": round(agree / judged, 3) if judged else None,
        "confusion": {f"known_{t}->model_{v}": n for (t, v), n in sorted(pairs.items())},
        "mismatches": mismatches,
        "note": "錄取結果本身有雜訊；看系統性偏差，不追求完全一致。",
    }


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print("用法：calibration-score.py <已知結果.csv> <模型判斷.csv>", file=sys.stderr)
        return 2
    print(json.dumps(score(read(Path(argv[0])), read(Path(argv[1]))), ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
