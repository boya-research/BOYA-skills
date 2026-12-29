"""成果紀錄腳本的離線測試。"""

import importlib.util
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
SCRIPT = REPO / "skills/research-figure/scripts/output_record.py"
spec = importlib.util.spec_from_file_location("output_record", SCRIPT)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

PLOT = "import sys\nopen(sys.argv[2], 'w').write(open(sys.argv[1]).read().upper())\n"


class OutputRecordTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name).resolve() / "proj"
        (self.root / "figs").mkdir(parents=True)
        (self.root / "data.csv").write_text("a,b\n1,2\n", encoding="utf-8")
        (self.root / "plot.py").write_text(PLOT, encoding="utf-8")

    def call(self, *args, code=0, env=None, cwd=None):
        out = subprocess.run([sys.executable, str(SCRIPT), *map(str, args)], cwd=cwd or self.root,
                             capture_output=True, text=True, encoding="utf-8",
                             env={**os.environ, "PYTHONIOENCODING": "utf-8", **(env or {})})
        self.assertEqual(out.returncode, code, out.stdout + out.stderr)
        return out.stdout + out.stderr

    def make(self, *extra, tail=(), **kw):
        out = self.call("run", "--output", "figs/f.txt", "--input", "data.csv", *extra, "--",
                        sys.executable, "plot.py", "data.csv", "figs/f.txt", *tail, **kw)
        return out, json.loads((self.root / "figs/f.txt.record.json").read_text(encoding="utf-8"))

    def test_run_then_check(self):
        _, record = self.make("--seed", "無")
        self.assertEqual(record["recorded"], "執行時記錄")
        self.assertEqual(record["output"]["path"], "figs/f.txt")
        self.assertEqual([s["path"] for s in record["scripts"]], ["plot.py"])
        self.assertEqual((record["seed"], record["filters"]), ("無", "未記錄"))
        self.assertRegex(record["environment"]["python"], r"^3\.")
        self.assertNotIn(str(self.root), json.dumps(record, ensure_ascii=False))
        self.call("check", "figs/f.txt.record.json")
        moved = self.root.parent / "moved"
        self.root.rename(moved)
        self.call("check", moved / "figs/f.txt.record.json", cwd=moved)

    def test_check_names_the_changed_file(self):
        self.make()
        (self.root / "data.csv").write_text("a,b\n1,3\n", encoding="utf-8")
        out = self.call("check", "figs/f.txt.record.json", code=1)
        self.assertIn("資料 data.csv：已變", out)
        self.assertIn("程式 plot.py：未變", out)
        self.assertIn("成果 figs/f.txt：未變", out)
        (self.root / "data.csv").unlink()
        self.assertIn("資料 data.csv：找不到", self.call("check", "figs/f.txt.record.json", code=1))

    def test_input_changed_during_run_keeps_the_earlier_hash(self):
        before = mod.file_hash(self.root / "data.csv")
        (self.root / "plot.py").write_text(PLOT + "open(sys.argv[1], 'a').write('9,9\\n')\n", encoding="utf-8")
        out, record = self.make()
        self.assertIn("執行期間檔案變了", out)
        self.assertEqual(record["inputs"][0]["sha256"], before)

    def test_failed_or_idle_command_writes_no_record(self):
        record = self.root / "figs/f.txt.record.json"
        base = ("run", "--output", "figs/f.txt", "--input", "data.csv", "--", sys.executable, "-c")
        self.assertIn("結束碼 3", self.call(*base, "raise SystemExit(3)", code=2))
        self.assertIn("沒有產生", self.call(*base, "pass", code=2))
        (self.root / "figs/f.txt").write_text("old", encoding="utf-8")
        self.assertIn("沒有更新", self.call(*base, "pass", code=2))
        self.assertFalse(record.exists())

    def test_packages_come_from_what_was_loaded(self):
        site = self.root.parent / "site"
        for name, version in (("usedpkg", "1.2.3"), ("idlepkg", "9.9.9")):
            (site / name).mkdir(parents=True)
            (site / name / "__init__.py").write_text("", encoding="utf-8")
            info = site / f"{name}-{version}.dist-info"
            info.mkdir()
            (info / "METADATA").write_text(f"Metadata-Version: 2.1\nName: {name}\nVersion: {version}\n", encoding="utf-8")
            (info / "RECORD").write_text(f"{name}/__init__.py,,\n", encoding="utf-8")
        (site / "sitecustomize.py").write_text("import os\nos.environ['CHAINED'] = 'yes'\n", encoding="utf-8")
        (self.root / "plot.py").write_text("import os, usedpkg\nassert os.environ['CHAINED'] == 'yes'\n" + PLOT, encoding="utf-8")
        _, record = self.make(env={"PYTHONPATH": str(site)})
        self.assertEqual(record["environment"]["packages"].get("usedpkg"), "1.2.3")
        self.assertNotIn("idlepkg", record["environment"]["packages"])

    def test_imported_helper_is_recorded(self):
        (self.root / "helper.py").write_text("X = 1\n", encoding="utf-8")
        (self.root / "plot.py").write_text("import helper\n" + PLOT, encoding="utf-8")
        _, record = self.make()
        self.assertEqual([s["path"] for s in record["scripts"]], ["plot.py", "helper.py"])
        (self.root / "helper.py").write_text("X = 2\n", encoding="utf-8")
        self.assertIn("程式 helper.py：已變", self.call("check", "figs/f.txt.record.json", code=1))

    def test_unknown_environment_is_said_so(self):
        out = self.call("run", "--output", "figs/f.txt", "--no-input", "--", sys.executable, "-S", "-c",
                        "open('figs/f.txt','w').write('x')")
        record = json.loads((self.root / "figs/f.txt.record.json").read_text(encoding="utf-8"))
        self.assertEqual(record["environment"]["packages"], "未記錄")
        self.assertEqual(record["inputs"], [])
        self.assertIn("抓不到執行環境版本", out)

    def test_session_info_must_be_fresh(self):
        info = self.root / "session.txt"
        info.write_text("R version 4.4.1", encoding="utf-8")
        os.utime(info, (1, 1))
        base = ("run", "--output", "figs/f.txt", "--no-input", "--session-info", "session.txt", "--", sys.executable, "-c")
        self.assertIn("不是這次執行寫的", self.call(*base, "open('figs/f.txt','w').write('x')", code=2))
        self.call(*base, "open('figs/f.txt','w').write('y'); open('session.txt','w').write('R version 4.4.2')")
        record = json.loads((self.root / "figs/f.txt.record.json").read_text(encoding="utf-8"))
        self.assertEqual(record["environment"]["session_info"], "R version 4.4.2")

    def test_create_is_marked_and_does_not_replace(self):
        (self.root / "figs/f.txt").write_text("x", encoding="utf-8")
        os.utime(self.root / "figs/f.txt", (1000, 1000))
        args = ("create", "--output", "figs/f.txt", "--input", "data.csv", "--script", "plot.py")
        self.assertIn("可能在產出之後改過：data.csv", self.call(*args))
        self.assertIn("不覆蓋", self.call(*args, code=2))
        self.assertIn("事後補記", self.call("check", "figs/f.txt.record.json"))

    def test_outside_files_keep_only_the_name(self):
        outside = self.root.parent / "elsewhere"
        outside.mkdir()
        (outside / "raw.csv").write_text("z\n", encoding="utf-8")
        out = self.call("run", "--output", "figs/f.txt", "--input", outside / "raw.csv", "--",
                        sys.executable, "plot.py", outside / "raw.csv", "figs/f.txt")
        text = (self.root / "figs/f.txt.record.json").read_text(encoding="utf-8")
        self.assertNotIn("elsewhere", text + out)
        self.assertIn("在專案外", self.call("check", "figs/f.txt.record.json", code=1))
        self.call("check", "figs/f.txt.record.json", "--locate", f"<專案外>/raw.csv={outside / 'raw.csv'}")

    def test_unrecorded_input_is_not_a_pass(self):
        self.call("run", "--output", "figs/f.txt", "--", sys.executable, "plot.py", "data.csv", "figs/f.txt")
        self.assertIn("資料：未記錄", self.call("check", "figs/f.txt.record.json", code=1))

    def test_folder_input(self):
        (self.root / "raw").mkdir()
        (self.root / "raw/one.txt").write_text("1", encoding="utf-8")
        self.make("--input", "raw")
        (self.root / "raw/two.txt").write_text("2", encoding="utf-8")
        self.assertIn("資料 raw：已變", self.call("check", "figs/f.txt.record.json", code=1))

    def test_secrets_never_reach_the_record(self):
        out, record = self.make("--filter", "用 api_key=abc123 抓的", tail=(
            "--password", "hunter2", "--db-token=t0psecret", "postgres://me:pw99@host/db", "sk-" + "a" * 24))
        text = json.dumps(record, ensure_ascii=False) + out
        for secret in ("hunter2", "t0psecret", "pw99", "abc123", "a" * 24):
            self.assertNotIn(secret, text)

    def test_clean_leaves_ordinary_text_alone(self):
        root = Path("/work/proj")
        for text in ("--max-tokens 100", "--tokenizer bpe", "--author 王", "平均/中位數", "https://example.org/a/b", "n=3/4"):
            self.assertEqual(mod.clean(text, root), text)
        self.assertEqual(mod.clean_command(["python", "--max-tokens", "100"], root)[2], "100")
        self.assertEqual(mod.clean("讀 /work/proj/data/a.csv", root), "讀 ./data/a.csv")
        self.assertEqual(mod.clean("資料在/home/someone/a.csv", root), "資料在<專案外>/a.csv")  # privacy-check: allow 測試字串
        self.assertEqual(mod.clean(r"--data=C:\Users\someone\a.csv", root), "--data=<專案外>/a.csv")  # privacy-check: allow 測試字串


if __name__ == "__main__":
    unittest.main()
