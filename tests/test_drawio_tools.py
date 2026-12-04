import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
CHECK = REPO / "skills/research-figure/scripts/drawio/check_drawio.py"

DRAWIO = """<mxfile><diagram name="p"><mxGraphModel><root>
<mxCell id="0"/><mxCell id="1" parent="0"/>
<mxCell id="a" value="Encoder" style="rounded=1;" vertex="1" parent="1"><mxGeometry x="10" y="10" width="120" height="40" as="geometry"/></mxCell>
<mxCell id="b" value="Decoder" style="rounded=1;" vertex="1" parent="1"><mxGeometry x="200" y="10" width="120" height="40" as="geometry"/></mxCell>
<mxCell id="e" edge="1" source="a" target="b" parent="1"><mxGeometry relative="1" as="geometry"/></mxCell>
</root></mxGraphModel></diagram></mxfile>"""


class DrawioToolTests(unittest.TestCase):
    def test_check_runs_on_minimal_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "a.drawio"
            path.write_text(DRAWIO, encoding="utf-8")
            out = subprocess.run([sys.executable, str(CHECK), str(path)], capture_output=True, text=True)
            self.assertIn("vertices: 2", out.stdout + out.stderr)
            self.assertIn("edges: 1", out.stdout + out.stderr)


if __name__ == "__main__":
    unittest.main()
