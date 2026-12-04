import importlib.util
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("plot_style", REPO / "skills/research-figure/scripts/plot_style.py")
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class PlotStyleTests(unittest.TestCase):
    def test_helpers(self):
        self.assertAlmostEqual(mod.figsize(85.0)[0], 85 / 25.4)
        colors = mod.method_colors(["A", "Ours", "B"], ours="Ours")
        self.assertEqual(colors["Ours"], mod.OKABE_ITO[0])
        self.assertEqual(mod.style_params()["pdf.fonttype"], 42)
        with self.assertRaises(ValueError):
            mod.method_colors([str(i) for i in range(9)])


if __name__ == "__main__":
    unittest.main()
