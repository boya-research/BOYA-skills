#!/usr/bin/env python3
"""公開 LaTeX 原始檔前的清理檢查（標準庫、唯讀、只報告，不刪任何檔案）。

上傳 arXiv 後，整包 LaTeX 原始檔任何人都能下載：註解、被 \\iffalse 藏起來的段落、
作者批註、舊版稿與回覆審稿的檔案都看得到。本工具列出這些東西，刪不刪由作者決定。
規則思路借鑑 zlab writing-guide（A.6、P.5、P.6、SUB.8），原創實作（只借思路）。

用法：
  python3 check_source_release.py <專案資料夾> [--main main.tex]

檢查項目：
  必改
    MULTIPLE_MAIN       根目錄有多個含 \\documentclass 的 tex（arXiv 可能每個都編譯）
    HIDDEN_BLOCK        \\iffalse…\\fi 或 comment 環境裡的文字（PDF 看不到，原始檔看得到）
    ANNOTATION_MACRO    作者批註巨集（定義含 \\color／\\textcolor 且吃參數）仍被使用；
                        就算巨集改成空的，批註文字還在原始檔裡
    LEFTOVER_TODO       TODO、FIXME、XXX、\\todo 殘留
    SUSPECT_FILE        沒被用到、檔名像回覆審稿或舊版（rebuttal、response、old、backup、v2…）
    GIT_DIR             資料夾內有 .git（整段版本歷史會一起外流）
  請看一眼
    COMMENTS            tex 內的 % 註解（只列有內容的註解）
    UNUSED_TEX／UNUSED_GRAPHIC／UNUSED_BIB／UNUSED_OTHER   沒被主檔用到的檔案（圖認得
                        \\includegraphics、\\includesvg、\\includepdf、overpic）
    BUILD_ARTIFACT      編譯產物與系統檔（.aux、.log、.synctex.gz、.DS_Store…）
    MISSING_BBL         有用 BibTeX／biblatex 但沒有對應的 .bbl（arXiv 一般需要附 .bbl，以 arXiv 當期說明為準）
    UNRESOLVED_PATH     路徑裡有巨集或找不到檔案，無法判斷；此時「沒用到」清單可能有誤報

工具看不到：圖檔與 PDF 內的中繼資料、文字內容本身有沒有洩漏審稿或私人資訊。零發現不等於可以安全公開。
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

GRAPHIC_EXT = (".pdf", ".png", ".jpg", ".jpeg", ".eps", ".svg", ".gif", ".tif", ".tiff")
BUILD_EXT = (".aux", ".log", ".out", ".synctex.gz", ".synctex", ".fls", ".fdb_latexmk", ".blg", ".toc",
             ".lof", ".lot", ".bcf", ".run.xml", ".nav", ".snm", ".xdv", ".dvi")
SUPPORT_EXT = (".sty", ".cls", ".bst", ".clo", ".cfg", ".def", ".ttf", ".otf", ".tfm", ".pfb", ".map", ".fd",
               ".enc", ".vf", ".ist", ".bbx", ".cbx", ".lbx")
SYSTEM_NAMES = {".DS_Store", "Thumbs.db", "desktop.ini"}
SKIP_DIRS = {".git", "__MACOSX", ".svn", ".hg"}
SUSPECT_NAME = re.compile(
    r"(^|[^a-z])(rebuttal|response|reply|review|reviews|old|backup|bak|draft|copy|archive|unused|deprecated"
    r"|tmp|temp|v\d+)($|[^a-z])|副本|舊|回覆", re.IGNORECASE)
IF_TOKEN = re.compile(r"\\(iffalse|if[A-Za-z@]*|fi)(?![A-Za-z@])|\\(begin|end)\{comment\}")

COMMENT = re.compile(r"(?<!\\)%(.*)$")
INPUT = re.compile(r"\\(?:input|include|subfile)\s*\{([^}]+)\}|\\input\s+([^\s{}\\]+)")
IMPORT = re.compile(r"\\(?:sub)?(?:import|inputfrom|includefrom)\*?\s*\{([^}]*)\}\s*\{([^}]+)\}")
GRAPHICS = re.compile(r"\\(?:includegraphics\*?|includesvg|includepdf|begin\{overpic\})\s*(?:\[[^\]]*\])?\s*\{([^}]+)\}")
GRAPHICSPATH = re.compile(r"\\graphicspath\s*\{((?:\{[^}]*\}\s*)+)\}")
BIBLIOGRAPHY = re.compile(r"\\bibliography\s*\{([^}]+)\}")
ADDBIB = re.compile(r"\\(?:addbibresource|addglobalbib)\s*(?:\[[^\]]*\])?\s*\{([^}]+)\}")
BIBSTYLE = re.compile(r"\\bibliographystyle\s*\{([^}]+)\}")
PACKAGE = re.compile(r"\\(?:usepackage|RequirePackage)\s*(?:\[[^\]]*\])?\s*\{([^}]+)\}")
DOCCLASS = re.compile(r"\\documentclass\s*(?:\[[^\]]*\])?\s*\{([^}]+)\}")
TODO = re.compile(r"\bTODO\b|\bFIXME\b|\bXXX\b|\\todo\b")
MACRO_DEF = re.compile(r"\\(?:newcommand|renewcommand|providecommand|DeclareRobustCommand)\*?\s*\{?\\([A-Za-z@]+)\}?"
                       r"\s*(?:\[(\d)\])?(?:\[[^\]]*\])?\s*\{")
DEF_DEF = re.compile(r"\\def\\([A-Za-z@]+)(#\d)*\s*\{")


def strip_comment(line: str) -> str:
    return COMMENT.sub("", line)


def read_tex(path: Path) -> list[str]:
    return path.read_text(encoding="utf-8", errors="replace").splitlines()


def code_text(path: Path) -> str:
    return "\n".join(strip_comment(line) for line in read_tex(path))


def finding(level: str, code: str, detail: str, where: list[str] | None = None) -> dict:
    item = {"level": level, "code": code, "detail": detail}
    if where:
        item["where"] = where[:10]
        if len(where) > 10:
            item["more"] = len(where) - 10
    return item


def list_files(root: Path) -> tuple[list[Path], bool]:
    files, has_git = [], False
    for path in sorted(root.rglob("*")):
        rel = path.relative_to(root)
        if any(part in SKIP_DIRS for part in rel.parts):
            has_git = has_git or rel.parts[0] == ".git"
            continue
        if path.is_file():
            files.append(path)
    return files, has_git


def resolve(root: Path, name: str, exts: tuple[str, ...], prefixes: list[str]) -> Path | None:
    name = name.strip()
    for prefix in prefixes:
        base = root / prefix / name
        candidates = [base] if base.suffix.lower() in exts else []
        candidates += [base.with_name(base.name + ext) for ext in exts]
        for cand in candidates:
            if cand.is_file():
                return cand.resolve()
    return None


def macro_body(text: str, start: int) -> str:
    """從 { 之後取到對應的 }。"""
    depth, i = 1, start
    while i < len(text) and depth:
        depth += {"{": 1, "}": -1}.get(text[i], 0) if text[i - 1] != "\\" else 0
        i += 1
    return text[start:i - 1]


NOTE_NAME = re.compile(r"note|todo|fixme|comment|remark|revis|review", re.IGNORECASE)
NOTE_TAG = re.compile(r"[A-Za-z]{1,12}\s*:\s*#1|\[[^\]]*#1")


def is_annotation(name: str, body: str) -> bool:
    """作者批註巨集：吃參數、會上色，且帶「XX: #1」或「[… #1]」標籤，或名字像批註（note、todo…）。
    只上色不帶標籤的（例如表格裡標示升降的 \\better、\\hl），不算；只用縮寫上色的批註會漏，交給人看。"""
    if "#1" not in body or not re.search(r"\\(textcolor|color)\b", body):
        return False
    return bool(NOTE_TAG.search(body) or NOTE_NAME.search(name))


def annotation_macros(text: str) -> set[str]:
    names = set()
    for match in MACRO_DEF.finditer(text):
        if match.group(2) and is_annotation(match.group(1), macro_body(text, match.end())):
            names.add(match.group(1))
    for match in DEF_DEF.finditer(text):
        if match.group(2) and is_annotation(match.group(1), macro_body(text, match.end())):
            names.add(match.group(1))
    return names


def check(root: Path, main_name: str | None) -> dict:
    root = root.resolve()
    files, has_git = list_files(root)
    findings: list[dict] = []
    roots_tex = [p for p in files if p.parent == root and p.suffix == ".tex" and DOCCLASS.search(code_text(p))]
    if main_name:
        main = (root / main_name).resolve()
        if not main.is_file():
            raise SystemExit(f"找不到主檔：{main}")
    elif len(roots_tex) == 1:
        main = roots_tex[0].resolve()
    elif (root / "main.tex").is_file():
        main = (root / "main.tex").resolve()
    elif roots_tex:
        raise SystemExit("根目錄有多個含 \\documentclass 的 tex，請用 --main 指定主檔")
    else:
        raise SystemExit("根目錄找不到含 \\documentclass 的 tex，請用 --main 指定主檔")
    others = [p.name for p in roots_tex if p.resolve() != main]
    if others:
        findings.append(finding("必改", "MULTIPLE_MAIN",
                                f"根目錄除了 {main.name} 還有其他主檔；只留目前要公開的版本，其餘本機備份後移出", others))

    # 從主檔沿 \input／\include 走出所有用到的 tex
    used: set[Path] = set()
    unresolved: list[str] = []
    graphics_refs: list[str] = []
    graphic_prefixes = [""]
    bib_refs, style_refs, package_refs, class_refs = [], [], [], []
    queue = [(main, "")]
    while queue:
        path, base = queue.pop()
        if path in used:
            continue
        used.add(path)
        text = code_text(path)
        for match in INPUT.finditer(text):
            name = (match.group(1) or match.group(2)).strip()
            target = resolve(root, name, (".tex",), [base, ""])
            if target:
                queue.append((target, base))
            elif "\\" in name or "#" in name:
                unresolved.append(f"{path.relative_to(root)}：{name}")
            elif not name.endswith((".bbl", ".sty", ".cls")):
                unresolved.append(f"{path.relative_to(root)}：{name}（找不到）")
        for match in IMPORT.finditer(text):
            target = resolve(root, match.group(2), (".tex",), [match.group(1), base + match.group(1)])
            if target:
                queue.append((target, str(Path(base) / match.group(1))))
            else:
                unresolved.append(f"{path.relative_to(root)}：{match.group(1)}{match.group(2)}")
        for match in GRAPHICSPATH.finditer(text):
            graphic_prefixes += re.findall(r"\{([^}]*)\}", match.group(1))
        graphics_refs += [m.group(1) for m in GRAPHICS.finditer(text)]
        for regex, bucket in ((BIBLIOGRAPHY, bib_refs), (ADDBIB, bib_refs), (BIBSTYLE, style_refs),
                              (PACKAGE, package_refs), (DOCCLASS, class_refs)):
            for match in regex.finditer(text):
                bucket += [part.strip() for part in match.group(1).split(",") if part.strip()]

    used_files = set(used)
    for name in graphics_refs:
        target = resolve(root, name, GRAPHIC_EXT, graphic_prefixes)
        if target:
            used_files.add(target)
        else:
            unresolved.append(f"圖：{name}" + ("" if "\\" in name else "（找不到）"))
    for refs, ext in ((bib_refs, (".bib",)), (style_refs, (".bst",)), (package_refs, (".sty",)), (class_refs, (".cls",))):
        for name in refs:
            target = resolve(root, name, ext, [""])
            if target:
                used_files.add(target)
                if ext in ((".sty",), (".cls",)):  # 本地模板自己載入的圖（例如機構標誌）
                    for match in GRAPHICS.finditer(code_text(target)):
                        found = resolve(root, match.group(1), GRAPHIC_EXT, graphic_prefixes)
                        if found:
                            used_files.add(found)
    if unresolved:
        findings.append(finding("請看一眼", "UNRESOLVED_PATH",
                                "這些路徑含巨集或找不到檔案，無法判斷用到哪個檔；下方「沒用到」清單可能有誤報", unresolved))

    # 用到的 tex 內容檢查
    macros: set[str] = set()
    for path in sorted(used):
        macros |= annotation_macros(code_text(path))
    comment_hits, hidden_hits, todo_hits, macro_hits = [], [], [], []
    macro_use = re.compile(r"\\(" + "|".join(sorted(map(re.escape, macros))) + r")\s*\{") if macros else None
    for path in sorted(used):
        rel = path.relative_to(root)
        depth, in_comment_env = 0, False
        for number, line in enumerate(read_tex(path), 1):
            where = f"{rel}:{number}"
            comment = COMMENT.search(line)
            if comment and comment.group(1).strip(" \t%-=*#~_.+/|"):
                comment_hits.append(f"{where}  %{comment.group(1).strip()[:60]}")
            code = strip_comment(line)
            hidden_here = depth > 0 or in_comment_env
            for token in IF_TOKEN.finditer(code):
                word, env = token.group(1), token.group(2)
                if env == "begin" and not depth:
                    in_comment_env = hidden_here = True
                elif env == "end" and in_comment_env:
                    in_comment_env = False
                elif word == "iffalse" and not depth and not in_comment_env:
                    depth = 1
                    hidden_here = True
                elif depth and word == "fi":
                    depth -= 1
                elif depth and word:
                    depth += 1  # 被藏起來的段落裡又有 \if…\fi
            leftover = IF_TOKEN.sub("", code).strip()
            if hidden_here and leftover:
                hidden_hits.append(f"{where}  {leftover[:60]}")
            if TODO.search(line):
                todo_hits.append(f"{where}  {line.strip()[:60]}")
            if macro_use and macro_use.search(code) and not MACRO_DEF.search(code) and not DEF_DEF.search(code):
                macro_hits.append(f"{where}  {code.strip()[:60]}")
    if hidden_hits:
        findings.append(finding("必改", "HIDDEN_BLOCK",
                                "\\iffalse 或 comment 環境裡的文字 PDF 看不到，但原始檔公開後看得到", hidden_hits))
    if macro_hits:
        findings.append(finding("必改", "ANNOTATION_MACRO",
                                f"作者批註巨集 {', '.join(chr(92) + m for m in sorted(macros))} 仍被使用；"
                                "把巨集改成空的不夠，批註文字仍留在原始檔裡，要刪掉呼叫處", macro_hits))
    if todo_hits:
        findings.append(finding("必改", "LEFTOVER_TODO", "殘留的待辦標記", todo_hits))
    if comment_hits:
        findings.append(finding("請看一眼", "COMMENTS",
                                f"{len(comment_hits)} 行有 % 註解，公開後都看得到；確認要刪的請先在副本上處理", comment_hits))

    # 沒用到的檔案與雜物
    buckets: dict[str, list[str]] = {}
    for path in files:
        resolved = path.resolve()
        rel = str(path.relative_to(root))
        name = path.name
        if resolved in used_files:
            continue
        if name in SYSTEM_NAMES or name.endswith(BUILD_EXT) or name.startswith(".~") or name.endswith("~"):
            buckets.setdefault("BUILD_ARTIFACT", []).append(rel)
            continue
        if path.suffix == ".bbl" or (path.suffix == ".pdf" and path.parent == root and path.stem == main.stem):
            continue  # .bbl 是 arXiv 需要的；與主檔同名的 PDF 是編譯成品
        if path.parent == root and path.stem.startswith("00README"):
            continue  # arXiv 自己的處理設定檔
        if SUSPECT_NAME.search(path.stem):
            buckets.setdefault("SUSPECT_FILE", []).append(rel)
            continue
        if path.suffix == ".tex":
            buckets.setdefault("UNUSED_TEX", []).append(rel)
        elif path.suffix.lower() in GRAPHIC_EXT:
            buckets.setdefault("UNUSED_GRAPHIC", []).append(rel)
        elif path.suffix == ".bib":
            buckets.setdefault("UNUSED_BIB", []).append(rel)
        elif path.suffix.lower() not in SUPPORT_EXT:
            buckets.setdefault("UNUSED_OTHER", []).append(rel)
    labels = {
        "SUSPECT_FILE": ("必改", "沒被主檔用到，檔名像回覆審稿、舊版或備份；本機備份後移出公開包"),
        "UNUSED_TEX": ("請看一眼", "沒被主檔 \\input／\\include 的 tex"),
        "UNUSED_GRAPHIC": ("請看一眼", "沒被 \\includegraphics 用到的圖"),
        "UNUSED_BIB": ("請看一眼", "沒被引用的 .bib"),
        "UNUSED_OTHER": ("請看一眼", "其他沒被主檔用到的檔案（資料、程式、筆記等）"),
        "BUILD_ARTIFACT": ("請看一眼", "編譯產物與系統檔，公開包通常不需要（.bbl 除外）"),
    }
    for code, (level, detail) in labels.items():
        if code in buckets:
            findings.append(finding(level, code, detail, buckets[code]))
    if has_git:
        findings.append(finding("必改", "GIT_DIR", "資料夾內有 .git，整段版本歷史（含刪掉的舊稿）會一起外流；打包時排除"))
    if bib_refs and not (root / (main.stem + ".bbl")).is_file():
        findings.append(finding("請看一眼", "MISSING_BBL",
                                f"有用參考文獻但沒有 {main.stem}.bbl；arXiv 一般需要附編譯好的 .bbl，以 arXiv 當期說明為準"))

    must = sum(1 for f in findings if f["level"] == "必改")
    return {"root": str(root), "main": str(main.relative_to(root)), "used_tex": len(used),
            "findings": findings, "must_fix": must,
            "note": "只報告、不刪檔。刪什麼由作者決定，刪前先備份。工具看不到圖檔與 PDF 的中繼資料，"
                    "也不判斷文字內容有沒有洩漏審稿或私人資訊；零發現不等於可以安全公開。"}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("root", type=Path, help="LaTeX 專案資料夾（要上傳的那一包）")
    parser.add_argument("--main", help="主檔相對路徑，預設自動找根目錄唯一含 \\documentclass 的 tex 或 main.tex")
    args = parser.parse_args()
    if not args.root.is_dir():
        parser.error(f"不是資料夾：{args.root}")
    result = check(args.root, args.main)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 1 if result["must_fix"] else 0


if __name__ == "__main__":
    sys.exit(main())
