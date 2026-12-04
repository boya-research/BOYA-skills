#!/usr/bin/env python3
"""建立 LaTeX 論文專案骨架，不覆蓋任何既有檔案（標準庫）。

借鑑 CCFA-Skills 的 ccf-project-scaffolder（MIT），原創重寫。不內建、不下載任何會議或期刊模板：
作者從當屆官方頁下載模板後，用 --template-dir 指給本工具，原樣複製。各節檔只放標題與待寫標記，
不產生任何研究內容。

用法：
  python3 scaffold_latex.py --dest paper/ --template-dir ~/Downloads/conf-template \\
      --sections introduction related-work method experiments conclusion --dry-run
"""

from __future__ import annotations

import argparse
import json
import shutil
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]
DEFAULT_SECTIONS = ["introduction", "related-work", "method", "experiments", "conclusion"]
GITIGNORE = "*.aux\n*.bbl\n*.blg\n*.log\n*.out\n*.toc\n*.fdb_latexmk\n*.fls\n*.synctex.gz\nbuild/\n"


def title_of(slug: str) -> str:
    return slug.replace("-", " ").title()


def plan(dest: Path, template_dir: Path | None, sections: list[str], doc_class: str) -> list[tuple[str, Path, object]]:
    """回傳 (動作, 目的地, 內容或來源) 清單；動作為 write、copy 或 skip。"""
    items: list[tuple[Path, object]] = []
    has_template_main = False
    if template_dir:
        for src in sorted(template_dir.rglob("*")):
            if src.is_file():
                rel = src.relative_to(template_dir)
                items.append((dest / rel, src))
                if src.suffix == ".tex" and "\\documentclass" in src.read_text(encoding="utf-8", errors="ignore"):
                    has_template_main = True
    for slug in sections:
        items.append((dest / "sections" / f"{slug}.tex", f"\\section{{{title_of(slug)}}}\n\\label{{sec:{slug}}}\n\n% 待作者撰寫\n"))
    for folder in ("figures", "tables"):
        items.append((dest / folder / ".gitkeep", ""))
    items.append((dest / "bib" / "refs.bib", "% 參考文獻：只放已查核的條目\n"))
    items.append((dest / ".gitignore", GITIGNORE))
    profile = REPO / "templates" / "venue-profile.json"
    if profile.is_file():
        items.append((dest / "venue-profile.json", profile))
    if not has_template_main:
        inputs = "\n".join(f"\\input{{sections/{slug}}}" for slug in sections)
        items.append((dest / "main.tex", f"\\documentclass{{{doc_class}}}\n\\begin{{document}}\n\n{inputs}\n\n"
                                          "\\bibliographystyle{plain}\n\\bibliography{bib/refs}\n\\end{document}\n"))
    actions = []
    for target, content in items:
        if target.exists():
            actions.append(("skip", target, content))
        else:
            actions.append(("copy" if isinstance(content, Path) else "write", target, content))
    return actions


def apply(actions) -> None:
    for action, target, content in actions:
        if action == "skip":
            continue
        target.parent.mkdir(parents=True, exist_ok=True)
        if action == "copy":
            shutil.copy2(content, target)
        else:
            target.write_text(content, encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--dest", required=True, type=Path)
    parser.add_argument("--template-dir", type=Path, help="作者從官方頁下載並解壓的模板資料夾")
    parser.add_argument("--sections", nargs="+", default=DEFAULT_SECTIONS)
    parser.add_argument("--class", dest="doc_class", default="article", help="沒有模板時 main.tex 用的文件類別")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    actions = plan(args.dest, args.template_dir, args.sections, args.doc_class)
    if not args.dry_run:
        apply(actions)
    report = {"dest": str(args.dest), "dry_run": args.dry_run,
              "created": [str(t) for a, t, _ in actions if a != "skip"],
              "skipped_existing": [str(t) for a, t, _ in actions if a == "skip"]}
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
