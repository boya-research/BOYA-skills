#!/usr/bin/env python3
"""出處分級的本機比對工具（標準庫）。

子命令：
  fetch    --dest DIR              從 yilaai/paper-quality-filter（固定提交）下載分級資料到使用者自己的資料夾；
                                   只在使用者執行時連網，資料不進 Boya 倉庫
  extract  FILE...                 從 BibTeX、RIS、CSV、JSON 抽出每筆文獻的出處欄位
  lookup   --data DIR NAME...      用本機資料比對出處名稱（期刊或會議）

所有比對結果都是「次級來源（paper-quality-filter，未標版次年份）・待複查」；
分級只代表建議先讀的順序，不代表論文品質；查不到不代表出處差。
"""

from __future__ import annotations

import argparse
import csv
import json
import re
import sys
import urllib.request
from pathlib import Path

SOURCE_REPO = "yilaai/paper-quality-filter"
SOURCE_COMMIT = "679cdf3"
FILES = ["journal_scores.json", "ccf_conferences.json", "eiiRankingName.json", "chinese_journal_tags.json"]
LABEL = "次級來源（paper-quality-filter，未標版次年份）・待複查"
VENUE_FIELDS = ["journal", "booktitle", "venue", "conference", "container-title", "publication", "source", "JO", "T2", "JF"]


def normalise(name: str) -> str:
    name = name.lower().replace("&", "and")
    name = re.sub(r"[{}\\]", "", name)
    return re.sub(r"[^a-z0-9\u4e00-\u9fff]+", " ", name).strip()


def fetch(dest: Path) -> dict:
    dest.mkdir(parents=True, exist_ok=True)
    saved = []
    for name in FILES:
        url = f"https://raw.githubusercontent.com/{SOURCE_REPO}/{SOURCE_COMMIT}/references/{name}"
        with urllib.request.urlopen(url, timeout=60) as response:  # noqa: S310 - fixed https URL
            (dest / name).write_bytes(response.read())
        saved.append(name)
    meta = {"source": f"https://github.com/{SOURCE_REPO}/tree/{SOURCE_COMMIT}/references", "files": saved, "label": LABEL,
            "note": "資料版權屬原整理者與原資料提供者；僅供本機比對，不要轉發或放進公開倉庫。"}
    (dest / "_meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")
    return meta


def extract(paths: list[Path]) -> list[dict]:
    records = []
    for path in paths:
        text = path.read_text(encoding="utf-8-sig")
        suffix = path.suffix.lower()
        if suffix == ".bib":
            for entry in re.finditer(r"@\w+\s*\{\s*([^,\s]+)\s*,(.*?)(?=\n@|\Z)", text, re.S):
                fields = {m.group(1).lower(): m.group(2).strip("{}\" ") for m in re.finditer(r"(\w+)\s*=\s*(\{(?:[^{}]|\{[^{}]*\})*\}|\"[^\"]*\")", entry.group(2))}
                venue = next((fields[f.lower()] for f in VENUE_FIELDS if f.lower() in fields), "")
                records.append({"id": entry.group(1), "title": fields.get("title", ""), "venue": venue, "file": str(path)})
        elif suffix == ".ris":
            for block in re.split(r"\nER\s*-", text):
                tags = dict(re.findall(r"^([A-Z][A-Z0-9])\s*-\s*(.*)$", block, re.M))
                if tags:
                    venue = next((tags[t] for t in ("JO", "T2", "JF") if t in tags), "")
                    records.append({"id": tags.get("DO", ""), "title": tags.get("TI", tags.get("T1", "")), "venue": venue, "file": str(path)})
        elif suffix == ".csv":
            for index, row in enumerate(csv.DictReader(text.splitlines()), 1):
                lower = {k.lower(): v for k, v in row.items() if k}
                venue = next((lower[f.lower()] for f in VENUE_FIELDS if lower.get(f.lower())), "")
                records.append({"id": lower.get("doi", str(index)), "title": lower.get("title", ""), "venue": venue, "file": str(path)})
        elif suffix == ".json":
            data = json.loads(text)
            for index, item in enumerate(data if isinstance(data, list) else [], 1):
                venue = next((item[f] for f in VENUE_FIELDS if isinstance(item.get(f), str) and item.get(f)), "")
                records.append({"id": item.get("doi", str(index)), "title": item.get("title", ""), "venue": venue, "file": str(path)})
    for record in records:
        if not record["venue"]:
            record["note"] = "沒有出處欄位；只有標題時比對有限，可先用 DOI 查 container-title"
    return records


def load(data_dir: Path) -> dict:
    tables = {}
    for name in FILES:
        path = data_dir / name
        if path.is_file():
            tables[name] = {normalise(k): v for k, v in json.loads(path.read_text(encoding="utf-8")).items()}
    if not tables:
        raise FileNotFoundError(f"{data_dir} 沒有分級資料；請先執行 fetch")
    return tables


def lookup(data_dir: Path, names: list[str]) -> list[dict]:
    tables = load(data_dir)
    out = []
    for name in names:
        key = normalise(name)
        hits = {}
        for table, rows in tables.items():
            if key in rows:
                hits[table] = rows[key]
        out.append({"venue": name, "matches": hits, "status": LABEL if hits else "本機資料查無（不代表出處差，也不代表不在官方名單）"})
    return out


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    p_fetch = sub.add_parser("fetch")
    p_fetch.add_argument("--dest", required=True, type=Path)
    p_extract = sub.add_parser("extract")
    p_extract.add_argument("files", nargs="+", type=Path)
    p_lookup = sub.add_parser("lookup")
    p_lookup.add_argument("--data", required=True, type=Path)
    p_lookup.add_argument("names", nargs="+")
    args = parser.parse_args()
    try:
        if args.command == "fetch":
            result: object = fetch(args.dest)
        elif args.command == "extract":
            result = extract(args.files)
        else:
            result = lookup(args.data, args.names)
    except (OSError, json.JSONDecodeError) as exc:
        print(f"執行失敗：{exc}", file=sys.stderr)
        return 2
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
