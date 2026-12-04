#!/usr/bin/env python3
"""依研究輪廓掃描一次新論文（標準庫）。只在使用者執行時連網，不排程。

借鑑 frontier-tracker 的研究輪廓、去重與分級做法（原創重寫）。

輪廓（JSON）：
  {"core_terms": ["graph neural network"], "secondary_terms": ["message passing"],
   "exclude_terms": ["molecule"], "sources": ["openalex", "arxiv"], "days": 7, "max_per_query": 50,
   "venue_pool": ["NeurIPS", "ICML"]}      # 選用：研究者自訂要特別標出的期刊或會議
狀態檔（JSON，選用）：記上次掃描日與看過的識別碼，用來接續與標「已看過」。

用法：
  python3 scan.py --profile profile.json [--state state.json --write-state] [--markdown out.md]
  python3 scan.py --profile profile.json --dry-run      # 只印出會查哪些網址

分級只是關鍵詞命中的初步排序，讀者或模型仍要依輪廓複核；查無只代表本次範圍沒找到。
OpenAlex 金鑰可放環境變數 OPENALEX_API_KEY（使用者自己的）；聯絡信箱可放 PAPER_WATCH_MAILTO。
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import re
import sys
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

ATOM = {"a": "http://www.w3.org/2005/Atom"}


def norm_title(title: str) -> str:
    return re.sub(r"[^a-z0-9\u4e00-\u9fff]+", " ", title.lower()).strip()


def abstract_from_index(index: dict | None) -> str:
    if not index:
        return ""
    words = sorted((pos, word) for word, positions in index.items() for pos in positions)
    return " ".join(word for _, word in words)


def openalex_url(term: str, since: str, until: str, limit: int) -> str:
    params = {
        "filter": f"title_and_abstract.search:{term},from_publication_date:{since},to_publication_date:{until}",
        "sort": "publication_date:desc", "per-page": str(limit),
        "select": "id,doi,title,publication_date,authorships,primary_location,abstract_inverted_index,ids",
    }
    if os.environ.get("OPENALEX_API_KEY"):
        params["api_key"] = os.environ["OPENALEX_API_KEY"]
    if os.environ.get("PAPER_WATCH_MAILTO"):
        params["mailto"] = os.environ["PAPER_WATCH_MAILTO"]
    return "https://api.openalex.org/works?" + urllib.parse.urlencode(params)


def arxiv_url(term: str, limit: int) -> str:
    query = f'all:"{term}"'
    return "http://export.arxiv.org/api/query?" + urllib.parse.urlencode(
        {"search_query": query, "sortBy": "submittedDate", "sortOrder": "descending", "max_results": str(limit)})


def parse_openalex(data: dict, term: str) -> list[dict]:
    out = []
    for work in data.get("results", []):
        location = work.get("primary_location") or {}
        source = location.get("source") or {}
        arxiv = None
        landing = location.get("landing_page_url") or ""
        match = re.search(r"arxiv\.org/abs/([\w.]+?)(v\d+)?$", landing)
        if match:
            arxiv = match.group(1)
        out.append({
            "title": work.get("title") or "",
            "authors": [a.get("author", {}).get("display_name", "") for a in (work.get("authorships") or [])[:3]],
            "date": work.get("publication_date") or "",
            "venue": source.get("display_name") or "",
            "abstract": abstract_from_index(work.get("abstract_inverted_index")),
            "doi": (work.get("doi") or "").replace("https://doi.org/", "").lower() or None,
            "arxiv": arxiv,
            "openalex": work.get("id"),
            "url": work.get("doi") or work.get("id"),
            "source": "openalex", "query": term,
        })
    return out


def parse_arxiv(xml_text: str, term: str, since: str, until: str) -> list[dict]:
    root = ET.fromstring(xml_text)
    out = []
    for entry in root.findall("a:entry", ATOM):
        published = (entry.findtext("a:published", "", ATOM) or "")[:10]
        if not (since <= published <= until):
            continue
        abs_url = entry.findtext("a:id", "", ATOM)
        match = re.search(r"abs/([\w./-]+?)(v\d+)?$", abs_url)
        doi_el = entry.find("{http://arxiv.org/schemas/atom}doi")
        out.append({
            "title": " ".join((entry.findtext("a:title", "", ATOM) or "").split()),
            "authors": [a.findtext("a:name", "", ATOM) for a in entry.findall("a:author", ATOM)[:3]],
            "date": published, "venue": "arXiv",
            "abstract": " ".join((entry.findtext("a:summary", "", ATOM) or "").split()),
            "doi": doi_el.text.lower() if doi_el is not None and doi_el.text else None,
            "arxiv": match.group(1) if match else None, "openalex": None,
            "url": abs_url, "source": "arxiv", "query": term,
        })
    return out


def keys(record: dict) -> list[str]:
    result = []
    if record.get("doi"):
        result.append("doi:" + record["doi"])
    if record.get("arxiv"):
        result.append("arxiv:" + record["arxiv"])
    if record.get("openalex"):
        result.append("openalex:" + record["openalex"])
    result.append("title:" + norm_title(record["title"]))
    return result


def dedupe(records: list[dict]) -> list[dict]:
    merged: list[dict] = []
    index: dict[str, int] = {}
    for record in records:
        hit = next((index[k] for k in keys(record) if k in index), None)
        if hit is None:
            record = dict(record, sources=[record["source"]], queries=[record["query"]])
            merged.append(record)
            hit = len(merged) - 1
        else:
            base = merged[hit]
            for field in ("doi", "arxiv", "openalex", "abstract", "venue"):
                if not base.get(field) and record.get(field):
                    base[field] = record[field]
            if record["source"] not in base["sources"]:
                base["sources"].append(record["source"])
            if record["query"] not in base["queries"]:
                base["queries"].append(record["query"])
        for k in keys(merged[hit]):
            index[k] = hit
    return merged


def grade(record: dict, profile: dict) -> dict:
    title, abstract = record["title"].lower(), record.get("abstract", "").lower()
    core = [t for t in profile.get("core_terms", []) if t.lower() in title + " " + abstract]
    secondary = [t for t in profile.get("secondary_terms", []) if t.lower() in title + " " + abstract]
    excluded = [t for t in profile.get("exclude_terms", []) if t.lower() in title + " " + abstract]
    in_title = any(t.lower() in title for t in profile.get("core_terms", []))
    level = "高" if in_title or len(core) >= 2 else "中" if core or secondary else "低"
    tags = ["排除主題"] if excluded else []
    if not record.get("abstract"):
        tags.append("缺摘要")
    pool = [v.lower() for v in profile.get("venue_pool", [])]
    if pool and any(v in (record.get("venue") or "").lower() for v in pool):
        tags.append("期刊池內")
    return dict(record, level=level, matched=core + secondary, tags=tags)


def fetch(url: str) -> bytes:
    request = urllib.request.Request(url, headers={"User-Agent": "boya-paper-watch/0.1"})
    with urllib.request.urlopen(request, timeout=60) as response:  # noqa: S310 - fixed https/http API hosts
        return response.read()


def scan(profile: dict, today: dt.date, state: dict, dry_run: bool) -> dict:
    days = int(profile.get("days", 7))
    since = state.get("last_scan") or (today - dt.timedelta(days=days)).isoformat()
    until = today.isoformat()
    limit = int(profile.get("max_per_query", 50))
    records, failures, queries = [], [], []
    for term in profile.get("core_terms", []) + profile.get("secondary_terms", []):
        for source in profile.get("sources", ["openalex", "arxiv"]):
            url = openalex_url(term, since, until, limit) if source == "openalex" else arxiv_url(term, limit)
            queries.append({"source": source, "term": term, "url": re.sub(r"api_key=[^&]+", "api_key=***", url)})
            if dry_run:
                continue
            try:
                if source == "arxiv" and any(q["source"] == "arxiv" for q in queries[:-1]):
                    time.sleep(3)  # arXiv API 要求連續請求間隔約 3 秒
                body = fetch(url)
                if source == "openalex":
                    records += parse_openalex(json.loads(body), term)
                else:
                    records += parse_arxiv(body.decode("utf-8"), term, since, until)
            except Exception as exc:  # noqa: BLE001 - report every source failure
                failures.append({"source": source, "term": term, "error": str(exc)[:200]})
    seen = set(state.get("seen", []))
    items = []
    for record in dedupe(records):
        graded = grade(record, profile)
        graded["seen_before"] = any(k in seen for k in keys(record))
        items.append(graded)
    order = {"高": 0, "中": 1, "低": 2}
    items.sort(key=lambda r: r["date"], reverse=True)
    items.sort(key=lambda r: (r["seen_before"], order[r["level"]]))
    return {"as_of": until, "range": [since, until], "queries": queries, "failures": failures,
            "count": len(items), "items": items,
            "note": "分級只是關鍵詞初排，需依輪廓複核；候選一律待核；查無只代表本次範圍沒找到。"}


def to_markdown(result: dict) -> str:
    lines = [f"# 新論文清單（As of {result['as_of']}）", "",
             f"掃描範圍：{result['range'][0]} 到 {result['range'][1]}；查詢 {len(result['queries'])} 次；候選 {result['count']} 筆（去重後）", "",
             "| 相關度 | 標題 | 作者 | 日期 | 出處 | 識別碼 | 標記 |", "|---|---|---|---|---|---|---|"]
    for r in result["items"]:
        ident = f"doi:{r['doi']}" if r.get("doi") else f"arXiv:{r['arxiv']}" if r.get("arxiv") else r.get("openalex") or ""
        tags = "、".join(r["tags"] + (["已看過"] if r["seen_before"] else []))
        title = r["title"].replace("|", "/")
        lines.append(f"| {r['level']} | [{title}]({r['url']}) | {', '.join(r['authors'])} | {r['date']} | {r['venue']} | {ident} | {tags} |")
    if result["failures"]:
        lines += ["", "查詢失敗："] + [f"- {f['source']}「{f['term']}」：{f['error']}" for f in result["failures"]]
    lines += ["", result["note"], ""]
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--profile", required=True, type=Path)
    parser.add_argument("--state", type=Path)
    parser.add_argument("--write-state", action="store_true")
    parser.add_argument("--markdown", type=Path)
    parser.add_argument("--today", help="YYYY-MM-DD，測試用")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    profile = json.loads(args.profile.read_text(encoding="utf-8"))
    state = json.loads(args.state.read_text(encoding="utf-8")) if args.state and args.state.is_file() else {}
    today = dt.date.fromisoformat(args.today) if args.today else dt.date.today()
    result = scan(profile, today, state, args.dry_run)
    if args.markdown and not args.dry_run:
        args.markdown.write_text(to_markdown(result), encoding="utf-8")
    if args.state and args.write_state and not args.dry_run:
        seen = set(state.get("seen", []))
        for item in result["items"]:
            seen.update(keys(item))
        args.state.write_text(json.dumps({"last_scan": result["as_of"], "seen": sorted(seen)}, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({k: v for k, v in result.items() if k != "items"} | {"top": [
        {k: i[k] for k in ("level", "title", "date", "url", "tags", "seen_before")} for i in result["items"][:20]]},
        ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
