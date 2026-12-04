import importlib.util
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("check_privacy", REPO / "scripts/check-privacy.py")
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class PrivacyTests(unittest.TestCase):
    def test_scan(self):
        home = "/" + "Users/alice/x"
        token = "gh" + "p_" + "a" * 36
        lines = [
            f"path {home}",
            f"token {token}",
            "generic /Users/<you>/repo is fine",
            f"allowed {home} privacy-check: allow",
            "mail someone" + "@university.edu",
        ]
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "a.md"
            path.write_text("\n".join(lines), encoding="utf-8")
            errors, warnings = mod.scan([path])
        self.assertEqual(len(errors), 2)
        self.assertTrue(any("個人家目錄路徑" in e for e in errors))
        self.assertTrue(any("GitHub token" in e for e in errors))
        self.assertEqual(len(warnings), 1)


if __name__ == "__main__":
    unittest.main()
