#!/usr/bin/env python3
"""有預算的探索實驗迭代（標準庫）。研究者先簽合約，迭代只在合約內進行。

設計參考 CCFA-Skills 的 research_loop.py 與 campaign_budget.py（MIT），原創重寫、大幅縮小。

合約（JSON，由研究者確認）：
  objective        這輪探索要回答什麼
  editable_files   可以改的檔案（相對專案根目錄）
  protected_files  評估腳本、資料切分與測試集等不能改的檔案；每次執行前比對雜湊
  command          執行指令（argv 清單，不經 shell），必須含 {metrics}，評估腳本把結果 JSON 寫到該路徑
  metric           {"name": 指標名, "direction": "max" 或 "min", "min_delta": 至少要進步多少}
  budgets          {"max_attempts": 總次數（含基線與失敗）, "max_seconds": 總時間, "timeout_seconds": 單次上限}

子命令：
  init    --project P --contract C --workdir W   凍結合約、快照可改檔、記錄受保護檔雜湊
  run     --workdir W --id ID --hypothesis TEXT  執行一次；每個 ID 只能跑一次；第一次成功的執行是基線
  decide  --workdir W --id ID --action keep|restore --reason TEXT
          keep：只有比目前最佳進步超過 min_delta 才能保留；restore：可改檔還原成目前最佳
  status  --workdir W                            列出用量、最佳結果與全部紀錄

所有結果都是探索性的；正式結論照預註冊另跑，交 experiment-analysis。雜湊比對是完整性檢查，不是沙箱。
"""

from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import shutil
import subprocess
import sys
import time
from pathlib import Path

LABEL = "探索性結果：用於選方向，不是正式結論；正式實驗照預註冊另跑"


class LoopError(Exception):
    pass


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest() if path.is_file() else "missing"


def now() -> str:
    return dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")


def load_state(workdir: Path) -> dict:
    path = workdir / "state.json"
    if not path.is_file():
        raise LoopError("找不到 state.json，請先 init")
    return json.loads(path.read_text(encoding="utf-8"))


def save_state(workdir: Path, state: dict) -> None:
    tmp = workdir / "state.json.tmp"
    tmp.write_text(json.dumps(state, ensure_ascii=False, indent=2), encoding="utf-8")
    tmp.replace(workdir / "state.json")


def log(workdir: Path, event: dict) -> None:
    with (workdir / "log.jsonl").open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(dict(event, at=now()), ensure_ascii=False) + "\n")


def validate(contract: dict) -> dict:
    required = {"objective", "editable_files", "protected_files", "command", "metric", "budgets"}
    missing = required - set(contract)
    if missing:
        raise LoopError(f"合約缺欄位：{', '.join(sorted(missing))}")
    editable, protected = contract["editable_files"], contract["protected_files"]
    if not editable or not protected:
        raise LoopError("editable_files 與 protected_files 都不能是空的")
    if set(editable) & set(protected):
        raise LoopError("同一個檔案不能同時可改又受保護")
    for name in editable + protected:
        if Path(name).is_absolute() or ".." in Path(name).parts:
            raise LoopError(f"路徑必須在專案內：{name}")
    command = contract["command"]
    if not isinstance(command, list) or not command or not any("{metrics}" in part for part in command):
        raise LoopError("command 必須是含 {metrics} 的 argv 清單")
    metric = contract["metric"]
    if metric.get("direction") not in ("max", "min") or not metric.get("name") or float(metric.get("min_delta", -1)) < 0:
        raise LoopError("metric 需要 name、direction（max／min）與非負的 min_delta")
    budgets = contract["budgets"]
    for key in ("max_attempts", "max_seconds", "timeout_seconds"):
        if not isinstance(budgets.get(key), (int, float)) or budgets[key] <= 0:
            raise LoopError(f"budgets.{key} 必須是正數")
    return contract


def snapshot(project: Path, names: list[str], dest: Path) -> dict:
    dest.mkdir(parents=True, exist_ok=True)
    hashes = {}
    for name in names:
        src = project / name
        if not src.is_file():
            raise LoopError(f"找不到可改檔：{name}")
        target = dest / name
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, target)
        hashes[name] = sha(src)
    return hashes


def init(project: Path, contract_path: Path, workdir: Path) -> dict:
    if (workdir / "state.json").exists():
        raise LoopError("workdir 已有紀錄；不覆蓋，請換一個 workdir")
    contract = validate(json.loads(contract_path.read_text(encoding="utf-8")))
    workdir.mkdir(parents=True, exist_ok=True)
    protected = {name: sha(project / name) for name in contract["protected_files"]}
    if "missing" in protected.values():
        raise LoopError("受保護檔有缺：" + ", ".join(k for k, v in protected.items() if v == "missing"))
    initial = snapshot(project, contract["editable_files"], workdir / "snapshots" / "_initial")
    state = {"project": str(project.resolve()), "contract": contract, "protected": protected,
             "attempts": {}, "order": [], "best": None, "seconds_used": 0.0, "initial": initial}
    save_state(workdir, state)
    log(workdir, {"event": "init", "objective": contract["objective"]})
    return summary(state)


def better(contract: dict, value: float, reference: float) -> bool:
    delta = value - reference if contract["metric"]["direction"] == "max" else reference - value
    return delta > float(contract["metric"]["min_delta"])


