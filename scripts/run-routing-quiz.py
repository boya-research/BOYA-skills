#!/usr/bin/env python3
"""路由小測驗：考模型能不能依 ROUTER.md 選對 skill（借鑑 CCFA-Skills tasks-routing，原創重寫）。

受測模型只看到 ROUTER.md 與使用者請求，看不到 expected。真實呼叫需 --confirm-paid-run。
評分：輸出中第一個出現的 skill ID 在 expected 內即算對。
--quiz en 改考英文請求（evals/routing/routing-quiz-en.json）。
"""

from __future__ import annotations

import argparse
import datetime as dt
import importlib.util
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
QUIZZES = {
    "zh": REPO / "evals" / "routing" / "routing-quiz.json",
    "en": REPO / "evals" / "routing" / "routing-quiz-en.json",
}
_spec = importlib.util.spec_from_file_location("run_model_evals", REPO / "scripts" / "run-model-evals.py")
RUNNER = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(RUNNER)


def first_skill(output: str, skills: list[str]) -> str | None:
    hits = []
    for skill in skills:
        match = re.search(rf"(?<![a-z0-9-]){re.escape(skill)}(?![a-z0-9-])", output)
        if match:
            hits.append((match.start(), skill))
    return min(hits)[1] if hits else None


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--provider", choices=("codex", "claude"), required=True)
    parser.add_argument("--model", required=True)
    parser.add_argument("--quiz", choices=sorted(QUIZZES), default="zh", help="which routing quiz to run (default: zh)")
    parser.add_argument("--output-dir", type=Path)
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--confirm-paid-run", action="store_true")
    args = parser.parse_args()
    if not args.dry_run and not args.confirm_paid_run:
        print("error: real model calls may consume quota; pass --confirm-paid-run explicitly", file=sys.stderr)
        return 2
    if not args.dry_run and shutil.which(args.provider) is None:
        print(f"error: {args.provider} CLI not found", file=sys.stderr)
        return 2
    quiz = json.loads(QUIZZES[args.quiz].read_text(encoding="utf-8"))
    skills = sorted(p.parent.name for p in (REPO / "skills").glob("*/SKILL.md"))
    stamp = dt.datetime.now().strftime("%Y%m%d-%H%M%S")
    out_dir = args.output_dir or REPO / "evals" / "results" / f"routing-{args.quiz}-{args.provider}-{args.model}-{stamp}"
    correct = 0
    records = []
    for item in quiz["items"]:
        prompt = (
            f"Read {REPO / 'ROUTER.md'}. Which single Boya skill should handle the user request below? "
            "Answer with the skill ID first, then one sentence of reason.\n\n"
            f"User request:\n{item['prompt']}"
        )
        command = RUNNER.command_for(args.provider, args.model, prompt)
        if args.dry_run:
            print(json.dumps({"id": item["id"], "command": command}, ensure_ascii=False))
            continue
        completed = subprocess.run(command, cwd=REPO, text=True, capture_output=True, check=False)
        chosen = first_skill(completed.stdout, skills)
        ok = chosen in item["expected"]
        correct += ok
        records.append({"id": item["id"], "expected": item["expected"], "chosen": chosen, "pass": ok,
                        "output": completed.stdout.strip(), "returncode": completed.returncode})
        print(f"{item['id']}: chosen={chosen} pass={ok}")
    if not args.dry_run:
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / "routing.jsonl").write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in records), encoding="utf-8")
        print(f"routing score: {correct}/{len(records)}  results: {out_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
