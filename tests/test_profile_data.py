import importlib.util
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("profile_data", REPO / "skills/research-figure/scripts/profile_data.py")
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

CSV = """method,dataset,seed,score,note
Ours,A,1,0.81,
Ours,A,2,0.79,
Ours,A,3,NA,crashed
Base,A,1,0.70,
Base,A,2,0.72,
"""


class ProfileDataTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.path = Path(self.tmp.name) / "r.csv"
        self.path.write_text(CSV, encoding="utf-8")

    def tearDown(self):
        self.tmp.cleanup()

    def test_columns_and_groups(self):
        fields, rows = mod.read_rows(self.path, None)
        result = mod.profile(fields, rows, None, "method")
        score = result["columns"]["score"]
        self.assertEqual(result["rows"], 5)
        self.assertEqual(score["type"], "數值")
        self.assertEqual(score["missing"], 1)
        self.assertAlmostEqual(score["median"], 0.755)
        self.assertTrue(result["columns"]["seed"]["integer_only"])
        self.assertEqual(result["columns"]["dataset"]["distinct"], 1)
        self.assertEqual(result["groups"]["valid_n"]["Ours"]["score"], 2)
        self.assertTrue(any("少於" in n for n in result["notes"]))
        self.assertTrue(any("只有一個值" in n for n in result["notes"]))

    def test_unknown_column(self):
        fields, rows = mod.read_rows(self.path, None)
        with self.assertRaises(SystemExit):
            mod.profile(fields, rows, ["nope"], None)

    def test_quantile(self):
        self.assertEqual(mod.quantile([1.0, 2.0, 3.0, 4.0], 0.5), 2.5)


if __name__ == "__main__":
    unittest.main()