def run(workdir: Path, run_id: str, hypothesis: str) -> dict:
    state = load_state(workdir)
    contract, project = state["contract"], Path(state["project"])
    budgets = contract["budgets"]
    if run_id in state["attempts"]:
        raise LoopError(f"{run_id} 已經跑過；重跑請另開編號並在 hypothesis 寫原因")
    if len(state["order"]) >= budgets["max_attempts"]:
        raise LoopError("次數預算已用完；要追加須研究者修改合約")
    if state["seconds_used"] >= budgets["max_seconds"]:
        raise LoopError("時間預算已用完；要追加須研究者修改合約")
    changed = [name for name, digest in state["protected"].items() if sha(project / name) != digest]
    attempt = {"id": run_id, "hypothesis": hypothesis, "started": now(), "status": "", "metric": None,
               "editable_sha": {name: sha(project / name) for name in contract["editable_files"]}}
    if changed:
        attempt.update(status="refused_protected_changed", detail=changed)
        state["attempts"][run_id] = attempt
        state["order"].append(run_id)
        save_state(workdir, state)
        log(workdir, {"event": "run", **attempt})
        raise LoopError("受保護檔被改過，本次不執行並計入次數：" + ", ".join(changed))
    run_dir = workdir / "runs" / run_id
    run_dir.mkdir(parents=True, exist_ok=True)
    metrics_path = run_dir / "metrics.json"
    argv = [part.replace("{metrics}", str(metrics_path.resolve())) for part in contract["command"]]
    timeout = min(budgets["timeout_seconds"], budgets["max_seconds"] - state["seconds_used"])
    start = time.monotonic()
    try:
        completed = subprocess.run(argv, cwd=project, capture_output=True, text=True, timeout=timeout)
        (run_dir / "stdout.txt").write_text(completed.stdout, encoding="utf-8")
        (run_dir / "stderr.txt").write_text(completed.stderr, encoding="utf-8")
        status = "ok" if completed.returncode == 0 else f"failed_exit_{completed.returncode}"
    except subprocess.TimeoutExpired:
        status = "timeout"
    elapsed = time.monotonic() - start
    state["seconds_used"] += elapsed
    attempt["seconds"] = round(elapsed, 3)
    if status == "ok":
        try:
            measurements = json.loads(metrics_path.read_text(encoding="utf-8"))
            attempt["metric"] = float(measurements[contract["metric"]["name"]])
            attempt["measurements"] = measurements
        except (OSError, ValueError, KeyError, TypeError):
            status = "failed_no_metric"
    attempt["status"] = status
    snapshot(project, contract["editable_files"], workdir / "snapshots" / run_id)
    if status == "ok" and state["best"] is None:
        attempt["role"] = "baseline"
        state["best"] = run_id
    elif status == "ok":
        attempt["eligible"] = better(contract, attempt["metric"], state["attempts"][state["best"]]["metric"])
    state["attempts"][run_id] = attempt
    state["order"].append(run_id)
    save_state(workdir, state)
    log(workdir, {"event": "run", **{k: v for k, v in attempt.items() if k != "measurements"}})
    return attempt


def decide(workdir: Path, run_id: str, action: str, reason: str) -> dict:
    state = load_state(workdir)
    project = Path(state["project"])
    if run_id not in state["attempts"]:
        raise LoopError(f"沒有 {run_id} 的紀錄")
    attempt = state["attempts"][run_id]
    if action == "keep":
        if not attempt.get("eligible"):
            raise LoopError("這次沒有比目前最佳進步超過 min_delta，不能保留")
        if state["order"][-1] != run_id:
            raise LoopError("只能保留最近一次執行；之後又改過檔案")
        state["best"] = run_id
        attempt["decision"] = "kept"
    elif action == "restore":
        source = workdir / "snapshots" / (state["best"] or "_initial")
        for name in state["contract"]["editable_files"]:
            shutil.copy2(source / name, project / name)
        attempt["decision"] = f"restored_to_{state['best'] or '_initial'}"
    else:
        raise LoopError("action 只能是 keep 或 restore")
    attempt["decision_reason"] = reason
    save_state(workdir, state)
    log(workdir, {"event": "decide", "id": run_id, "action": action, "reason": reason})
    return summary(state)


def summary(state: dict) -> dict:
    budgets = state["contract"]["budgets"]
    best = state["attempts"].get(state["best"]) if state["best"] else None
    return {
        "objective": state["contract"]["objective"],
        "attempts_used": f"{len(state['order'])}/{budgets['max_attempts']}",
        "seconds_used": f"{round(state['seconds_used'], 1)}/{budgets['max_seconds']}",
        "best": {"id": best["id"], "metric": best["metric"], "hypothesis": best["hypothesis"]} if best else None,
        "attempts": [{k: state["attempts"][i].get(k) for k in ("id", "status", "metric", "eligible", "decision", "hypothesis")} for i in state["order"]],
        "label": LABEL,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    p = sub.add_parser("init")
    p.add_argument("--project", required=True, type=Path)
    p.add_argument("--contract", required=True, type=Path)
    p.add_argument("--workdir", required=True, type=Path)
    p = sub.add_parser("run")
    p.add_argument("--workdir", required=True, type=Path)
    p.add_argument("--id", required=True)
    p.add_argument("--hypothesis", required=True)
    p = sub.add_parser("decide")
    p.add_argument("--workdir", required=True, type=Path)
    p.add_argument("--id", required=True)
    p.add_argument("--action", required=True, choices=["keep", "restore"])
    p.add_argument("--reason", required=True)
    p = sub.add_parser("status")
    p.add_argument("--workdir", required=True, type=Path)
    args = parser.parse_args()
    try:
        if args.command == "init":
            result = init(args.project, args.contract, args.workdir)
        elif args.command == "run":
            result = run(args.workdir, args.id, args.hypothesis)
        elif args.command == "decide":
            result = decide(args.workdir, args.id, args.action, args.reason)
        else:
            result = summary(load_state(args.workdir))
    except (LoopError, OSError, json.JSONDecodeError) as exc:
        print(f"停止：{exc}", file=sys.stderr)
        return 2
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
