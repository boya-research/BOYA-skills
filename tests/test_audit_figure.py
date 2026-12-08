import importlib.util
import subprocess
import sys
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
SCRIPT = REPO / "skills/research-figure/scripts/audit_figure.py"
spec = importlib.util.spec_from_file_location("audit_figure", SCRIPT)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class AuditFigureTests(unittest.TestCase):
    def test_self_test(self):
        out = subprocess.run([sys.executable, str(SCRIPT), "--self-test"], capture_output=True, text=True, check=True)
        self.assertIn("passed", out.stdout)

    def test_scale_and_fonts(self):
        page = (0.0, 0.0, 432.0, 216.0)
        texts = [{"text": "epoch", "bbox": (200, 200, 230, 210), "size": 10}]
        scale = (85 / 25.4 * 72) / 432
        self.assertEqual([f["code"] for f in mod.audit_geometry(page, texts, scale)], ["FONT_TOO_SMALL"])
        self.assertEqual(mod.audit_geometry(page, texts, 1.0), [])
        at_threshold = [{"text": "D1", "bbox": (10, 10, 20, 16), "size": 5.99}]
        self.assertEqual(mod.audit_geometry(page, at_threshold, 1.0, min_font_pt=6.0), [])
        self.assertEqual([f["code"] for f in mod.audit_fonts([(1, "ttf", "Type3", "X", "F", "")])], ["TYPE3_FONT"])


if __name__ == "__main__":
    unittest.main()
