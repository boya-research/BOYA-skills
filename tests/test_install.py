import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]


def make_source(root: Path) -> Path:
    src = root / "src"
    (src / "skills" / "alpha").mkdir(parents=True)
    (src / "skills" / "alpha" / "SKILL.md").write_text("v1", encoding="utf-8")
    (src / "skills" / "alpha" / "extra.md").write_text("extra", encoding="utf-8")
    (src / "knowledge").mkdir()
    (src / "knowledge" / "k.md").write_text("k1", encoding="utf-8")
    (src / "templates").mkdir()
    (src / "scripts").mkdir()
    (src / "scripts" / "check-skills.py").write_text('OLD_SKILLS = {\n    "old-one",\n}\n', encoding="utf-8")
    return src


def install(src, target, dry=False):
    args = [sys.executable, str(REPO / "scripts/install.py"), "--source", str(src), "--target", str(target)]
    if dry:
        args.append("--dry-run")
    out = subprocess.run(args, capture_output=True, text=True, check=True)
    return json.loads(out.stdout)


class InstallTests(unittest.TestCase):
    def test_install_update_conflict_retire(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            src = make_source(root)
            target = root / "home" / "skills"
            (target / "old-one").mkdir(parents=True)
            report = install(src, target, dry=True)
            self.assertFalse((target / "alpha").exists())
            self.assertEqual(report["legacy_dirs"], ["old-one"])
            report = install(src, target)
            self.assertEqual(report["summary"]["write"], 3)
            self.assertEqual((root / "home" / "knowledge" / "k.md").read_text(), "k1")
            # 使用者改了 SKILL.md；新版改了 SKILL.md 與 knowledge，刪了 extra.md
            (target / "alpha" / "SKILL.md").write_text("mine", encoding="utf-8")
            (src / "skills" / "alpha" / "SKILL.md").write_text("v2", encoding="utf-8")
            (src / "knowledge" / "k.md").write_text("k2", encoding="utf-8")
            (src / "skills" / "alpha" / "extra.md").unlink()
            report = install(src, target)
            self.assertEqual(report["conflict"], ["skills/alpha/SKILL.md"])
            self.assertEqual((target / "alpha" / "SKILL.md").read_text(), "mine")
            self.assertEqual((target / "alpha" / "SKILL.md.boya-new").read_text(), "v2")
            self.assertEqual((root / "home" / "knowledge" / "k.md").read_text(), "k2")
            self.assertEqual(report["remove"], ["skills/alpha/extra.md"])
            self.assertFalse((target / "alpha" / "extra.md").exists())
            self.assertTrue((target / "old-one").is_dir())


if __name__ == "__main__":
    unittest.main()
