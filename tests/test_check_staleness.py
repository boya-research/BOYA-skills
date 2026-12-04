import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
SCRIPT = REPO / "scripts/check-staleness.py"


class StalenessTests(unittest.TestCase):
    def test_reports_old_rows_and_json(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "knowledge"
            root.mkdir()
            (root / "a.md").write_text("| x | 2026-01-01 |\n|---|---|\n| y | 2026-11-30 |\n| z | 無日期 |\n", encoding="utf-8")
            (root / "b.json").write_text(json.dumps({"_meta": {"title": "t", "retrieved_at": "2025-01-01"}}), encoding="utf-8")
            out = subprocess.run([sys.executable, str(SCRIPT), "--root", str(root), "--today", "2026-12-04"], capture_output=True, text=True, check=True)
            stale = json.loads(out.stdout)["stale"]
            self.assertEqual([(s["file"], s["latest"]) for s in stale], [("knowledge/a.md", "2026-01-01"), ("knowledge/b.json", "2025-01-01")])


if __name__ == "__main__":
    unittest.main()
