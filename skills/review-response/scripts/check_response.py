#!/usr/bin/env python3
"""回覆包機器核對（標準庫、唯讀、只報告）。

借鑑 nature-skills 的 nature-response/check_package_consistency.py（Apache-2.0），原創重寫。

檢查：
  1. 修改紀錄（CSV 或 Markdown 表格，第一欄為編號）的每個編號都出現在回覆稿；回覆稿出現但紀錄沒有的編號列出。
  2. 紀錄裡「作者同意」不是「是」、卻標「已完成」的列。
  3. 回覆稿引出的修改後文字（LaTeX \\RevisedExcerpt{...} 或 Markdown「> 」引文段）能在修改稿找到。
  4. 回覆稿的 \\ref{...} 在修改稿有對應 \\label。
  5. 有標記稿時：去掉 \\added{}、\\deleted{} 等標記後與乾淨稿一致。

用法：
  python3 check_response.py --response response.tex --manuscript revised/main.tex [--ledger ledger.csv] [--marked marked/main.tex]
"""

from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from pathlib import Path

ID = re.compile(r"\b(?:R\d+|AC|Meta|Editor|E)-C\d+\b")
INPUT = re.compile(r"\\(?:input|include)\{([^{}]+)\}")


def strip_comments(text: str) -> str:
    return re.sub(r"(?<!\\)%.*", "", text)


def read_latex(path: Path, seen: tuple = ()) -> str:
    path = path.resolve()
    if path in seen:
        raise ValueError(f"循環引入：{path}")
    text = path.read_text(encoding="utf-8", errors="replace")
    if path.suffix != ".tex":
        return text
    text = strip_comments(text)

    def expand(match: re.Match) -> str:
        target = path.parent / match.group(1).strip()
        for candidate in (target.with_name(target.name + ".tex"), target):
            if candidate.is_file():
                return read_latex(candidate, (*seen, path))
        return match.group(0)

    return INPUT.sub(expand, text)


def braced(text: str, macro: str) -> list[str]:
    out = []
    for match in re.finditer(rf"\\{macro}\s*\{{", text):
        depth, i = 1, match.end()
        while i < len(text) and depth:
            depth += {"{": 1, "}": -1}.get(text[i], 0)
            i += 1
        out.append(text[match.end():i - 1])
    return out


def unwrap(text: str, keep=("added", "revised", "changed"), drop=("deleted", "deletedtext")) -> str:
    for macro in drop:
        for body in braced(text, macro):
            text = text.replace(f"\\{macro}{{{body}}}", "")
    for macro in keep:
        for body in braced(text, macro):
            text = text.replace(f"\\{macro}{{{body}}}", body)
    return text


def normalise(text: str) -> str:
    text = unwrap(text)
    text = re.sub(r"\\[a-zA-Z]+\*?(\[[^\]]*\])?", " ", text)
    text = re.sub(r"[{}~$]", " ", text)
    return re.sub(r"\s+", " ", text).strip().lower()


def ledger_rows(path: Path) -> list[dict]:
    text = path.read_text(encoding="utf-8-sig")
    if path.suffix.lower() == ".csv":
        return list(csv.DictReader(text.splitlines()))
    rows = [line for line in text.splitlines() if line.strip().startswith("|")]
    if len(rows) < 2:
        return []
    header = [c.strip() for c in rows[0].strip("|").split("|")]
    return [dict(zip(header, [c.strip() for c in row.strip("|").split("|")])) for row in rows[2:]]


def check(response: Path, manuscript: Path, ledger: Path | None, marked: Path | None) -> dict:
    resp = response.read_text(encoding="utf-8")
    manu = read_latex(manuscript)
    manu_norm = normalise(manu)
    findings = []
    resp_ids = set(ID.findall(resp))
    if ledger:
        rows = ledger_rows(ledger)
        ledger_ids = {next(iter(r.values()), "").strip() for r in rows if r}
        ledger_ids = {i for i in ledger_ids if ID.fullmatch(i)}
        for missing in sorted(ledger_ids - resp_ids):
            findings.append({"code": "ID_NOT_ANSWERED", "detail": f"{missing} 在修改紀錄裡，回覆稿沒有"})
        for extra in sorted(resp_ids - ledger_ids):
            findings.append({"code": "ID_NOT_IN_LEDGER", "detail": f"{extra} 出現在回覆稿，修改紀錄沒有"})
        for row in rows:
            agreed, status = row.get("作者同意", ""), row.get("狀態", "")
            if status == "已完成" and agreed and agreed != "是":
                findings.append({"code": "DONE_WITHOUT_AGREEMENT", "detail": f"{next(iter(row.values()))} 標已完成，但作者同意為「{agreed}」"})
    quotes = braced(resp, "RevisedExcerpt") if response.suffix == ".tex" else []
    if response.suffix != ".tex":
        block, quotes = [], []
        for line in resp.splitlines() + [""]:
            if line.startswith(">"):
                block.append(line.lstrip("> ").strip())
            elif block:
                quotes.append(" ".join(block))
                block = []
    for quote in quotes:
        q = normalise(quote)
        if q and q not in manu_norm:
            findings.append({"code": "QUOTE_NOT_IN_MANUSCRIPT", "detail": f"引出的修改文字在修改稿找不到：{quote[:60]}"})
    labels = set(re.findall(r"\\label\{([^}]+)\}", manu))
    for ref in sorted(set(re.findall(r"\\(?:ref|autoref|cref|Cref)\{([^}]+)\}", resp))):
        for key in ref.split(","):
            if key.strip() not in labels:
                findings.append({"code": "REF_NOT_FOUND", "detail": f"\\ref{{{key.strip()}}} 在修改稿沒有對應的 \\label"})
    if marked:
        if normalise(read_latex(marked)) != manu_norm:
            findings.append({"code": "CLEAN_MARKED_MISMATCH", "detail": "去掉修改標記後，標記稿與乾淨稿不一致"})
    return {"response_ids": sorted(resp_ids), "quotes_checked": len(quotes), "findings": findings,
            "note": "只核對機械一致性；回覆是否回應到意見本身、承諾是否做得到，仍要作者看。"}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--response", required=True, type=Path)
    parser.add_argument("--manuscript", required=True, type=Path)
    parser.add_argument("--ledger", type=Path)
    parser.add_argument("--marked", type=Path)
    args = parser.parse_args()
    try:
        result = check(args.response, args.manuscript, args.ledger, args.marked)
    except (OSError, ValueError) as exc:
        print(f"檢查失敗：{exc}", file=sys.stderr)
        return 2
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 1 if result["findings"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
