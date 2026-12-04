import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
SCRIPT = REPO / "skills/journal-fit/scripts/check_submission.py"


class CheckSubmissionTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)

    def tearDown(self):
        self.temp.cleanup()

    def run_check(self, profile, tex, pdf=None):
        p = self.root / "profile.json"
        p.write_text(json.dumps(profile), encoding="utf-8")
        t = self.root / "main.tex"
        t.write_text(tex, encoding="utf-8")
        args = [sys.executable, str(SCRIPT), "--profile", str(p), "--tex", str(t)]
        if pdf:
            f = self.root / "paper.pdf"
            f.write_bytes(pdf)
            args += ["--pdf", str(f)]
        out = subprocess.run(args, capture_output=True, text=True, check=True)
        return {r["rule"]: r for r in json.loads(out.stdout)["results"]}, json.loads(out.stdout)

    def test_template_example_is_valid_json(self):
        json.loads((REPO / "templates/venue-profile.json").read_text(encoding="utf-8"))

    def test_rules(self):
        profile = {
            "documentclass": {"name": "article", "source_id": "S1"},
            "required_packages": [{"name": "conf", "options": ["review"], "source_id": "S1"}],
            "forbidden_patterns": [{"label": "geometry", "pattern": r"\\usepackage(\[[^\]]*\])?\{geometry\}"}],
            "anonymity": {"required": True, "source_id": "S2", "patterns": {"ack": r"\\section\*?\{Acknowledg"}},
            "required_text": [{"label": "llm", "pattern": "LLM", "source_id": "S3"}],
            "max_pages": {"value": 2, "source_id": "S1"},
        }
        tex = "\\documentclass{article}\n\\usepackage{conf}\n% \\usepackage{geometry}\n\\section*{Acknowledgments}\n"
        pdf = b"/Type /Pages /Type /Page /Type /Page /Type /Page"
        results, report = self.run_check(profile, tex, pdf)
        self.assertEqual(results["documentclass"]["status"], "通過")
        self.assertEqual(results["package:conf"]["status"], "不通過")
        self.assertEqual(results["forbidden:geometry"]["status"], "通過")
        self.assertEqual(results["anonymity:ack"]["status"], "需人工確認")
        self.assertEqual(results["required:llm"]["status"], "不通過")
        self.assertEqual(results["max_pages"]["status"], "需人工確認")
        self.assertIn("forbidden:geometry", report["rules_without_source"])


if __name__ == "__main__":
    unittest.main()
