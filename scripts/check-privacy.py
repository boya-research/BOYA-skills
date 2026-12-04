#!/usr/bin/env python3
"""公開前的隱私檢查：掃描 Git 追蹤的文字檔，找出個人路徑、主機路徑與疑似憑證。

借鑑 CCFA-Skills 的 check_path_privacy.py（MIT），原創重寫。命中 ERROR 時結束碼為 1。
確定無害的行可在同一行加註 `privacy-check: allow` 並寫原因。
"""

from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
ALLOW = "privacy-check: allow"

ERRORS = {
    "個人家目錄路徑": re.compile(r"(?<![\w.])/(?:Users|home)/(?!<|\{|\$|USER|user|name|you|example)[A-Za-z0-9._-]+"),
    "Windows 使用者路徑": re.compile(r"[A-Za-z]:\\\\?Users\\\\?(?!<|%|\{)[A-Za-z0-9._-]+"),
    "外接磁碟路徑": re.compile(r"(?<![\w.])/Volumes/[A-Za-z0-9]"),
    "root 家目錄": re.compile(r"(?<![\w.~])/root/[A-Za-z.]"),
    "工作主機路徑": re.compile(r"(?<![\w.])/00[1-4]/|\.host" + "-runtime"),
    "私鑰": re.compile("-----BEGIN [A-Z ]*" + "PRIVATE KEY-----"),
    "GitHub token": re.compile(r"\bgh[pousr]_[A-Za-z0-9]{30,}"),
    "OpenAI 類金鑰": re.compile(r"\bsk-(?:proj-)?[A-Za-z0-9_-]{24,}"),
    "AWS 金鑰": re.compile(r"\bAKIA[0-9A-Z]{16}\b"),
    "Slack token": re.compile(r"\bxox[abposr]-[A-Za-z0-9-]{10,}"),
}
WARNINGS = {
    "電子郵件": re.compile(r"\b[A-Za-z0-9._%+-]+@(?!example\.|users\.noreply\.github\.com)[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b"),
}
SKIP_SUFFIXES = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".pdf", ".ico", ".zip", ".woff", ".woff2"}


def tracked_files() -> list[Path]:
    out = subprocess.run(["git", "ls-files", "-z"], cwd=REPO, capture_output=True, check=True)
    return [REPO / name for name in out.stdout.decode("utf-8").split("\0") if name]


def scan(paths: list[Path]) -> tuple[list[str], list[str]]:
    errors, warnings = [], []
    for path in paths:
        if path.suffix.lower() in SKIP_SUFFIXES or not path.is_file():
            continue
        try:
            lines = path.read_text(encoding="utf-8").splitlines()
        except UnicodeDecodeError:
            continue
        rel = path.relative_to(REPO) if path.is_relative_to(REPO) else path
        for lineno, line in enumerate(lines, 1):
            if ALLOW in line:
                continue
            for label, pattern in ERRORS.items():
                if pattern.search(line):
                    errors.append(f"{rel}:{lineno} {label}")
            for label, pattern in WARNINGS.items():
                if pattern.search(line):
                    warnings.append(f"{rel}:{lineno} {label}")
    return errors, warnings


def main(argv: list[str]) -> int:
    paths = [Path(p).resolve() for p in argv] if argv else tracked_files()
    errors, warnings = scan(paths)
    for item in warnings:
        print(f"WARN  {item}")
    for item in errors:
        print(f"ERROR {item}")
    print(f"privacy check: ERROR {len(errors)}  WARN {len(warnings)}")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
