#!/usr/bin/env python3
"""Boya 圖表範本庫：找範本、看說明、複製到工作夾。只用標準庫。

用法：
  python3 templates.py search 前後測 配對        # 依關係或關鍵詞找範本
  python3 templates.py list                       # 列出全部
  python3 templates.py show paired_slope          # 看用途、資料欄位、限制與預覽圖路徑
  python3 templates.py copy paired_slope --to figures/   # 複製範本與共用檔到作者的工作夾
  python3 templates.py copy forest --to figures/ --lang r # R（ggplot2）版；有 R 版的範本見 list 的「R」標記

複製後在作者工作夾裡改範本開頭的 COLUMNS／LABELS，接作者的真實 CSV：
  python figures/paired_slope.py --data data.csv --out figures/fig3.pdf
不覆寫已存在的檔案。
"""

from __future__ import annotations

import argparse
import json
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SHARED = {"python": [HERE / "_figkit.py", HERE.parent / "plot_style.py"],
          "r": [HERE / "r" / "_figkit.R", HERE.parent / "theme_boya.R"]}


def load() -> list[dict]:
    return json.loads((HERE / "catalog.json").read_text(encoding="utf-8"))["templates"]


def score(t: dict, terms: list[str]) -> int:
    hay = " ".join([t["id"], t["title"], t["relation"], t["field"], " ".join(t["keywords"])]).lower()
    total = 0
    for term in terms:
        term = term.lower()
        if term in hay:
            total += 3 if term in (k.lower() for k in t["keywords"]) else 1
        else:  # 中文詞拆字：兩字以上的詞，命中一半以上字元也算弱相關
            chars = [c for c in term if not c.isascii()]
            if len(chars) >= 2 and sum(c in hay for c in chars) * 2 >= len(chars):
                total += 1
    return total


def describe(t: dict, full: bool = False) -> str:
    line = f"{t['id']:<18}［{t['field']}］{'［R］' if t.get('r') else ''}{t['title']}：{t['relation']}"
    if not full:
        return line
    cols = "、".join(f"{k}＝{v}" for k, v in t["columns"].items())
    return "\n".join([
        line,
        f"  資料欄位（示範檔的欄名）：{cols}",
        f"  需要：{t['needs']}",
        f"  不適用：{t['avoid']}",
        f"  預設寬度：{t['width_mm']} mm",
        f"  預覽圖（示範資料）：{HERE / 'previews' / (t['id'] + '.png')}",
        f"  範本程式：{HERE / (t['id'] + '.py')}" + (f"；R 版：{HERE / 'r' / (t['id'] + '.R')}" if t.get("r") else ""),
    ])


def copy(t: dict, dest: Path, lang: str = "python") -> list[str]:
    if lang == "r" and not t.get("r"):
        raise SystemExit(f"{t['id']} 還沒有 R 版；可用 Python 版，或照 R 版範本的寫法自己改。")
    main_file = HERE / f"{t['id']}.py" if lang == "python" else HERE / "r" / f"{t['id']}.R"
    dest.mkdir(parents=True, exist_ok=True)
    done = []
    for src in [main_file, *SHARED[lang]]:
        target = dest / src.name
        if target.exists():
            done.append(f"略過（已存在，不覆寫）：{target}")
            continue
        shutil.copy2(src, target)
        done.append(f"已複製：{target}")
    return done


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = p.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("search")
    s.add_argument("terms", nargs="+")
    s.add_argument("--limit", type=int, default=5)
    sub.add_parser("list")
    sh = sub.add_parser("show")
    sh.add_argument("id")
    c = sub.add_parser("copy")
    c.add_argument("id")
    c.add_argument("--to", type=Path, required=True)
    c.add_argument("--lang", choices=["python", "r"], default="python")
    args = p.parse_args(argv)

    templates = load()
    by_id = {t["id"]: t for t in templates}
    if args.cmd == "list":
        print("\n".join(describe(t) for t in templates))
    elif args.cmd == "search":
        ranked = sorted(((score(t, args.terms), t) for t in templates), key=lambda x: -x[0])
        hits = [t for sc, t in ranked if sc > 0][:args.limit]
        if not hits:
            print("沒有找到相符的範本。用 list 看全部；範本庫只收常見圖型，找不到就照 references/chart-selection.md 自己寫。")
            return 1
        print("\n\n".join(describe(t, full=True) for t in hits))
    else:
        if args.id not in by_id:
            print(f"沒有這個範本：{args.id}；可用：{', '.join(by_id)}", file=sys.stderr)
            return 2
        if args.cmd == "show":
            print(describe(by_id[args.id], full=True))
        else:
            print("\n".join(copy(by_id[args.id], args.to, args.lang)))
            ext = ".py" if args.lang == "python" else ".R"
            print(f"下一步：改 {args.to / (args.id + ext)} 開頭的 COLUMNS 與 LABELS，再用 --data 接真實資料。")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
