import importlib.util
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("plot_style", REPO / "skills/research-figure/scripts/plot_style.py")
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class PlotStyleTests(unittest.TestCase):
    def test_nice_ticks_and_pack(self):
        self.assertEqual(mod.nice_ticks(30.3, 96.9), [40, 50, 60, 70, 80, 90])
        self.assertEqual(mod.nice_ticks(0, 1), [0.0, 0.25, 0.5, 0.75, 1.0])
        self.assertEqual(mod.nice_ticks(80.1, 84.9), [81, 82, 83, 84])
        for lo, hi in [(0.0013, 0.0098), (-3.2, 7.7), (1, 1000)]:
            ticks = mod.nice_ticks(lo, hi)
            self.assertTrue(lo <= ticks[0] and ticks[-1] <= hi and len(ticks) >= 2)
        with self.assertRaises(ValueError):
            mod.nice_ticks(5, 5)
        plain, pack = mod.style_params(), mod.style_params(pack="ml-conference")
        self.assertNotIn("axes.grid", plain)
        self.assertTrue(pack["axes.grid"])
        self.assertEqual(pack["xtick.labelsize"], pack["font.size"])
        with self.assertRaises(ValueError):
            mod.style_params(pack="unknown")

    def test_helpers(self):
        self.assertAlmostEqual(mod.figsize(85.0)[0], 85 / 25.4)
        colors = mod.method_colors(["A", "Ours", "B"], ours="Ours")
        self.assertEqual(colors["Ours"], mod.OKABE_ITO[0])
        self.assertEqual(mod.style_params()["pdf.fonttype"], 42)
        with self.assertRaises(ValueError):
            mod.method_colors([str(i) for i in range(9)])

    def test_scaling_and_colors(self):
        self.assertAlmostEqual(mod.printed_pt(14, 340, 85), 3.5)
        self.assertEqual(mod.lighten("#000000", 0.5), "#808080")
        self.assertEqual(mod.lighten("#0072B2", 0), "#0072B2")
        scale = mod.diverging_colors(5)
        self.assertEqual(len(scale), 5)
        self.assertEqual(scale[0], "#0072B2")
        self.assertEqual(scale[2], "#F2F2F2")
        self.assertEqual(scale[4], "#D55E00")
        self.assertEqual(len(mod.diverging_colors(4)), 4)


if __name__ == "__main__":
    unittest.main()
