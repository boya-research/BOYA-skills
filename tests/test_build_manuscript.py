import importlib.util
import json
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
SCRIPT = REPO / "skills/citation-format/scripts/build_manuscript.py"
spec = importlib.util.spec_from_file_location("build_manuscript", SCRIPT)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

TABLE = (
    "<w:tbl><w:tblPr><w:tblBorders><w:insideV w:val=\"single\"/></w:tblBorders></w:tblPr>"
    "<w:tr><w:tc><w:p/></w:tc><w:tc><w:tcPr><w:tcW/></w:tcPr><w:p/></w:tc></w:tr>"
    "<w:tr><w:tc><w:p/></w:tc><w:tc><w:p/></w:tc></w:tr></w:tbl>"
)


class BuildManuscriptTests(unittest.TestCase):
    def test_dry_run_command(self):
        out = subprocess.run([sys.executable, str(SCRIPT), "build", "--input", "a.md", "--out", "a.docx", "--bib", "r.bib", "--csl", "gb.csl", "--crossref", "--dry-run"], capture_output=True, text=True, check=True).stdout
        self.assertIn("--citeproc --bibliography r.bib", out)
        self.assertIn("--filter pandoc-crossref", out)

    def test_three_line_and_check(self):
        new = mod.apply_three_line("<w:body>" + TABLE + "</w:body>")
        self.assertIn('<w:insideV w:val="nil"/>', new)
        self.assertNotIn('<w:insideV w:val="single"/>', new)
        first_row = new.split("</w:tr>")[0]
        self.assertEqual(first_row.count('w:sz="6"'), 2)
        self.assertNotIn('w:sz="6"', new.split("</w:tr>")[1])
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "a.docx"
            with zipfile.ZipFile(path, "w") as z:
                z.writestr("word/document.xml", "<w:document><w:body>" + TABLE + "<w:sectPr/></w:body></w:document>")
                z.writestr("word/styles.xml", '<w:rFonts w:ascii="Times New Roman" w:eastAsia="SimSun"/>')
                z.writestr("word/footer1.xml", '<w:instrText> PAGE </w:instrText>')
            mod.rewrite_docx(path, mod.apply_three_line)
            report = mod.check_docx(path)
            self.assertEqual((report["tables"], report["three_line_tables"], report["sections"]), (1, 1, 1))
            self.assertEqual(report["fonts_declared"], ["SimSun", "Times New Roman"])
            self.assertTrue(report["page_number_field"])


if __name__ == "__main__":
    unittest.main()
