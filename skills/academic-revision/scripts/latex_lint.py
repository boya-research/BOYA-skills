#!/usr/bin/env python3
"""LaTeX 稿件排版小問題檢查（標準庫、唯讀、只報告）。

借鑑 nature-skills nature-polishing 的 LaTeX 排版修正（Apache-2.0），改寫成會議與期刊稿共用的檢查。

檢查原始檔：
  UNESCAPED_PERCENT   數字後直接接 %（LaTeX 會把後面當註解吃掉）
  MISSING_TIE         Figure/Table/Section/Eq. 等後面接 \\ref 沒用 ~，或 \\cite 前有空白而非 ~
  STRAIGHT_QUOTES     英文雙引號用了 "..."
  LABEL_BEFORE_CAPTION  float 裡 \\label 在 \\caption 之前（編號會錯）
  FLOAT_NO_LABEL      figure/table 沒有 \\label
  DUPLICATE_LABEL / UNDEFINED_REF
  NEGATIVE_VSPACE     負值 \\vspace（許多會議禁止，請對照規定）
  LEFTOVER_TODO       TODO、XXX、\\todo 殘留
檢查編譯 log（--log）：Overfull/Underfull、Float too large、未定義引用或文獻。

用法：python3 latex_lint.py main.tex sections/*.tex [--log build/main.log]
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path

RULES = [
    ("UNESCAPED_PERCENT", re.compile(r"\d\s?(?<!\\)%"), "數字後的 % 沒跳脫，請寫成 \\%"),
    ("MISSING_TIE", re.compile(r"\b(Fig\.|Figure|Figs\.|Table|Tab\.|Section|Sec\.|Eq\.|Equation|Algorithm|Appendix)\s+\\(ref|eqref|autoref)\{"), "名稱與編號之間用 ~ 避免斷行"),
    ("MISSING_TIE", re.compile(r"[A-Za-z.,)]\s+\\cite[tp]?\{"), "\\cite 前用 ~ 而非空白"),
    ("STRAIGHT_QUOTES", re.compile(r'(?<![\\\w])"[A-Za-z][^"\n]{0,80}"'), "英文引號用 ``...''"),
    ("NEGATIVE_VSPACE", re.compile(r"\\vspace\*?\{\s*-"), "負值 \\vspace；確認會議是否允許"),
    ("LEFTOVER_TODO", re.compile(r"\bTODO\b|\bXXX\b|\\todo\b"), "殘留的待辦標記"),
]


def strip_comment(line: str) -> str:
    return re.sub(r"(?<!\\)%.*$", "", line)


def lint_sources(paths: list[Path]) -> list[dict]:
    findings = []
    labels: Counter = Counter()
    refs: list[tuple[str, str]] = []
    for path in paths:
        raw_lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
        float_env, float_start, seen_caption, has_label = None, 0, False, False
        for lineno, raw in enumerate(raw_lines, 1):
            where = f"{path}:{lineno}"
            for code, pattern, hint in RULES:
                text = raw if code == "UNESCAPED_PERCENT" else strip_comment(raw)
                if code == "UNESCAPED_PERCENT":
                    m = pattern.search(raw)
                    if m and not raw.lstrip().startswith("%") and raw[:m.start()].count("%") == 0:
                        findings.append({"code": code, "where": where, "hint": hint})
                elif pattern.search(text):
                    findings.append({"code": code, "where": where, "hint": hint})
            line = strip_comment(raw)
            begin = re.search(r"\\begin\{(figure|table)\*?\}", line)
            if begin:
                float_env, float_start, seen_caption, has_label = begin.group(1), lineno, False, False
            if float_env:
                if "\\caption" in line:
                    seen_caption = True
                if "\\label" in line:
                    has_label = True
                    if not seen_caption and line.find("\\label") < (line.find("\\caption") if "\\caption" in line else 10**9):
                        findings.append({"code": "LABEL_BEFORE_CAPTION", "where": where, "hint": "\\label 放在 \\caption 之後"})
                if re.search(r"\\end\{(figure|table)\*?\}", line):
                    if not has_label:
                        findings.append({"code": "FLOAT_NO_LABEL", "where": f"{path}:{float_start}", "hint": f"{float_env} 沒有 \\label"})
                    float_env = None
            for key in re.findall(r"\\label\{([^}]+)\}", line):
                labels[key] += 1
            for group in re.findall(r"\\(?:ref|eqref|autoref|cref|Cref|pageref)\{([^}]+)\}", line):
                for key in group.split(","):
                    refs.append((key.strip(), where))
    for key, count in labels.items():
        if count > 1:
            findings.append({"code": "DUPLICATE_LABEL", "where": key, "hint": f"\\label{{{key}}} 出現 {count} 次"})
    for key, where in refs:
        if key not in labels:
            findings.append({"code": "UNDEFINED_REF", "where": where, "hint": f"\\ref{{{key}}} 找不到對應 \\label"})
    return findings


def lint_log(path: Path) -> list[dict]:
    text = path.read_text(encoding="utf-8", errors="replace")
    checks = [
        ("OVERFULL_BOX", r"Overfull \\[hv]box \(([\d.]+)pt too", "文字或圖超出版心"),
        ("FLOAT_TOO_LARGE", r"Float too large for page by ([\d.]+)pt", "浮動體太大"),
        ("UNDEFINED_REFERENCE", r"Reference `([^']+)' on page \d+ undefined", "未定義的交叉引用"),
        ("UNDEFINED_CITATION", r"Citation `([^']+)' on page \d+ undefined", "未定義的文獻"),
    ]
    findings = []
    for code, pattern, hint in checks:
        for match in re.finditer(pattern, text):
            findings.append({"code": code, "where": str(path), "hint": f"{hint}：{match.group(1)}"})
    return findings


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("tex", nargs="+", type=Path)
    parser.add_argument("--log", type=Path)
    args = parser.parse_args()
    findings = lint_sources(args.tex) + (lint_log(args.log) if args.log else [])
    summary = Counter(f["code"] for f in findings)
    print(json.dumps({"summary": dict(summary), "findings": findings,
                      "note": "只是排版提示；是否修改、怎麼修改由作者決定，會議規定以官方為準。"}, ensure_ascii=False, indent=2))
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main())
