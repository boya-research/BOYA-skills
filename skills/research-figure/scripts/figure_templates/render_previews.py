#!/usr/bin/env python3
"""維護用：用示範資料重畫全部預覽圖（previews/*.png，蓋「示範資料・不可交付」）。

需要 matplotlib。改了範本或 demo 資料後跑一次：
  python render_previews.py
"""

from __future__ import annotations

import importlib.util
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))


def main() -> int:
    ids = [t["id"] for t in json.loads((HERE / "catalog.json").read_text(encoding="utf-8"))["templates"]]
    out = HERE / "previews"
    out.mkdir(exist_ok=True)
    for tid in ids:
        spec = importlib.util.spec_from_file_location(tid, HERE / f"{tid}.py")
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        mod.main(["--demo", "--out", str(out / f"{tid}.png"), "--dpi", "150"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
