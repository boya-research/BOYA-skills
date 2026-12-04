import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
SCRIPT = REPO / "skills/paper-outline/scripts/scaffold_latex.py"


def run(*args):
    out = subprocess.run([sys.executable, str(SCRIPT), *map(str, args)], capture_output=True, text=True, check=True)
    return json.loads(out.stdout)


class ScaffoldTests(unittest.TestCase):
    def test_scaffold_preserves_existing(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            template = root / "tpl"
            template.mkdir()
            (template / "paper.tex").write_text("\\documentclass{conf}\n", encoding="utf-8")
            (template / "conf.sty").write_text("% sty", encoding="utf-8")
            dest = root / "paper"
            (dest / "sections").mkdir(parents=True)
            (dest / "sections" / "method.tex").write_text("mine", encoding="utf-8")
            report = run("--dest", dest, "--template-dir", template, "--sections", "introduction", "method", "--dry-run")
            self.assertFalse((dest / "paper.tex").exists())
            report = run("--dest", dest, "--template-dir", template, "--sections", "introduction", "method")
            self.assertEqual((dest / "sections" / "method.tex").read_text(), "mine")
            self.assertIn(str(dest / "sections" / "method.tex"), report["skipped_existing"])
            self.assertTrue((dest / "conf.sty").is_file())
            self.assertFalse((dest / "main.tex").exists())
            self.assertIn("待作者撰寫", (dest / "sections" / "introduction.tex").read_text(encoding="utf-8"))
            self.assertTrue((dest / "venue-profile.json").is_file())

    def test_scaffold_without_template(self):
        with tempfile.TemporaryDirectory() as tmp:
            dest = Path(tmp) / "p"
            run("--dest", dest, "--sections", "introduction")
            self.assertIn("\\input{sections/introduction}", (dest / "main.tex").read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
