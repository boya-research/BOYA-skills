#!/usr/bin/env python3
"""成果紀錄：記下一份圖、表或數據檔是怎麼做出來的（標準庫，Python 3.8 以上）。

子命令：
  run     由本腳本執行產出指令：執行前記資料與程式的雜湊，執行後記成果。預設用這個。
          output_record.py run --output fig1.pdf --input data.csv \\
              --filter "排除缺答 12 筆" --statistics "平均值，誤差棒為標準差" --seed 無 \\
              -- python plot.py --data data.csv --out fig1.pdf
  create  成果早就做好了才補記。紀錄會標「事後補記」，只能證明補記之後有沒有變。
  check   核對成果、程式、資料和紀錄是否一致。全部未變回 0，有變、找不到或無法核對回 1，用法錯誤回 2。

紀錄寫在成果旁邊：<成果檔名>.record.json。路徑一律相對於專案根目錄（--root，預設目前資料夾）；
專案外的檔案只記檔名。指令與說明文字裡像密碼、金鑰的內容和本機路徑會遮掉，但規則抓不到所有寫法，
公開前仍要自己看一遍；憑證請用環境變數，不要寫在指令裡。

套件版本取自 Python 程式結束時實際載入的套件；專案裡被載入的輔助程式也會一併記雜湊。R、Stata 等其他程式不會自動記，請讓程式把環境資訊
（例如 R 的 sessionInfo()）寫成文字檔，再用 --session-info 附上；沒有就記「未記錄」。
雜湊只證明檔案有沒有變，不證明內容正確。
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path

SCHEMA = "boya-output-record/v1"
SUFFIX = ".record.json"
UNKNOWN = "未記錄"
MASK = "<已遮蔽>"
OUTSIDE = "<專案外>/"
WITH_RUN, AFTER = "執行時記錄", "事後補記"
SCRIPT_SUFFIXES = {".py", ".r", ".rmd", ".qmd", ".jl", ".do", ".sps", ".sas", ".m", ".sh", ".ipynb"}

# 放進暫存資料夾的 sitecustomize.py：Python 啟動時載入，結束時寫下已載入的套件版本。
# 原本環境若有自己的 sitecustomize，先照常執行它。
HOOK = r'''
import atexit, os, sys
_here = os.path.dirname(os.path.abspath(__file__))

def _chain():
    from importlib.machinery import PathFinder
    from importlib.util import module_from_spec
    rest = [p for p in sys.path if os.path.abspath(p or ".") != _here]
    spec = PathFinder.find_spec("sitecustomize", rest)
    if spec and spec.loader:
        spec.loader.exec_module(module_from_spec(spec))

def _dump():
    try:
        import json, platform
        from importlib import metadata
        loaded = {name.partition(".")[0] for name in list(sys.modules)} - {"_distutils_hack"}
        found = {}
        for dist in metadata.distributions():
            tops = set((dist.read_text("top_level.txt") or "").split())
            for item in dist.files or []:
                first = item.parts[0]
                if len(item.parts) > 1 and not first.endswith((".dist-info", ".egg-info", ".data")) and first != "..":
                    tops.add(first)
                elif len(item.parts) == 1 and first.endswith((".py", ".so", ".pyd")):
                    tops.add(first.partition(".")[0])
            name = dist.metadata["Name"]
            if name and tops & loaded and name not in found:
                found[name] = dist.version
        files = sorted({os.path.abspath(f) for f in (getattr(m, "__file__", None) for m in list(sys.modules.values()))
                        if f and f.endswith(".py")})
        data = {"python": platform.python_version(), "packages": found, "files": files}
        with open(os.path.join(_here, "env-%d.json" % os.getpid()), "w", encoding="utf-8") as handle:
            json.dump(data, handle)
    except Exception:
        pass

atexit.register(_dump)
_chain()
'''

SECRET_NAME = (r"(?:passw(?:or)?d|passphrase|pwd|secret|credentials?|api[-_]?key|access[-_]?key|private[-_]?key"
               r"|token(?![a-z])|auth(?![a-z]))")
SECRET_FLAG = re.compile(rf"^--?[\w-]*{SECRET_NAME}[\w-]*$", re.I)
SECRET_PAIR = re.compile(rf"(?i)([\w-]*{SECRET_NAME}[\w-]*[\"']?\s*[=:]\s*[\"']?)([^\s\"'&,;]+)")
SECRET_SPACED = re.compile(rf"(?i)((?<!\S)--?[\w-]*{SECRET_NAME}[\w-]*\s+)(?!-)(\S+)")
SECRET_VALUES = [
    re.compile(r"\bsk-[A-Za-z0-9_-]{16,}"),
    re.compile(r"\bgh[pousr]_[A-Za-z0-9]{20,}"),
    re.compile(r"\bgithub_pat_\w{20,}"),
    re.compile(r"\bAKIA[0-9A-Z]{16}\b"),
    re.compile(r"\bxox[a-z]-[A-Za-z0-9-]{10,}"),
    re.compile(r"\beyJ[\w-]{8,}\.[\w-]{8,}\.[\w-]*"),
    re.compile(r"(?i)(?<=bearer )\S+"),
]
URL_LOGIN = re.compile(r"(://)[^/\s@]+@")
# 一般情況要求路徑前面是空白或標點；中文緊接路徑時（「資料在/home/…」）只認常見的系統資料夾，免得誤改「平均/中位數」。
ABS_PATH = re.compile(
    r"(?:(?<![\w.<>~:/\\-])(?:/(?!/)|[A-Za-z]:[\\/])"
    r"|(?<![A-Za-z0-9_.<>~:/\\-])/(?=(?:home|Users|root|mnt|media|Volumes|tmp|var|opt|srv|etc|data)/))"
    r"[^\s\"'=,;:()，。；、（）]+")


class RecordError(Exception):
    pass


def now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")


def file_hash(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


def fingerprint(path: Path) -> str:
    """檔案直接算；資料夾把裡面每個檔案的相對路徑與雜湊合起來算。"""
    if path.is_file():
        return file_hash(path)
    digest = hashlib.sha256()
    for item in sorted(p for p in path.rglob("*") if p.is_file()):
        digest.update(f"{item.relative_to(path).as_posix()}\0{file_hash(item)}\n".encode("utf-8"))
    return digest.hexdigest()


def newest_mtime(path: Path) -> float:
    if path.is_file():
        return path.stat().st_mtime
    return max((p.stat().st_mtime for p in path.rglob("*") if p.is_file()), default=0.0)


def shown(path: Path, root: Path) -> str:
    try:
        return path.relative_to(root).as_posix() or "."
    except ValueError:
        return OUTSIDE + path.name


def clean(text: str, root: Path) -> str:
    """遮掉像憑證的內容，並把本機路徑改成相對路徑或只留檔名。"""
    text = URL_LOGIN.sub(rf"\1{MASK}@", text)
    for pattern in SECRET_VALUES:
        text = pattern.sub(MASK, text)
    text = SECRET_PAIR.sub(rf"\1{MASK}", text)
    text = SECRET_SPACED.sub(rf"\1{MASK}", text)
    for prefix in sorted({str(root), root.as_posix()}, key=len, reverse=True):
        if len(prefix) > 1:
            text = re.sub(re.escape(prefix) + r"(?:[\\/]|(?![\w.-]))", "./", text)
    return ABS_PATH.sub(lambda m: OUTSIDE + re.split(r"[\\/]", m.group().rstrip("\\/"))[-1], text)


def clean_command(argv: list[str], root: Path) -> list[str]:
    result, hide_next = [], False
    for index, arg in enumerate(argv):
        if hide_next and not arg.startswith("-"):
            result.append(MASK)
            hide_next = False
            continue
        hide_next = bool(SECRET_FLAG.match(arg))
        if index == 0 and os.path.isabs(arg):
            result.append(Path(arg).name)
        elif os.path.isabs(arg):
            result.append(shown(Path(os.path.normpath(arg)), root))
        else:
            result.append(clean(arg, root))
    return result


def resolve_all(names: list[str], what: str) -> list[Path]:
    paths = []
    for name in names:
        path = Path(name).resolve()
        if not path.exists():
            raise RecordError(f"找不到{what}：{name}")
        if path not in paths:
            paths.append(path)
    return paths


def describe(paths: list[Path], root: Path) -> list[dict]:
    items = [{"path": shown(p, root), "sha256": fingerprint(p)} for p in paths]
    names = [item["path"] for item in items]
    clash = sorted({n for n in names if names.count(n) > 1})
    if clash:
        raise RecordError(f"專案外有同名檔案，紀錄裡分不出來：{', '.join(clash)}；請用 --root 指到共同的上層資料夾")
    return items


def write_json(path: Path, data: dict) -> None:
    tmp = path.with_name(path.name + ".tmp")
    tmp.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    tmp.replace(path)


def common(args: argparse.Namespace) -> tuple[Path, list[Path]]:
    root = Path(args.root).resolve()
    if not root.is_dir():
        raise RecordError(f"--root 不是資料夾：{args.root}")
    if root not in [Path.cwd().resolve(), *Path.cwd().resolve().parents]:
        raise RecordError("請在專案根目錄（--root）或它底下的資料夾執行")
    outputs = [Path(name).resolve() for name in args.output]
    for path in outputs:
        if root not in path.parents:
            raise RecordError(f"成果要放在專案根目錄裡：{path.name}")
    return root, outputs


def notes(args: argparse.Namespace, root: Path) -> dict:
    return {"filters": clean(args.filter, root), "statistics": clean(args.statistics, root),
            "seed": clean(args.seed, root)}


def session_text(name: str | None, root: Path, since: float | None) -> str:
    if not name:
        return UNKNOWN
    path = Path(name)
    if not path.is_file():
        raise RecordError(f"找不到環境資訊檔：{name}")
    if since is not None and path.stat().st_mtime < since:
        raise RecordError(f"環境資訊檔不是這次執行寫的：{name}")
    return clean(path.read_text(encoding="utf-8", errors="replace").strip(), root)


def save(outputs: list[Path], root: Path, body: dict) -> list[Path]:
    written = []
    for path in outputs:
        target = path.with_name(path.name + SUFFIX)
        record = {"schema": SCHEMA, "recorded": body["recorded"], "created_at": now(),
                  "root_from_record": Path(os.path.relpath(root, path.parent)).as_posix(),
                  "output": describe([path], root)[0]}
        record.update({k: v for k, v in body.items() if k != "recorded"})
        write_json(target, record)
        written.append(target)
    return written


def report(written: list[Path], root: Path, body: dict) -> None:
    for path in written:
        print(f"已寫入 {shown(path, root)}（{body['recorded']}）")
    print("紀錄裡的指令：" + " ".join(body["command"]) if isinstance(body["command"], list)
          else f"紀錄裡的指令：{body['command']}")
    for warning in body["warnings"]:
        print(f"注意：{warning}")
    print("公開前請看過上面的指令，確認沒有密碼或個資。")


def detect_scripts(argv: list[str]) -> list[str]:
    return [a for a in argv if Path(a).suffix.lower() in SCRIPT_SUFFIXES and Path(a).is_file()]


def local_modules(captured: list[dict], root: Path, known: list[Path]) -> list[Path]:
    """程式載入的、放在專案裡的輔助程式（不含虛擬環境裡的套件）。"""
    found = []
    for item in captured:
        for name in item["files"]:
            path = Path(name).resolve()
            inside = root in path.parents and not {"site-packages", "dist-packages"} & set(path.parts)
            if inside and path.is_file() and path not in known and path not in found:
                found.append(path)
    return found


def cmd_run(args: argparse.Namespace) -> int:
    argv = args.command[1:] if args.command[:1] == ["--"] else args.command
    if not argv:
        raise RecordError("缺執行指令；寫在 -- 後面")
    root, outputs = common(args)
    scripts = resolve_all(args.script + detect_scripts(argv), "程式檔")
    inputs = resolve_all(args.input, "輸入資料")
    overlap = [p.name for p in outputs if p in inputs]
    if overlap:
        raise RecordError(f"成果和輸入資料是同一個檔案：{', '.join(overlap)}")
    before_scripts, before_inputs = describe(scripts, root), describe(inputs, root)
    old = {p: (p.stat().st_mtime_ns, file_hash(p)) if p.is_file() else None for p in outputs}

    with tempfile.TemporaryDirectory(prefix="boya-record-") as tmp:
        Path(tmp, "sitecustomize.py").write_text(HOOK, encoding="utf-8")
        marker = Path(tmp, "start")
        marker.touch()
        started, since = now(), marker.stat().st_mtime
        env = dict(os.environ)
        env["PYTHONPATH"] = os.pathsep.join(p for p in (tmp, env.get("PYTHONPATH")) if p)
        try:
            code = subprocess.run(argv, env=env).returncode
        except OSError as exc:
            raise RecordError(f"指令無法執行：{exc.strerror}") from exc
        finished = now()
        if code:
            raise RecordError(f"指令失敗（結束碼 {code}），沒有寫紀錄")
        captured = [json.loads(p.read_text(encoding="utf-8")) for p in sorted(Path(tmp).glob("env-*.json"))]

    for path in outputs:
        if not path.is_file():
            raise RecordError(f"指令跑完了，但沒有產生：{path.name}")
        if old[path] == (path.stat().st_mtime_ns, file_hash(path)):
            raise RecordError(f"這次執行沒有更新：{path.name}")

    warnings = []
    for paths, before in ((scripts, before_scripts), (inputs, before_inputs)):
        for path, item in zip(paths, before):
            if not path.exists() or fingerprint(path) != item["sha256"]:
                warnings.append(f"執行期間檔案變了，紀錄的是執行前的版本：{item['path']}")
    helpers = local_modules(captured, root, scripts)
    for path in helpers:
        if path.stat().st_mtime > since:
            warnings.append(f"執行期間檔案變了，紀錄的是執行後的版本：{shown(path, root)}")
    if not args.input and not args.no_input:
        warnings.append("沒有指定輸入資料；有用到資料請加 --input，確實沒有請加 --no-input")
    packages: dict[str, str] = {}
    for item in captured:
        packages.update(item["packages"])
    versions = sorted({item["python"] for item in captured})
    session = session_text(args.session_info, root, since)
    if not captured and session == UNKNOWN:
        warnings.append("抓不到執行環境版本，已記「未記錄」；非 Python 程式請用 --session-info")
    body = {
        "recorded": WITH_RUN, "started_at": started, "finished_at": finished,
        "command": clean_command(argv, root), "cwd": shown(Path.cwd().resolve(), root),
        "scripts": before_scripts + describe(helpers, root) or UNKNOWN,
        "inputs": before_inputs or ([] if args.no_input else UNKNOWN),
        "environment": {"python": ", ".join(versions) or UNKNOWN,
                        "packages": dict(sorted(packages.items(), key=lambda kv: kv[0].lower())) if captured else UNKNOWN,
                        "session_info": session},
        **notes(args, root), "warnings": warnings,
    }
    report(save(outputs, root, body), root, body)
    return 0


def cmd_create(args: argparse.Namespace) -> int:
    root, outputs = common(args)
    for path in outputs:
        if not path.is_file():
            raise RecordError(f"找不到成果：{path.name}")
        if path.with_name(path.name + SUFFIX).exists() and not args.force:
            raise RecordError(f"{path.name} 已有紀錄；事後補記不覆蓋，確定要換掉請加 --force")
    scripts, inputs = resolve_all(args.script, "程式檔"), resolve_all(args.input, "輸入資料")
    warnings = ["事後補記：不能證明成果是用這個版本的資料和程式做的"]
    oldest = min(p.stat().st_mtime for p in outputs)
    for path in scripts + inputs:
        if newest_mtime(path) > oldest:
            warnings.append(f"比成果還新，可能在產出之後改過：{shown(path, root)}")
    body = {
        "recorded": AFTER, "started_at": UNKNOWN, "finished_at": UNKNOWN,
        "command": clean(args.command_text, root), "cwd": UNKNOWN,
        "scripts": describe(scripts, root) or UNKNOWN,
        "inputs": describe(inputs, root) or ([] if args.no_input else UNKNOWN),
        "environment": {"python": UNKNOWN, "packages": UNKNOWN,
                        "session_info": session_text(args.session_info, root, None)},
        **notes(args, root), "warnings": warnings,
    }
    report(save(outputs, root, body), root, body)
    return 0


def check_one(path: Path, located: dict[str, Path]) -> bool:
    try:
        record = json.loads(path.read_text(encoding="utf-8"))
        if record["schema"] != SCHEMA:
            raise RecordError(f"不是成果紀錄：{path.name}")
        root = (path.resolve().parent / record["root_from_record"]).resolve()
        groups = [("成果", [record["output"]]), ("程式", record["scripts"]), ("資料", record["inputs"])]
        print(f"{path.name}（{record['recorded']}，{record['created_at']}）")
        same = True
        for label, items in groups:
            if items == UNKNOWN:
                print(f"  {label}：未記錄，無法核對")
                same = False
                continue
            for item in items:
                name = item["path"]
                target = located.get(name) or (None if name.startswith(OUTSIDE) else root / name)
                if target is None:
                    state = f"在專案外，無法核對；可加 --locate \"{name}=實際路徑\""
                elif not target.exists():
                    state = "找不到"
                else:
                    state = "未變" if fingerprint(target) == item["sha256"] else "已變"
                same = same and state == "未變"
                print(f"  {label} {name}：{state}")
        for warning in record.get("warnings", []):
            print(f"  當時的提醒：{warning}")
        return same
    except (OSError, ValueError, KeyError, TypeError) as exc:
        raise RecordError(f"紀錄讀不了：{path.name}（{exc}）") from exc


def cmd_check(args: argparse.Namespace) -> int:
    located = {}
    for item in args.locate:
        name, sep, target = item.partition("=")
        if not sep:
            raise RecordError("--locate 要寫成 紀錄裡的名稱=實際路徑")
        located[name] = Path(target)
    results = [check_one(Path(name), located) for name in args.records]
    print("未變只代表檔案和紀錄相同，不代表內容正確。")
    return 0 if all(results) else 1


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="action", required=True)
    for name, func in (("run", cmd_run), ("create", cmd_create)):
        cmd = sub.add_parser(name)
        cmd.set_defaults(func=func)
        cmd.add_argument("--output", action="append", required=True, help="成果檔，可重複")
        cmd.add_argument("--input", action="append", default=[], help="輸入資料檔或資料夾，可重複")
        cmd.add_argument("--no-input", action="store_true", help="確實沒有輸入資料")
        cmd.add_argument("--script", action="append", default=[], help="程式檔，可重複；run 會自動認出指令裡的程式檔")
        cmd.add_argument("--root", default=".", help="專案根目錄，預設目前資料夾")
        cmd.add_argument("--filter", default=UNKNOWN, help="篩選條件；沒有就寫「無」")
        cmd.add_argument("--statistics", default=UNKNOWN, help="統計定義；沒有就寫「無」")
        cmd.add_argument("--seed", default=UNKNOWN, help="隨機種子；沒有就寫「無」")
        cmd.add_argument("--session-info", help="程式自己寫出的環境資訊文字檔")
        if name == "run":
            cmd.add_argument("command", nargs=argparse.REMAINDER, help="寫在 -- 後面")
        else:
            cmd.add_argument("--command-text", default=UNKNOWN, help="當時的指令；不確定就不要填")
            cmd.add_argument("--force", action="store_true", help="換掉既有紀錄")
    cmd = sub.add_parser("check")
    cmd.set_defaults(func=cmd_check)
    cmd.add_argument("records", nargs="+")
    cmd.add_argument("--locate", action="append", default=[], help="指出專案外檔案的實際位置：名稱=路徑")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        return args.func(args)
    except RecordError as exc:
        print(f"錯誤：{exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
