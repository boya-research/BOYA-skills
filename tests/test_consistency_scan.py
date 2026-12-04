import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
SCRIPT = REPO / "skills/claim-audit/scripts/consistency_scan.py"


def run(*args):
    result = subprocess.run(
        [sys.executable, str(SCRIPT), *map(str, args)], capture_output=True, text=True, check=False
    )
    return result.returncode, (json.loads(result.stdout) if result.stdout.strip() else None)


class ConsistencyScanTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)

    def tearDown(self):
        self.temp.cleanup()

    def write(self, name, text):
        path = self.root / name
        path.write_text(text, encoding="utf-8")
        return path

    def test_numbers_skip_tex_comments(self):
        tex = self.write("paper.tex", "Accuracy is 87.3\\% on A. % old value 85.1\n")
        code, data = run("numbers", tex)
        self.assertEqual(code, 0)
        self.assertEqual([item["text"] for item in data], ["87.3\\%"])
        self.assertTrue(data[0]["percent"])

    def test_compare_reports_only_unmatched(self):
        results = self.write("results.csv", "method,acc\nours,0.8734\nbase,0.851\n")
        draft = self.write("draft.md", "我們達到 87.3%，基線為 85.1%，另一處寫成 88.0%。2024 年。\n")
        code, data = run("compare", "--results", results, draft)
        self.assertEqual(code, 0)
        self.assertEqual([item["text"] for item in data["not_found_in_results"]], ["88.0%"])

    def test_bibtex_flags_duplicates_missing_and_citations(self):
        bib = self.write(
            "refs.bib",
            "@article{a, author={X}, title={Same Title}, year={2024}, doi={10.1/AB}}\n"
            "@article{a, author={Y}, title={Other}, year={2023}}\n"
            "@inproceedings{b, title={Same title}, doi={10.1/ab}}\n",
        )
        tex = self.write("main.tex", "See \\cite{a,c} and \\citep[p.~2]{b}.\n")
        code, data = run("bibtex", bib, "--tex", tex)
        self.assertEqual(code, 0)
        self.assertEqual(data["duplicate_keys"][0]["key"], "a")
        self.assertEqual(data["missing_fields"][0]["key"], "b")
        self.assertEqual(data["duplicate_doi"], [["a", "b"]])
        self.assertEqual(data["cited_but_missing"][0]["key"], "c")
        self.assertEqual(data["in_bib_not_cited"], [])


if __name__ == "__main__":
    unittest.main()
