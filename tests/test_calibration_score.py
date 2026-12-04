import importlib.util
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("cal", REPO / "scripts/calibration-score.py")
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class CalibrationTests(unittest.TestCase):
    def test_score(self):
        known = [{"paper_id": "a", "known_decision": "Accept (Poster)"}, {"paper_id": "b", "known_decision": "Reject"},
                 {"paper_id": "c", "known_decision": "Reject"}, {"paper_id": "d", "known_decision": "Accept (Oral)"}]
        verdict = [{"paper_id": "a", "model_verdict": "建議錄取"}, {"paper_id": "b", "model_verdict": "建議錄取"},
                   {"paper_id": "c", "model_verdict": "無法判斷"}]
        result = mod.score(known, verdict)
        self.assertEqual(result["missing_verdicts"], ["d"])
        self.assertEqual(result["agreement_on_judged"], 0.5)
        self.assertEqual(len(result["mismatches"]), 2)


if __name__ == "__main__":
    unittest.main()
