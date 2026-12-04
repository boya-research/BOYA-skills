import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
SCRIPT = REPO / "skills/research-code/scripts/budget_loop.py"

EVAL = "import json,sys\nv=float(open('params.txt').read())\njson.dump({'acc': v}, open(sys.argv[1], 'w'))\n"


def call(*args, ok=True):
    out = subprocess.run([sys.executable, str(SCRIPT), *map(str, args)], capture_output=True, text=True)
    if ok:
        assert out.returncode == 0, out.stderr
        return json.loads(out.stdout)
    assert out.returncode == 2, out.stdout
    return out.stderr


class BudgetLoopTests(unittest.TestCase):
    def test_loop(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            project = root / "proj"
            project.mkdir()
            (project / "params.txt").write_text("0.5", encoding="utf-8")
            (project / "eval.py").write_text(EVAL, encoding="utf-8")
            contract = {"objective": "t", "editable_files": ["params.txt"], "protected_files": ["eval.py"],
                        "command": [sys.executable, "eval.py", "{metrics}"],
                        "metric": {"name": "acc", "direction": "max", "min_delta": 0.01},
                        "budgets": {"max_attempts": 4, "max_seconds": 60, "timeout_seconds": 30}}
            (root / "c.json").write_text(json.dumps(contract), encoding="utf-8")
            work = root / "work"
            call("init", "--project", project, "--contract", root / "c.json", "--workdir", work)
            self.assertIn("不覆蓋", call("init", "--project", project, "--contract", root / "c.json", "--workdir", work, ok=False))
            base = call("run", "--workdir", work, "--id", "r0", "--hypothesis", "baseline")
            self.assertEqual((base["role"], base["metric"]), ("baseline", 0.5))
            self.assertIn("已經跑過", call("run", "--workdir", work, "--id", "r0", "--hypothesis", "x", ok=False))
            (project / "params.txt").write_text("0.505", encoding="utf-8")
            small = call("run", "--workdir", work, "--id", "r1", "--hypothesis", "tiny")
            self.assertFalse(small["eligible"])
            self.assertIn("不能保留", call("decide", "--workdir", work, "--id", "r1", "--action", "keep", "--reason", "x", ok=False))
            call("decide", "--workdir", work, "--id", "r1", "--action", "restore", "--reason", "no gain")
            self.assertEqual((project / "params.txt").read_text(encoding="utf-8"), "0.5")
            (project / "params.txt").write_text("0.7", encoding="utf-8")
            good = call("run", "--workdir", work, "--id", "r2", "--hypothesis", "bigger")
            self.assertTrue(good["eligible"])
            status = call("decide", "--workdir", work, "--id", "r2", "--action", "keep", "--reason", "gain")
            self.assertEqual(status["best"]["id"], "r2")
            (project / "eval.py").write_text(EVAL + "# tamper\n", encoding="utf-8")
            self.assertIn("受保護檔被改過", call("run", "--workdir", work, "--id", "r3", "--hypothesis", "x", ok=False))
            self.assertIn("次數預算已用完", call("run", "--workdir", work, "--id", "r4", "--hypothesis", "x", ok=False))
            status = call("status", "--workdir", work)
            self.assertEqual(status["attempts_used"], "4/4")
            self.assertEqual(status["attempts"][3]["status"], "refused_protected_changed")
            self.assertIn("探索性", status["label"])


if __name__ == "__main__":
    unittest.main()
