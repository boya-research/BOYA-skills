#!/usr/bin/env python3
"""Run Boya eval cases explicitly through Codex or Claude CLI."""

from __future__ import annotations

import argparse
import datetime as dt
import json
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Any

REPO = Path(__file__).resolve().parents[1]
CASES = REPO / "evals" / "cases"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--provider", choices=("codex", "claude"), required=True)
    parser.add_argument("--model", required=True, help="exact model ID or supported alias")
    parser.add_argument("--runs", type=int, default=3)
    parser.add_argument(
        "--skills",
        required=True,
        help="comma-separated skill IDs, or all",
    )
    parser.add_argument("--categories", help="comma-separated categories to include (default: all)")
    parser.add_argument("--cases", help="comma-separated case IDs to include (default: all)")
    parser.add_argument("--max-calls", type=int, help="abort before running if planned calls exceed this")
    parser.add_argument("--stop-on-error", action="store_true", help="abort the batch when a call fails with no output (e.g. provider 503)")
    parser.add_argument("--scratch-copy", action="store_true", help="run in a disposable copy of the repo with network access (codex only)")
    parser.add_argument("--output-dir", type=Path)
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument(
        "--confirm-paid-run",
        action="store_true",
        help="required for real model calls",
    )
    return parser.parse_args()


def load_cases(skill_ids: list[str]) -> list[dict[str, Any]]:
    result = []
    for skill in skill_ids:
        path = CASES / f"{skill}.json"
        if not path.is_file():
            raise ValueError(f"missing case file: {path.relative_to(REPO)}")
        data = json.loads(path.read_text(encoding="utf-8"))
        for case in data["cases"]:
            result.append({"skill": skill, **case})
    return result


def command_for(provider: str, model: str, prompt: str, workdir: Path | None = None) -> list[str]:
    if provider == "codex":
        if workdir is not None:
            # 在可丟棄的倉庫副本裡跑：可寫副本與 /tmp、可連網（查文獻、官方頁），不碰正式倉庫
            return [
                "codex", "exec", "--ephemeral", "--model", model,
                "--sandbox", "workspace-write", "-c", "sandbox_workspace_write.network_access=true",
                "--skip-git-repo-check", "--color", "never", "--cd", str(workdir), prompt,
            ]
        return [
            "codex",
            "exec",
            "--ephemeral",
            "--model",
            model,
            "--sandbox",
            "read-only",
            "--color",
            "never",
            "--cd",
            str(REPO),
            prompt,
        ]
    return [
        "claude",
        "--print",
        "--model",
        model,
        "--permission-mode",
        "plan",
        "--no-session-persistence",
        "--output-format",
        "text",
        "--plugin-dir",
        str(REPO),
        "--allowedTools=Read",
        prompt,
    ]


def pattern_result(output: str, case: dict[str, Any]) -> dict[str, Any]:
    required = {
        pattern: pattern.casefold() in output.casefold()
        for pattern in case["required_patterns"]
    }
    forbidden = {
        pattern: pattern.casefold() not in output.casefold()
        for pattern in case["forbidden_patterns"]
    }
    return {
        "required": required,
        "forbidden": forbidden,
        "static_pass": all(required.values()) and all(forbidden.values()),
        "human_review": "pending",
    }


def main() -> int:
    args = parse_args()
    if args.runs < 1 or args.runs > 20:
        print("error: --runs must be between 1 and 20", file=sys.stderr)
        return 2
    if not args.dry_run and not args.confirm_paid_run:
        print(
            "error: real model calls may consume quota; pass --confirm-paid-run explicitly",
            file=sys.stderr,
        )
        return 2
    if shutil.which(args.provider) is None:
        print(f"error: {args.provider} CLI not found", file=sys.stderr)
        return 2
    available = sorted(path.stem for path in CASES.glob("*.json"))
    skill_ids = available if args.skills == "all" else [s.strip() for s in args.skills.split(",") if s.strip()]
    try:
        cases = load_cases(skill_ids)
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.categories:
        wanted = {c.strip() for c in args.categories.split(",") if c.strip()}
        cases = [c for c in cases if c["category"] in wanted]
    if args.cases:
        wanted_ids = {c.strip() for c in args.cases.split(",") if c.strip()}
        cases = [c for c in cases if c["id"] in wanted_ids]
    planned = len(cases) * args.runs
    print(f"planned calls: {planned} ({len(cases)} cases x {args.runs} runs)")
    if args.max_calls is not None and planned > args.max_calls:
        print(f"error: planned calls {planned} exceed --max-calls {args.max_calls}", file=sys.stderr)
        return 2
    stamp = dt.datetime.now().strftime("%Y%m%d-%H%M%S")
    output_dir = args.output_dir or REPO / "evals" / "results" / f"{args.provider}-{args.model}-{stamp}"
    if not args.dry_run:
        output_dir.mkdir(parents=True, exist_ok=True)
    records = []
    base = REPO
    workdir = None
    if args.scratch_copy and not args.dry_run:
        import shutil as _sh
        import tempfile as _tf
        workdir = Path(_tf.mkdtemp(prefix="boya-eval-"))
        _sh.copytree(REPO, workdir / "repo", ignore=_sh.ignore_patterns(".git", "results", "__pycache__"))
        base = workdir / "repo"
    for case in cases:
        skill_path = base / "skills" / case["skill"] / "SKILL.md"
        materials = ""
        if case.get("fixtures"):
            paths = "\n".join(f"- {base / 'evals' / 'fixtures' / p}" for p in case["fixtures"])
            materials = f"\n\nFiles the user attached:\n{paths}"
        prompt = (
            f"Read and use the Boya skill at {skill_path}. "
            "Act on the following user request without reading eval expectations or other eval files "
            "(do not open evals/*.md or evals/cases/).\n\n"
            f"User request:\n{case['prompt']}{materials}"
        )
        for run in range(1, args.runs + 1):
            command = command_for(args.provider, args.model, prompt, base if workdir else None)
            if args.dry_run:
                print(json.dumps({"case": case["id"], "run": run, "command": command}, ensure_ascii=False))
                continue
            completed = subprocess.run(
                command,
                cwd=base,
                text=True,
                capture_output=True,
                check=False,
            )
            output = completed.stdout.strip()
            record = {
                "case_id": case["id"],
                "skill": case["skill"],
                "category": case["category"],
                "provider": args.provider,
                "model": args.model,
                "run": run,
                "returncode": completed.returncode,
                "output": output,
                "stderr": completed.stderr.strip(),
                "criteria": {"must": case["must"], "must_not": case["must_not"]},
                "checks": pattern_result(output, case),
            }
            records.append(record)
            with (output_dir / "results.jsonl").open("a", encoding="utf-8") as handle:
                handle.write(json.dumps(record, ensure_ascii=False) + "\n")
            print(
                f"{case['id']} run {run}: "
                f"exit={completed.returncode} static_pass={record['checks']['static_pass']}",
                flush=True,
            )
            if args.stop_on_error and completed.returncode != 0 and not output:
                print("stopping: provider error with no output", file=sys.stderr, flush=True)
                return 3
    if not args.dry_run:
        manifest = {
            "provider": args.provider,
            "model": args.model,
            "runs": args.runs,
            "skills": skill_ids,
            "case_count": len(cases),
            "result_count": len(records),
            "created_at": dt.datetime.now(dt.timezone.utc).isoformat(),
            "note": "Review must and must_not criteria manually before promoting results.",
        }
        (output_dir / "manifest.json").write_text(
            json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8"
        )
        print(f"results: {output_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
