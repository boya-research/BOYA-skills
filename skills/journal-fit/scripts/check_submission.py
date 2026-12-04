#!/usr/bin/env python3
"""依使用者填好的投稿規定檔檢查 LaTeX 投稿檔（標準庫、唯讀、只報告）。

規定檔（JSON）由作者照當屆官方頁填寫，每條規則附 source_id；範本見
templates/venue-profile.json。本工具不內建任何會議規定。

用法：
  python3 check_submission.py --profile profile.json --tex main.tex [--tex sec/*.tex] [--pdf paper.pdf]

檢查項目（規定檔有寫才檢查）：
  documentclass / required_packages：文件類別與必要套件選項（例如 review 模式）
  forbidden_patterns：不得出現的寫法（例如改邊界、負間距）
  anonymity：審稿稿不得出現的作者資訊、致謝、可識別連結
  required_text：必須出現的段落或聲明（例如 LLM 使用聲明）
  max_pages：PDF 總頁數上限（粗估，只數 PDF 頁物件；正文頁數仍須人工確認）
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

TEX_COMMENT = re.compile(r"(?<!\\)%.*$")


def load_tex(paths: list[Path]) -> list[tuple[str, int, str]]:
    lines = []
    for path in paths:
        for lineno, line in enumerate(path.read_text(encoding="utf-8-sig").splitlines(), 1):
            lines.append((str(path), lineno, TEX_COMMENT.sub("", line)))
    return lines


def find(lines, pattern: str) -> list[str]:
    regex = re.compile(pattern)
    return [f"{path}:{lineno}" for path, lineno, text in lines if regex.search(text)]


def pdf_pages(path: Path) -> int:
    data = path.read_bytes()
    return len(re.findall(rb"/Type\s*/Page(?![a-zA-Z])", data))


def result(rule: str, status: str, source: str | None, detail: str, where: list[str] | None = None) -> dict:
    return {"rule": rule, "status": status, "source_id": source or "待補", "detail": detail, "where": where or []}


def check(profile: dict, tex_paths: list[Path], pdf: Path | None) -> dict:
    lines = load_tex(tex_paths)
    out = []
    stage = profile.get("stage", "待補")

    dc = profile.get("documentclass")
    if dc:
        hits = find(lines, r"\\documentclass(\[[^\]]*\])?\{" + re.escape(dc["name"]) + r"\}")
        out.append(result("documentclass", "通過" if hits else "不通過", dc.get("source_id"), f"需 \\documentclass{{{dc['name']}}}", hits))

    for pkg in profile.get("required_packages", []):
        hits = find(lines, r"\\usepackage(\[[^\]]*\])?\{" + re.escape(pkg["name"]) + r"\}")
        missing_opts = []
        for opt in pkg.get("options", []):
            if not find(lines, r"\\usepackage\[[^\]]*\b" + re.escape(opt) + r"\b[^\]]*\]\{" + re.escape(pkg["name"]) + r"\}"):
                missing_opts.append(opt)
        status = "通過" if hits and not missing_opts else "不通過"
        detail = f"需套件 {pkg['name']}" + (f"，缺選項 {', '.join(missing_opts)}" if missing_opts else "")
        out.append(result(f"package:{pkg['name']}", status, pkg.get("source_id"), detail, hits))

    for rule in profile.get("forbidden_patterns", []):
        hits = find(lines, rule["pattern"])
        out.append(result(f"forbidden:{rule.get('label', rule['pattern'])}", "不通過" if hits else "通過", rule.get("source_id"), rule.get("label", rule["pattern"]), hits))

    anon = profile.get("anonymity")
    if anon and anon.get("required"):
        for label, pattern in anon.get("patterns", {}).items():
            hits = find(lines, pattern)
            out.append(result(f"anonymity:{label}", "需人工確認" if hits else "通過", anon.get("source_id"), f"審稿稿匿名：{label}", hits))

    for rule in profile.get("required_text", []):
        hits = find(lines, rule["pattern"])
        out.append(result(f"required:{rule.get('label', rule['pattern'])}", "通過" if hits else "不通過", rule.get("source_id"), rule.get("label", rule["pattern"]), hits))

    limit = profile.get("max_pages")
    if limit:
        if pdf is None:
            out.append(result("max_pages", "未檢查", limit.get("source_id"), "未提供 PDF"))
        else:
            pages = pdf_pages(pdf)
            status = "需人工確認" if pages > limit["value"] else "通過"
            out.append(result("max_pages", status, limit.get("source_id"), f"PDF 共 {pages} 頁（粗估，含參考文獻與附錄）；上限 {limit['value']} 頁，計頁規則：{limit.get('counting', '待補')}"))

    unsourced = [item["rule"] for item in out if item["source_id"] == "待補"]
    return {
        "venue": profile.get("venue", "待補"),
        "year": profile.get("year", "待補"),
        "stage": stage,
        "results": out,
        "rules_without_source": unsourced,
        "note": "沒有 source_id 的規則只能當建議檢查，不得列為 must-fix。",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--profile", required=True, type=Path)
    parser.add_argument("--tex", required=True, nargs="+", type=Path)
    parser.add_argument("--pdf", type=Path)
    args = parser.parse_args()
    try:
        profile = json.loads(args.profile.read_text(encoding="utf-8-sig"))
        report = check(profile, args.tex, args.pdf)
    except (OSError, json.JSONDecodeError, re.error, KeyError) as exc:
        print(f"檢查失敗：{exc}", file=sys.stderr)
        return 2
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
