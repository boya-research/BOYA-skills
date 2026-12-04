import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
SCRIPT = REPO / "skills/review-response/scripts/check_response.py"


class CheckResponseTests(unittest.TestCase):
    def test_findings(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "sec").mkdir()
            (root / "sec" / "method.tex").write_text("\\section{Method}\\label{sec:method}\nWe add a \\emph{contrastive} loss.\n", encoding="utf-8")
            (root / "main.tex").write_text("\\input{sec/method}\n% comment\n", encoding="utf-8")
            (root / "marked.tex").write_text("\\section{Method}\\label{sec:method}\nWe add a \\added{\\emph{contrastive}} \\deleted{simple} loss.\n", encoding="utf-8")
            (root / "response.tex").write_text(
                "R1-C1: see \\ref{sec:method} and \\ref{sec:missing}.\n"
                "\\RevisedExcerpt{We add a contrastive loss.}\n\\RevisedExcerpt{Text that is not there.}\n"
                "R9-C9: extra.\n", encoding="utf-8")
            (root / "ledger.md").write_text(
                "| 編號 | 作者同意 | 狀態 |\n|---|---|---|\n| R1-C1 | 是 | 已完成 |\n| R1-C2 | 待決定 | 已完成 |\n", encoding="utf-8")
            out = subprocess.run([sys.executable, str(SCRIPT), "--response", str(root / "response.tex"), "--manuscript", str(root / "main.tex"),
                                  "--ledger", str(root / "ledger.md"), "--marked", str(root / "marked.tex")], capture_output=True, text=True)
            self.assertEqual(out.returncode, 1, out.stderr)
            codes = sorted(f["code"] for f in json.loads(out.stdout)["findings"])
            self.assertEqual(codes, ["DONE_WITHOUT_AGREEMENT", "ID_NOT_ANSWERED", "ID_NOT_IN_LEDGER", "QUOTE_NOT_IN_MANUSCRIPT", "REF_NOT_FOUND"])


if __name__ == "__main__":
    unittest.main()
