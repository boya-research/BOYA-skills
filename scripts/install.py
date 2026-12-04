#!/usr/bin/env python3
"""安裝或更新 Boya skills，保留使用者修改、只清理自己裝過且未被改動的淘汰檔（標準庫）。

借鑑 CCFA-Skills 的 install_release.py（MIT），原創重寫、大幅縮小。

用法：
  python3 scripts/install.py --target ~/.claude/skills --dry-run   # 先看會寫哪些路徑
  python3 scripts/install.py --target ~/.claude/skills

會寫入：
  <target>/<skill>/...            25 個 skill 目錄
  <target>/../knowledge/...       skill 內 `../../knowledge/` 連結指向的共用知識卡
  <target>/../templates/...       skill 內提到的範本
  <target>/.boya-install.json     安裝收據（記錄每個由本工具寫入的檔案雜湊）

規則：
- 目的地沒有該檔：寫入。
- 目的地與新版相同：略過。
- 目的地與收據記錄相同（使用者沒改過）：更新成新版。
- 目的地被使用者改過，或不是本工具裝的：不覆蓋，新版另存成 `<檔名>.boya-new`，列入衝突。
- 收據裡有、新版已刪除的檔：使用者沒改過才刪；改過就保留並列出。
- 1.x 舊技術 ID 的目錄只提醒，不自動刪。
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
RECEIPT = ".boya-install.json"
SHARED_DIRS = ("knowledge", "templates")
SKIP_PARTS = {"__pycache__", ".DS_Store"}


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def source_files(source: Path, target: Path) -> dict[str, Path]:
    """回傳 {相對於 target.parent 的路徑: 來源檔}。"""
    files: dict[str, Path] = {}
    for skill_dir in sorted((source / "skills").iterdir()):
        if not (skill_dir / "SKILL.md").is_file():
            continue
        for path in sorted(skill_dir.rglob("*")):
            if path.is_file() and not SKIP_PARTS.intersection(path.parts) and path.suffix != ".pyc":
                files[f"{target.name}/{skill_dir.name}/{path.relative_to(skill_dir).as_posix()}"] = path
    for shared in SHARED_DIRS:
        for path in sorted((source / shared).rglob("*")):
            if path.is_file() and not SKIP_PARTS.intersection(path.parts):
                files[f"{shared}/{path.relative_to(source / shared).as_posix()}"] = path
    return files


def old_skill_ids(source: Path) -> set[str]:
    text = (source / "scripts" / "check-skills.py").read_text(encoding="utf-8")
    start = text.find("OLD_SKILLS")
    block = text[start:text.find("}", start)] if start >= 0 else ""
    return {part.split('"')[1] for part in block.splitlines() if part.strip().startswith('"')}


def plan(source: Path, target: Path) -> dict:
    root = target.parent
    receipt_path = target / RECEIPT
    receipt = json.loads(receipt_path.read_text(encoding="utf-8")) if receipt_path.is_file() else {"files": {}}
    managed: dict[str, str] = receipt.get("files", {})
    new_files = source_files(source, target)
    actions = {"write": [], "update": [], "same": [], "conflict": [], "remove": [], "keep_modified": []}
    for rel, src in new_files.items():
        dest = root / rel
        if not dest.exists():
            actions["write"].append(rel)
        elif digest(dest) == digest(src):
            actions["same"].append(rel)
        elif managed.get(rel) == digest(dest):
            actions["update"].append(rel)
        else:
            actions["conflict"].append(rel)
    for rel, recorded in managed.items():
        if rel in new_files:
            continue
        dest = root / rel
        if dest.is_file():
            (actions["remove"] if digest(dest) == recorded else actions["keep_modified"]).append(rel)
    legacy = sorted(name for name in old_skill_ids(source) if (target / name).is_dir())
    return {"root": str(root), "target": str(target), "actions": actions, "legacy_dirs": legacy,
            "new_files": {rel: str(src) for rel, src in new_files.items()}, "managed": managed}


def apply(result: dict) -> None:
    root = Path(result["root"])
    new_files = {rel: Path(src) for rel, src in result["new_files"].items()}
    managed = dict(result["managed"])
    for rel in result["actions"]["write"] + result["actions"]["update"]:
        dest = root / rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(new_files[rel].read_bytes())
        managed[rel] = digest(dest)
    for rel in result["actions"]["same"]:
        managed.setdefault(rel, digest(root / rel))
    for rel in result["actions"]["conflict"]:
        side = root / (rel + ".boya-new")
        side.write_bytes(new_files[rel].read_bytes())
    for rel in result["actions"]["remove"]:
        (root / rel).unlink()
        managed.pop(rel, None)
        parent = (root / rel).parent
        while parent != root and parent.is_dir() and not any(parent.iterdir()):
            parent.rmdir()
            parent = parent.parent
    for rel in result["actions"]["keep_modified"]:
        managed.pop(rel, None)
    version = json.loads((REPO / "skills-manifest.json").read_text(encoding="utf-8")).get("version")
    target = Path(result["target"])
    target.mkdir(parents=True, exist_ok=True)
    (target / RECEIPT).write_text(json.dumps({"owner": "boya-install", "version": version, "files": managed},
                                             ensure_ascii=False, indent=2, sort_keys=True), encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--target", required=True, type=Path, help="agent 的 skills 目錄，例如 ~/.claude/skills")
    parser.add_argument("--source", type=Path, default=REPO)
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    target = args.target.expanduser().resolve()
    result = plan(args.source.resolve(), target)
    summary = {key: len(value) for key, value in result["actions"].items()}
    report = {"target": str(target), "shared_root": result["root"], "summary": summary,
              "conflict": result["actions"]["conflict"], "remove": result["actions"]["remove"],
              "keep_modified": result["actions"]["keep_modified"], "legacy_dirs": result["legacy_dirs"],
              "dry_run": args.dry_run}
    if not args.dry_run:
        apply(result)
    print(json.dumps(report, ensure_ascii=False, indent=2))
    if result["legacy_dirs"]:
        print("提醒：發現 1.x 舊技術 ID 目錄，請依 GUIDE.md 的 2.0 遷移表確認後手動移除。", file=sys.stderr)
    if result["actions"]["conflict"]:
        print("提醒：有檔案被你改過，未覆蓋；新版另存為 .boya-new，請比對後自行合併。", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
