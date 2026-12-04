import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
SCRIPT = REPO / "skills/systematic-review/scripts/prisma_counts.py"


class PrismaCountsTests(unittest.TestCase):
    def test_counts_and_warnings(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "identified.csv").write_text("id,source,duplicate_of\n1,Scopus,\n2,Scopus,\n3,WoS,1\n4,WoS,\n", encoding="utf-8")
            (root / "screening.csv").write_text(
                "id,stage,reviewer,decision,reason_code,note\n"
                "1,title_abstract,final,include,,\n"
                "2,title_abstract,final,exclude,E1,\n"
                "4,title_abstract,ai,include,,\n"
                "1,fulltext,final,exclude,,\n",
                encoding="utf-8",
            )
            out = subprocess.run([sys.executable, str(SCRIPT), "--identified", str(root / "identified.csv"), "--screening", str(root / "screening.csv")], capture_output=True, text=True, check=True)
            data = json.loads(out.stdout)
            self.assertEqual(data["identified"]["total"], 4)
            self.assertEqual(data["duplicates_removed"], 1)
            self.assertEqual(data["after_deduplication"], 3)
            ta = data["screening"]["title_abstract"]
            self.assertEqual((ta["screened"], ta["included"], ta["excluded"]), (3, 1, 1))
            self.assertEqual(ta["pending"], ["4"])
            self.assertEqual(data["screening"]["fulltext"]["exclusion_reasons"], {"未填代碼": 1})
            self.assertTrue(any("待研究者裁決" in w for w in data["warnings"]))
            self.assertTrue(any("未填排除代碼" in w for w in data["warnings"]))


if __name__ == "__main__":
    unittest.main()
