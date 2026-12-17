import importlib.util
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("latex_lint", REPO / "skills/academic-revision/scripts/latex_lint.py")
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

TEX = r"""Accuracy improves by 3% over baselines.
Escaped 3\% is fine. % 5% inside a comment is fine
As shown in Table \ref{tab:a} and prior work \cite{x}.
Good: Table~\ref{tab:a} and work~\cite{x}.
He said "hello there" loudly.
\begin{figure}
\label{fig:a}
\caption{Cap}
\end{figure}
\begin{table}
\caption{T}
\end{table}
\label{tab:a}
\vspace{-2mm}
TODO fix
See \ref{fig:missing}.
"""


class LatexLintTests(unittest.TestCase):
    def test_sources(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "a.tex"
            path.write_text(TEX, encoding="utf-8")
            codes = sorted(f["code"] for f in mod.lint_sources([path]))
        self.assertEqual(codes, sorted([
            "UNESCAPED_PERCENT", "MISSING_TIE", "MISSING_TIE", "STRAIGHT_QUOTES", "LABEL_BEFORE_CAPTION",
            "FLOAT_NO_LABEL", "NEGATIVE_VSPACE", "LEFTOVER_TODO", "UNDEFINED_REF"]))

    def test_log(self):
        with tempfile.TemporaryDirectory() as tmp:
            log = Path(tmp) / "a.log"
            log.write_text("Overfull \\hbox (12.3pt too wide)\nLaTeX Warning: Citation `foo' on page 2 undefined\n", encoding="utf-8")
            self.assertEqual(sorted(f["code"] for f in mod.lint_log(log)), ["OVERFULL_BOX", "UNDEFINED_CITATION"])


STYLE_TEX = r"""\section{Introduction}
We propose a novel method. It's simple --- and it isn't slow.
It is widely believed that scaling helps.
Prior work shows gains~\cite{a,b}. Accuracy is 81.23\% on ImageNet.
\section{Related Work}
\subsection{Only One}
Text --- more text --- and more here.
\section{A Very Long Section Title About Things}
\subsubsection{Deep}
Range 1--2 is fine. It is widely believed~\citep{c}. % It's in a comment, novel
\section{Conclusion}
"""


class StylePackTests(unittest.TestCase):
    def run_style(self, text, **kw):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "a.tex"
            path.write_text(text, encoding="utf-8")
            return mod.lint_style_ml_conference([path], **kw)

    def test_ml_conference(self):
        found = self.run_style(STYLE_TEX)
        codes = sorted(f["code"] for f in found)
        self.assertEqual(codes, sorted([
            "CONTRACTION", "SELF_PRAISE", "UNCITED_CONSENSUS", "PRECISION", "LONG_TITLE", "SUBSUBSECTION",
            "LONE_SUBSECTION", "RELATED_WORK_EARLY", "FEW_REFERENCES", "DASHES"]))
        self.assertTrue(all(f["level"] == "建議" for f in found))
        refs = next(f for f in found if f["code"] == "FEW_REFERENCES")
        self.assertIn("3 筆", refs["hint"])
        self.assertIn("不得為湊數", refs["hint"])
        consensus = [f for f in found if f["code"] == "UNCITED_CONSENSUS"]
        self.assertEqual(len(consensus), 1)  # 第 10 行同行有引用，不算
        self.assertIn("3 處", next(f for f in found if f["code"] == "DASHES")["hint"])  # 1--2 是數字範圍，不算

    def test_quiet_cases(self):
        self.assertEqual(self.run_style("\\section{Method}\nPlain text with 81.2\\% accuracy.\n"), [])
        background = "\\section{Introduction}\nx\n\\section{Background}\ny\n"
        self.assertNotIn("RELATED_WORK_EARLY", [f["code"] for f in self.run_style(background)])

    def test_cli_keeps_exit_code(self):
        import json
        import subprocess
        import sys
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "a.tex"
            path.write_text("We isn't sure.\n", encoding="utf-8")
            out = subprocess.run([sys.executable, str(REPO / "skills/academic-revision/scripts/latex_lint.py"),
                                  str(path), "--style", "ml-conference"], capture_output=True, text=True)
        self.assertEqual(out.returncode, 0)  # 風格建議不影響結束碼
        self.assertEqual([f["code"] for f in json.loads(out.stdout)["style_suggestions"]], ["CONTRACTION"])


if __name__ == "__main__":
    unittest.main()
