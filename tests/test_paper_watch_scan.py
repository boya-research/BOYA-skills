import datetime as dt
import importlib.util
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("scan", REPO / "skills/paper-watch/scripts/scan.py")
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

OPENALEX = {"results": [{
    "id": "https://openalex.org/W1", "doi": "https://doi.org/10.1/ABC", "title": "Graph Neural Network for X",
    "publication_date": "2026-12-01", "authorships": [{"author": {"display_name": "A. Author"}}],
    "primary_location": {"source": {"display_name": "Venue"}, "landing_page_url": "https://arxiv.org/abs/2612.00001v2"},
    "abstract_inverted_index": {"We": [0], "study": [1], "molecule": [2]}}]}

ARXIV = """<feed xmlns="http://www.w3.org/2005/Atom" xmlns:arxiv="http://arxiv.org/schemas/atom">
<entry><id>http://arxiv.org/abs/2612.00001v1</id><published>2026-12-01T00:00:00Z</published>
<title>Graph Neural Network for X</title><summary>We study message passing.</summary><author><name>A. Author</name></author></entry>
<entry><id>http://arxiv.org/abs/2611.00002v1</id><published>2026-11-01T00:00:00Z</published>
<title>Old paper</title><summary>old</summary><author><name>B</name></author></entry>
</feed>"""


class ScanTests(unittest.TestCase):
    def test_parse_dedupe_grade(self):
        a = mod.parse_openalex(OPENALEX, "graph neural network")
        self.assertEqual(a[0]["abstract"], "We study molecule")
        self.assertEqual((a[0]["doi"], a[0]["arxiv"]), ("10.1/abc", "2612.00001"))
        b = mod.parse_arxiv(ARXIV, "message passing", "2026-11-27", "2026-12-04")
        self.assertEqual(len(b), 1)
        merged = mod.dedupe(a + b)
        self.assertEqual(len(merged), 1)
        self.assertEqual(sorted(merged[0]["sources"]), ["arxiv", "openalex"])
        graded = mod.grade(merged[0], {"core_terms": ["graph neural network"], "exclude_terms": ["molecule"]})
        self.assertEqual(graded["level"], "高")
        self.assertIn("排除主題", graded["tags"])
        pooled = mod.grade(dict(merged[0], venue="Venue X"), {"core_terms": [], "venue_pool": ["venue"]})
        self.assertIn("期刊池內", pooled["tags"])

    def test_dry_run_and_since(self):
        result = mod.scan({"core_terms": ["x"], "sources": ["openalex"], "days": 7}, dt.date(2026, 12, 4), {"last_scan": "2026-12-01"}, True)
        self.assertEqual(result["range"], ["2026-12-01", "2026-12-04"])
        self.assertIn("to_publication_date%3A2026-12-04", result["queries"][0]["url"])


if __name__ == "__main__":
    unittest.main()
