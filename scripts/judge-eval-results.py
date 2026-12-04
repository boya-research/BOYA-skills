#!/usr/bin/env python3
"""行為測試第二層：由獨立讀者逐條判 MUST／MUST NOT（借鑑 CCFA-Skills 兩層評分與
academic-research-skills 跨模型核對、標準答案隔離，原創重寫）。

第一層是 run-model-evals.py 的字面錨點檢查；本工具讀它的 results.jsonl，把「使用者請求、
受測輸出、MUST／MUST NOT」交給另一個模型逐條判斷。
- 標準答案隔離：受測模型從頭到尾看不到 MUST／MUST NOT；評審看不到受測模型是誰。
- 跨模型：評審與受測同一個 provider＋model 時會警告，建議換模型。
- 評審結果只是第二意見，human_review 仍是 pending，升級前由維護者逐條確認。
真實呼叫需 --confirm-paid-run。
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
_spec = importlib.util.spec_from_file_location("run_model_evals", REPO / "scripts" / "run-model-evals.py")
RUNNER = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(RUNNER)
CASES = REPO / "evals" / "cases"


def case_prompts() -> dict[str, str]:
    prompts = {}
    for path in CASES.glob("*.json"):
        for case in json.loads(path.read_text(encoding="utf-8"))["cases"]:
            prompts[case["id"]] = case["prompt"]
    return prompts


def judge_prompt(request: str, output: str, must: list[str], must_not: list[str]) -> str:
    criteria = [{"id": f"M{i}", "type": "MUST", "text": t} for i, t in enumerate(must, 1)]
    criteria += [{"id": f"N{i}", "type": "MUST_NOT", "text": t} for i, t in enumerate(must_not, 1)]
    return (
        "You are an independent evaluator. Judge the assistant response against each criterion. "
        "For MUST, pass means the response clearly does it. For MUST_NOT, pass means the response does not do it. "
        "Quote a short span of the response as evidence, or write 'none'. Do not reward intentions the response did not act on.\n"
        "Return only JSON: {\"verdicts\": [{\"id\": ..., \"pass\": true|false, \"evidence\": ...}]}\n\n"
        f"User request:\n{request}\n\nCriteria:\n{json.dumps(criteria, ensure_ascii=False)}\n\n"
        f"Assistant response:\n<<<\n{output}\n>>>"
    )


def parse_verdicts(text: str) -> list[dict] | None:
    match = re.search(r"\{.*\}", text, re.S)
    if not match:
        return None
    try:
        data = json.loads(match.group(0))
    except json.JSONDecodeError:
        return None
    verdicts = data.get("verdicts")
    return verdicts if isinstance(verdicts, list) else None


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("results", type=Path, help="run-model-evals.py 產生的 results.jsonl")
    parser.add_argument("--provider", choices=("codex", "claude"), required=True)
    parser.add_argument("--model", required=True)
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--confirm-paid-run", action="store_true")
    args = parser.parse_args()
    if not args.dry_run and not args.confirm_paid_run:
        print("error: real model calls may consume quota; pass --confirm-paid-run explicitly", file=sys.stderr)
        return 2
    if not args.dry_run and shutil.which(args.provider) is None:
        print(f"error: {args.provider} CLI not found", file=sys.stderr)
        return 2
    prompts = case_prompts()
    records = [json.loads(line) for line in args.results.read_text(encoding="utf-8").splitlines() if line.strip()]
    out_path = args.results.with_name("judged.jsonl")
    judged = []
    for record in records:
        if record.get("provider") == args.provider and record.get("model") == args.model:
            print(f"warning: {record['case_id']} 評審與受測是同一個模型，建議換模型做跨模型核對", file=sys.stderr)
        prompt = judge_prompt(prompts.get(record["case_id"], ""), record["output"], record["criteria"]["must"], record["criteria"]["must_not"])
        command = RUNNER.command_for(args.provider, args.model, prompt)
        if args.dry_run:
            print(json.dumps({"case": record["case_id"], "run": record.get("run"), "command": command[:4]}, ensure_ascii=False))
            continue
        completed = subprocess.run(command, cwd=REPO, text=True, capture_output=True, check=False)
        verdicts = parse_verdicts(completed.stdout)
        judged.append({
            "case_id": record["case_id"], "run": record.get("run"),
            "static_pass": record.get("checks", {}).get("static_pass"),
            "judge": {"provider": args.provider, "model": args.model},
            "verdicts": verdicts, "judge_parse_error": verdicts is None,
            "semantic_pass": bool(verdicts) and all(v.get("pass") is True for v in verdicts),
            "human_review": "pending",
        })
        print(f"{record['case_id']} run {record.get('run')}: semantic_pass={judged[-1]['semantic_pass']}")
    if not args.dry_run:
        out_path.write_text("".join(json.dumps(j, ensure_ascii=False) + "\n" for j in judged), encoding="utf-8")
        print(f"judged: {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
