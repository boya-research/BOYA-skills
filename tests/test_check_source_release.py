import importlib.util
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
SCRIPT = REPO / "skills/journal-fit/scripts/check_source_release.py"
spec = importlib.util.spec_from_file_location("check_source_release", SCRIPT)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

MAIN = r"""\documentclass{article}
\usepackage{graphicx}
\graphicspath{{figs/}}
\newcommand{\ab}[1]{{\color{orange}[AB: #1]}}
\newcommand{\method}{Foo}
\newcommand{\better}[1]{\textcolor{green}{#1}}
\begin{document}
\input{sections/intro}
\includegraphics[width=\linewidth]{teaser}
\begin{overpic}[width=\linewidth]{figs/overlay.pdf}\end{overpic}
Gain \better{0.2}.
% 審稿人二說這裡太弱，先藏起來
Our method\ab{check this number} works.%
\iffalse
Old paragraph that reviewers should not see.
\ifdraft nested \fi
still hidden
\fi
Visible again. 50\% of cases.
\begin{comment}
hidden env text
\end{comment}
\bibliographystyle{plain}
\bibliography{refs}
\end{document}
"""


class CheckSourceReleaseTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)

    def tearDown(self):
        self.temp.cleanup()

    def write(self, rel, text=""):
        path = self.root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")

    def codes(self, result):
        return {f["code"]: f for f in result["findings"]}

    def build_project(self):
        self.write("main.tex", MAIN)
        self.write("sections/intro.tex", "Intro text. TODO: add citation\n")
        self.write("sections/old_intro.tex", "old\n")
        self.write("sections/appendix.tex", "unused appendix\n")
        self.write("figs/teaser.pdf", "%PDF")
        self.write("figs/overlay.pdf", "%PDF")
        self.write("figs/plot_b.png", "png")
        self.write("figs/template.pdf", "pdf")
        self.write("refs.bib", "@article{a, title={A}}\n")
        self.write("old.bib", "")
        self.write("rebuttal.tex", "\\documentclass{article}\n")
        self.write("main.aux", "")
        self.write("main.pdf", "%PDF")
        self.write(".DS_Store", "")
        self.write(".git/HEAD", "ref: refs/heads/main\n")

    def test_full_project(self):
        self.build_project()
        result = mod.check(self.root, None)
        codes = self.codes(result)
        self.assertEqual(result["main"], "main.tex")
        self.assertEqual(result["used_tex"], 2)
        self.assertIn("rebuttal.tex", codes["MULTIPLE_MAIN"]["where"])
        hidden = " ".join(codes["HIDDEN_BLOCK"]["where"])
        self.assertIn("Old paragraph", hidden)
        self.assertIn("still hidden", hidden)
        self.assertIn("hidden env text", hidden)
        self.assertNotIn("Visible again", hidden)
        self.assertIn("main.tex:13", codes["ANNOTATION_MACRO"]["where"][0])
        self.assertEqual(len(codes["ANNOTATION_MACRO"]["where"]), 1)  # \\better 只上色、不帶批註標籤，不算
        self.assertIn("\\ab", codes["ANNOTATION_MACRO"]["detail"])
        self.assertTrue(any("sections/intro.tex:1" in w for w in codes["LEFTOVER_TODO"]["where"]))
        comments = codes["COMMENTS"]["where"]
        self.assertEqual(len(comments), 1)  # 行尾單獨的 % 與跳脫的 \% 不算
        self.assertIn("審稿人二", comments[0])
        suspects = set(codes["SUSPECT_FILE"]["where"])
        self.assertEqual(suspects, {"old.bib", "rebuttal.tex", "sections/old_intro.tex"})
        self.assertEqual(codes["UNUSED_TEX"]["where"], ["sections/appendix.tex"])
        self.assertEqual(set(codes["UNUSED_GRAPHIC"]["where"]), {"figs/template.pdf", "figs/plot_b.png"})
        self.assertEqual(set(codes["BUILD_ARTIFACT"]["where"]), {".DS_Store", "main.aux"})
        self.assertIn("GIT_DIR", codes)
        self.assertIn("MISSING_BBL", codes)
        self.assertNotIn("UNRESOLVED_PATH", codes)
        self.assertGreaterEqual(result["must_fix"], 6)

    def test_clean_project_and_cli(self):
        self.write("paper.tex", "\\documentclass{article}\n\\begin{document}\nHello.\n\\end{document}\n")
        out = subprocess.run([sys.executable, str(SCRIPT), str(self.root)], capture_output=True, text=True)
        self.assertEqual(out.returncode, 0, out.stderr)
        result = json.loads(out.stdout)
        self.assertEqual(result["findings"], [])
        self.assertIn("零發現不等於", result["note"])
        self.assertTrue((self.root / "paper.tex").is_file())  # 唯讀，不刪檔

    def test_bbl_and_unresolved(self):
        self.write("main.tex", "\\documentclass{article}\n\\begin{document}\n\\includegraphics{\\figdir/a}\n"
                               "\\input{missing}\n\\bibliography{refs}\n\\end{document}\n")
        self.write("refs.bib", "")
        self.write("main.bbl", "")
        codes = self.codes(mod.check(self.root, None))
        self.assertNotIn("MISSING_BBL", codes)
        self.assertEqual(len(codes["UNRESOLVED_PATH"]["where"]), 2)

    def test_suspect_name_boundaries(self):
        for name in ("rebuttal", "paper_v2", "old_fig", "response-letter", "draft"):
            self.assertTrue(mod.SUSPECT_NAME.search(name), name)
        for name in ("template", "overview", "bold", "resnetv2", "attempt"):
            self.assertFalse(mod.SUSPECT_NAME.search(name), name)

    def test_annotation_heuristic(self):
        self.assertTrue(mod.is_annotation("zl", r"{\color{red}[ZL: #1]}"))
        self.assertTrue(mod.is_annotation("authornote", r"\textcolor{blue}{#1}"))
        self.assertFalse(mod.is_annotation("hl", r"\textcolor{Highlight}{#1}"))
        self.assertFalse(mod.is_annotation("better", r"\textcolor{green}{(+#1)}"))
        self.assertFalse(mod.is_annotation("zl", r"[ZL: #1]"))  # 沒上色

    def test_main_required_when_ambiguous(self):
        self.write("a.tex", "\\documentclass{article}\n")
        self.write("b.tex", "\\documentclass{article}\n")
        with self.assertRaises(SystemExit):
            mod.check(self.root, None)
        self.assertEqual(mod.check(self.root, "a.tex")["main"], "a.tex")


if __name__ == "__main__":
    unittest.main()
