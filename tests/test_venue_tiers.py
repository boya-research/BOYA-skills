import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
SCRIPT = REPO / "skills/literature-search/scripts/venue_tiers.py"


def run(*args):
    out = subprocess.run([sys.executable, str(SCRIPT), *map(str, args)], capture_output=True, text=True, check=True)
    return json.loads(out.stdout)


class VenueTierTests(unittest.TestCase):
    def test_extract_and_lookup_offline(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "refs.bib").write_text("@inproceedings{a, title={T}, booktitle={CVPR}}\n@article{b, title={U}}\n", encoding="utf-8")
            (root / "refs.ris").write_text("TY  - JOUR\nTI  - V\nJO  - Nature Communications\nER  -\n", encoding="utf-8")
            records = run("extract", root / "refs.bib", root / "refs.ris")
            self.assertEqual([r["venue"] for r in records], ["CVPR", "", "Nature Communications"])
            self.assertIn("note", records[1])
            data = root / "data"
            data.mkdir()
            (data / "ccf_conferences.json").write_text(json.dumps({"CVPR": "A"}), encoding="utf-8")
            (data / "journal_scores.json").write_text(json.dumps({"nature communications": {"quartile": "Q1"}}), encoding="utf-8")
            result = run("lookup", "--data", data, "cvpr", "Nature Communications", "Unknown Venue")
            self.assertEqual(result[0]["matches"], {"ccf_conferences.json": "A"})
            self.assertIn("待複查", result[1]["status"])
            self.assertEqual(result[2]["matches"], {})
            self.assertIn("查無", result[2]["status"])


if __name__ == "__main__":
    unittest.main()
