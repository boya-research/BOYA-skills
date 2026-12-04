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


if __name__ == "__main__":
    unittest.main()
