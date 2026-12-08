import contextlib
import importlib.util
import io
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
TPL = REPO / "skills/research-figure/scripts/figure_templates"
spec = importlib.util.spec_from_file_location("figure_templates_cli", TPL / "templates.py")
cli = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cli)
HAS_MPL = importlib.util.find_spec("matplotlib") is not None
RSCRIPT = shutil.which("Rscript")


class CatalogTests(unittest.TestCase):
    def test_every_entry_has_files(self):
        catalog = json.loads((TPL / "catalog.json").read_text(encoding="utf-8"))["templates"]
        ids = [t["id"] for t in catalog]
        self.assertEqual(len(ids), len(set(ids)))
        self.assertEqual({t["field"] for t in catalog} - {"文科", "理科", "共用"}, set())
        for t in catalog:
            for path in (TPL / f"{t['id']}.py", TPL / "demo" / f"{t['id']}.csv", TPL / "previews" / f"{t['id']}.png"):
                self.assertTrue(path.is_file(), path)
            source = (TPL / f"{t['id']}.py").read_text(encoding="utf-8")
            self.assertIn(f'TEMPLATE_ID = "{t["id"]}"', source)
            header = (TPL / "demo" / f"{t['id']}.csv").read_text(encoding="utf-8").splitlines()[0].split(",")
            self.assertEqual([c for c in t["columns"] if c not in header], [], t["id"])
        for t in catalog:
            if t.get("r"):
                source = (TPL / "r" / f"{t['id']}.R").read_text(encoding="utf-8")
                self.assertIn(f'TEMPLATE_ID <- "{t["id"]}"', source)
        # 三類都要有範本（文理同等重要）
        self.assertEqual({t["field"] for t in catalog}, {"文科", "理科", "共用"})

    def test_search_and_copy(self):
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            self.assertEqual(cli.main(["search", "問卷"]), 0)
        self.assertIn("likert_diverging", buf.getvalue())
        with tempfile.TemporaryDirectory() as tmp, contextlib.redirect_stdout(io.StringIO()):
            dest = Path(tmp) / "figs"
            cli.main(["copy", "dot_ci", "--to", str(dest)])
            for name in ("dot_ci.py", "_figkit.py", "plot_style.py"):
                self.assertTrue((dest / name).is_file())
            (dest / "dot_ci.py").write_text("# 作者改過\n", encoding="utf-8")
            cli.main(["copy", "dot_ci", "--to", str(dest)])
            self.assertEqual((dest / "dot_ci.py").read_text(encoding="utf-8"), "# 作者改過\n")


class FigkitTests(unittest.TestCase):
    def test_summary_math(self):
        sys.path.insert(0, str(TPL.parent))
        spec_fk = importlib.util.spec_from_file_location("_figkit", TPL / "_figkit.py")
        fk = importlib.util.module_from_spec(spec_fk)
        spec_fk.loader.exec_module(fk)
        mean, lo, hi, n = fk.summarize([1.0, 2.0, 3.0], "ci95")
        self.assertEqual((mean, n), (2.0, 3))
        self.assertAlmostEqual(hi - mean, 4.303 * 1 / 3 ** 0.5, places=3)
        self.assertEqual(fk.summarize([5.0], "ci95")[1:3], (5.0, 5.0))
        self.assertEqual(fk.text_color("#000000"), "white")
        self.assertEqual(fk.text_color("#FFFFFF"), "black")


def load_template(name):
    sys.path.insert(0, str(TPL))
    spec_t = importlib.util.spec_from_file_location(name, TPL / f"{name}.py")
    mod = importlib.util.module_from_spec(spec_t)
    spec_t.loader.exec_module(mod)
    return mod


class ComputationTests(unittest.TestCase):
    def test_roc_auc_and_ap(self):
        roc = load_template("roc_pr")
        _, _, auc, ap, prev = roc.curves([(0.9, 1), (0.8, 1), (0.3, 0), (0.1, 0)])
        self.assertAlmostEqual(auc, 1.0)
        self.assertAlmostEqual(ap, 1.0)
        _, _, auc, _, _ = roc.curves([(0.5, 1), (0.5, 0)])
        self.assertAlmostEqual(auc, 0.5)

    def test_kaplan_meier(self):
        km = load_template("survival_km")
        curve, censored = km.km([(1, 1), (2, 0), (3, 1), (4, 1)])
        self.assertAlmostEqual(curve[1][1], 0.75)
        self.assertAlmostEqual(curve[2][1], 0.375)
        self.assertEqual(curve[-1][1], 0.0)
        self.assertEqual(censored[0][0], 2)

    def test_frontier_and_correlation(self):
        tf = load_template("tradeoff_frontier")
        front = tf.frontier([("a", 1, 5), ("b", 2, 4), ("c", 3, 6)], True)
        self.assertEqual([p[0] for p in front], ["a", "c"])
        cm = load_template("correlation_matrix")
        self.assertAlmostEqual(cm.corr([1, 2, 3], [2, 4, 6]), 1.0)
        self.assertEqual(cm.ranks([10, 30, 20, 20]), [1, 4, 2.5, 2.5])


@unittest.skipUnless(HAS_MPL, "需要 matplotlib")
class RenderTests(unittest.TestCase):
    def test_templates_render_and_refuse(self):
        catalog = json.loads((TPL / "catalog.json").read_text(encoding="utf-8"))["templates"]
        with tempfile.TemporaryDirectory() as tmp:
            for t in catalog:
                out = Path(tmp) / f"{t['id']}.pdf"
                run = subprocess.run([sys.executable, str(TPL / f"{t['id']}.py"), "--demo", "--out", str(out)],
                                     capture_output=True, text=True)
                self.assertEqual(run.returncode, 0, run.stderr)
                self.assertIn("不能放進論文", run.stderr)
            small = Path(tmp) / "small.csv"
            small.write_text("group,value\nA,1\nA,2\nB,3\n", encoding="utf-8")
            run = subprocess.run([sys.executable, str(TPL / "violin_points.py"), "--data", str(small),
                                  "--out", str(Path(tmp) / "v.pdf")], capture_output=True, text=True)
            self.assertNotEqual(run.returncode, 0)
            self.assertIn("box_points", run.stderr)



@unittest.skipUnless(RSCRIPT, "需要 Rscript 與 ggplot2")
class RRenderTests(unittest.TestCase):
    def test_r_templates_render(self):
        catalog = json.loads((TPL / "catalog.json").read_text(encoding="utf-8"))["templates"]
        with tempfile.TemporaryDirectory() as tmp:
            for t in [t for t in catalog if t.get("r")]:
                out = Path(tmp) / f"{t['id']}.pdf"
                run = subprocess.run([RSCRIPT, str(TPL / "r" / f"{t['id']}.R"), "--demo", "--out", str(out)],
                                     capture_output=True, text=True)
                self.assertEqual(run.returncode, 0, run.stderr)
                self.assertTrue(out.is_file())
                self.assertIn("不能放進論文", run.stderr)


if __name__ == "__main__":
    unittest.main()
