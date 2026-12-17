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

    def test_caption_ratio(self):
        texts = [{"text": "tick", "size": 6.0}, {"text": " ", "size": 1.0}]
        # 6 pt 對 8 pt 圖說剛好是 75%，不算明顯太小；對 9 pt 圖說就算
        self.assertEqual(mod.audit_caption_ratio(texts, 1.0, 8.0), [])
        found = mod.audit_caption_ratio(texts, 1.0, 9.0)
        self.assertEqual([(f["code"], f["count"]) for f in found], [("FONT_BELOW_CAPTION", 1)])
        # 縮到最終寬度後才比
        self.assertEqual(len(mod.audit_caption_ratio([{"text": "x", "size": 10}], 0.6, 9.0)), 1)

    def test_rasters(self):
        page = (0.0, 0.0, 300.0, 200.0)
        self.assertEqual(mod.audit_rasters(page, []), [])
        whole = mod.audit_rasters(page, [(0, 0, 300, 200)])
        self.assertEqual([(f["level"], f["code"]) for f in whole], [("必改", "RASTER_FIGURE")])
        photo = mod.audit_rasters(page, [(0, 0, 300, 200)], photo=True)
        self.assertEqual([f["level"] for f in photo], ["請看一眼"])
        part = mod.audit_rasters(page, [(10, 10, 80, 80), (100, 10, 170, 80), (200, 10, 210, 20)])
        self.assertEqual([(f["code"], f["count"]) for f in part], [("RASTER_IMAGE", 2)])
        # 色條、小圖示（每張小於頁面 5%）不提醒
        self.assertEqual(mod.audit_rasters(page, [(280, 10, 290, 190)]), [])

    def test_whitespace(self):
        page = (0.0, 0.0, 300.0, 200.0)
        self.assertEqual(mod.audit_whitespace(page, []), [])
        self.assertEqual(mod.audit_whitespace(page, [(3, 3, 297, 197)]), [])
        found = mod.audit_whitespace(page, [(3, 40, 297, 197)])
        self.assertEqual([f["code"] for f in found], ["WHITESPACE"])
        self.assertIn("上側", found[0]["detail"])
        # 比例超過但實際不到 2 mm（小圖）不提醒
        tiny = (0.0, 0.0, 40.0, 30.0)
        self.assertEqual(mod.audit_whitespace(tiny, [(0, 4, 40, 30)]), [])

    def test_visible_drawing(self):
        page = (0.0, 0.0, 300.0, 200.0)
        self.assertFalse(mod.visible_drawing((1.0, 1.0, 1.0), None, page, page))
        self.assertFalse(mod.visible_drawing(None, None, (10, 10, 20, 20), page))
        self.assertFalse(mod.visible_drawing((0.9, 0.9, 0.9), None, page, page))
        self.assertTrue(mod.visible_drawing(None, (0, 0, 0), (10, 10, 50, 10), page))
        self.assertTrue(mod.visible_drawing((0.2, 0.4, 0.8), None, (10, 10, 50, 40), page))


if __name__ == "__main__":
    unittest.main()
