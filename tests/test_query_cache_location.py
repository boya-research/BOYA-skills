"""查詢快取不得預設寫進使用者的研究資料夾。"""

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
SCRIPTS = ("skills/reference-check/scripts/collect_evidence.py", "skills/literature-search/scripts/search_sources.py")


class QueryCacheLocationTests(unittest.TestCase):
    def test_default_cache_is_outside_the_working_folder(self):
        for name in SCRIPTS:
            with self.subTest(script=name):
                text = (REPO / name).read_text(encoding="utf-8")
                self.assertIn("tempfile.gettempdir()", text)
                self.assertNotIn('Path(".boya-cache', text)
                with tempfile.TemporaryDirectory() as tmp:
                    out = subprocess.run([sys.executable, str(REPO / name), "--help"], cwd=tmp, capture_output=True, text=True)
                    self.assertEqual(out.returncode, 0, out.stderr)
                    self.assertEqual(list(Path(tmp).iterdir()), [])


if __name__ == "__main__":
    unittest.main()
