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

選用風格包（--style ml-conference，作者指定才用；規則見 knowledge/ml-conference-style.md）：
  結果放在 JSON 的 style_suggestions，一律是「建議」，不影響結束碼；venue 官方規定優先。
  LONG_TITLE（節標題超過 4 個詞）、SUBSUBSECTION、LONE_SUBSECTION（節裡只有一個子節）、
  RELATED_WORK_EARLY（相關工作緊接在引言後）、FEW_REFERENCES（引用不到 60 筆；只是提醒，不得為湊數加文獻）、
  CONTRACTION（isn't 等縮寫）、SELF_PRAISE（novel 等自誇詞）、DASHES（破折號超過 2 處）、
  PRECISION（百分比兩位以上小數）、UNCITED_CONSENSUS（「普遍認為」「widely believed」同行沒有引用）。
  思路借鑑 zlab writing-guide（無授權檔，只借思路、原創實作）。

用法：python3 latex_lint.py main.tex sections/*.tex [--log build/main.log] [--style ml-conference]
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


SECTION = re.compile(r"\\(section|subsection|subsubsection)\*?\s*(?:\[[^\]]*\])?\s*\{((?:[^{}]|\{[^{}]*\})*)\}")
CITE = re.compile(r"\\(?:cite[a-z]*|[Pp]arencite|[Tt]extcite|[Aa]utocite|footcite)\*?\s*(?:\[[^\]]*\]\s*){0,2}\{([^}]+)\}")
CONTRACTION = re.compile(r"\b(?:is|are|was|were|do|does|did|has|have|had|ca|wo|should|could|would)n['’]t\b"
                         r"|\b(?:it|we|they|that|there|let)['’](?:s|re|ll|ve|d)\b", re.IGNORECASE)
SELF_PRAISE = re.compile(r"\b(?:novel|groundbreaking|remarkable|unprecedented|revolutionary|great|critical|crucial)\b",
                         re.IGNORECASE)
DASH = re.compile(r"---|—|(?<![\d\s])\s--\s(?![\d])|(?<=[A-Za-z])--(?=[A-Za-z])")
PRECISION = re.compile(r"\d+\.\d{2,}\s*\\?%")
CONSENSUS = re.compile(r"commonly assumed|widely believed|widely accepted|it is well known|普遍認為|普遍认为|學界公認|学界公认|眾所周知|众所周知",
                       re.IGNORECASE)
RELATED = re.compile(r"related work|prior work|相關工作|相关工作|相關研究|相关研究|文獻回顧|文献回顾", re.IGNORECASE)
INTRO = re.compile(r"introduction|引言|緒論|绪论|前言", re.IGNORECASE)


def _plain(title: str) -> str:
    return re.sub(r"\\[A-Za-z]+\*?|[{}]", " ", title).strip()


def lint_style_ml_conference(paths: list[Path], min_refs: int = 60) -> list[dict]:
    """選用的 ML 會議風格包；結果全是建議。"""
    out: list[dict] = []
    sections: list[tuple[str, str, str]] = []  # (層級, 標題, 位置)
    keys: set[str] = set()
    dashes: list[str] = []

    def add(code: str, where: str, hint: str) -> None:
        out.append({"level": "建議", "code": code, "where": where, "hint": hint})

    for path in paths:
        for lineno, raw in enumerate(path.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
            line = strip_comment(raw)
            where = f"{path}:{lineno}"
            for level, title in SECTION.findall(line):
                sections.append((level, _plain(title), where))
            for group in CITE.findall(line):
                keys.update(k.strip() for k in group.split(",") if k.strip())
            prose = re.sub(r"\\(?:url|href|ref|label|cite[a-z]*|includegraphics)\*?(?:\[[^\]]*\])?\{[^}]*\}", " ", line)
            prose = re.sub(r"\$[^$]*\$", " ", prose)
            if CONTRACTION.search(prose):
                add("CONTRACTION", where, "不用縮寫：isn't → is not、it's → it is")
            for word in sorted({m.group(0).lower() for m in SELF_PRAISE.finditer(prose)}):
                add("SELF_PRAISE", where, f"「{word}」若是形容自己的貢獻，改用具體描述或 new、comprehensive 等中性詞")
            dashes.extend(where for _ in DASH.finditer(prose))
            if PRECISION.search(prose):
                add("PRECISION", where, "百分比多數情況一位小數就夠（81.23% → 81.2%），全文精度一致")
            if CONSENSUS.search(prose) and not CITE.search(line):
                add("UNCITED_CONSENSUS", where, "「普遍認為／widely believed」這類說法要附引用，或改寫成不需要共識的句子")

    for level, title, where in sections:
        if level in ("section", "subsection") and len(title.split()) > 4 and re.search(r"[A-Za-z]", title):
            add("LONG_TITLE", where, f"標題「{title}」超過 4 個詞；摘要句放進內文開頭，標題保持短")
        if level == "subsubsection":
            add("SUBSUBSECTION", where, "不用子子節；改用 \\paragraph{} 或拆節")
    for i, (level, title, where) in enumerate(sections):
        if level != "section":
            continue
        children = []
        for later_level, _t, _w in sections[i + 1:]:
            if later_level == "section":
                break
            if later_level == "subsection":
                children.append(_t)
        if len(children) == 1:
            add("LONE_SUBSECTION", where, f"「{title}」只有一個子節；拿掉子節標題併入本節，或再分出一個子節")
    tops = [(title, where) for level, title, where in sections if level == "section"]
    for i in range(len(tops) - 1):
        if INTRO.search(tops[i][0]) and RELATED.search(tops[i + 1][0]):
            add("RELATED_WORK_EARLY", tops[i + 1][1],
                "相關工作緊接在引言後；若讀者不需要先看背景，可移到結論前，讓引言的動機直接接方法")
    if 0 < len(keys) < min_refs:
        add("FEW_REFERENCES", "全文", f"引用了 {len(keys)} 筆不同文獻，少於 {min_refs}；只是依領域常見規模的提醒，"
            "不得為湊數加入不相關或沒讀過的文獻，新增文獻須經 reference-check 查核")
    if len(dashes) > 2:
        places = list(dict.fromkeys(dashes))
        add("DASHES", "、".join(places[:5]) + ("…" if len(places) > 5 else ""),
            f"{len(dashes)} 處用了破折號；全文保留一兩處即可，其餘改用冒號、逗號、括號或拆句")
    return out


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
    parser.add_argument("--style", choices=["ml-conference"], help="選用風格包，作者指定才用；結果只是建議")
    args = parser.parse_args()
    findings = lint_sources(args.tex) + (lint_log(args.log) if args.log else [])
    summary = Counter(f["code"] for f in findings)
    result = {"summary": dict(summary), "findings": findings,
              "note": "只是排版提示；是否修改、怎麼修改由作者決定，會議規定以官方為準。"}
    if args.style == "ml-conference":
        style = lint_style_ml_conference(args.tex)
        result["style"] = "ml-conference"
        result["style_suggestions"] = style
        result["style_note"] = "ML 會議風格包是單一實驗室的寫作偏好整理，全部只是建議；venue 官方規定優先，期刊稿與文科稿不套用。"
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main())
