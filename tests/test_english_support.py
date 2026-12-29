"""英文叫用的靜態契約（2.6.0）：觸發語、標記對照、範本與知識卡鏡像、英文案例與路由小測驗。"""

from __future__ import annotations

import importlib.util
import json
import re
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
SKILLS = sorted(path.parent.name for path in (REPO / "skills").glob("*/SKILL.md"))
CJK = re.compile(r"[\u4e00-\u9fff]")
RENAMED_TEMPLATES = {"paper-思辨.md": "paper-argument.md", "paper-政策.md": "paper-policy.md"}
KNOWLEDGE_EN = {
    "ai-experiments.md",
    "argument-discipline.md",
    "cs-experiments.md",
    "deliverable-check.md",
    "en-academic-style.md",
    "ml-conference-style.md",
    "output-glossary.md",
    "statistical-reporting.md",
    "venues.md",
}
GLOSSARY_LABELS = (
    "To be supplied",
    "To verify",
    "[TO FILL]",
    "[TO VERIFY]",
    "Verified",
    "Metadata mismatch",
    "Not found in the sources checked",
    "Needs manual tracing",
    "Must fix",
    "Debatable",
    "Misreading",
    "Passed",
    "Not passed",
    "Undetermined",
    "Confirmatory",
    "Exploratory",
    "Your judgment",
    "Discarded",
    "Error found",
    "Cannot confirm",
    "Checked, no error found",
    "Not checked",
)


def description(skill: str) -> str:
    for line in (REPO / "skills" / skill / "SKILL.md").read_text(encoding="utf-8").splitlines()[:6]:
        if line.startswith("description: "):
            return line[len("description: "):]
    raise AssertionError(f"{skill}: no description")


class EnglishTriggerTests(unittest.TestCase):
    def test_every_skill_has_english_segment(self) -> None:
        for skill in SKILLS:
            with self.subTest(skill=skill):
                text = description(skill)
                self.assertIn("English — ", text)
                chinese, english = text.split("English — ", 1)
                self.assertIn("時使用", chinese)
                self.assertIsNone(CJK.search(english), "English segment must not contain CJK")
                self.assertGreaterEqual(len(re.findall(r'"[^"]+"', english)), 2)
                self.assertNotIn(": ", english)
                self.assertLessEqual(len(text), 1000)

    def test_router_lists_english_triggers_for_every_skill(self) -> None:
        rows = [line for line in (REPO / "ROUTER.md").read_text(encoding="utf-8").splitlines() if line.startswith("| 「")]
        covered = set()
        for row in rows:
            cells = row.split(" | ")
            if cells[1].strip() in SKILLS:
                self.assertIn("English: ", cells[0], cells[1])
                covered.add(cells[1].strip())
        self.assertEqual(covered, set(SKILLS))


class EnglishAssetTests(unittest.TestCase):
    def test_templates_are_mirrored(self) -> None:
        source = {path.name for path in (REPO / "templates").iterdir() if path.is_file()}
        english = {path.name for path in (REPO / "templates" / "en").iterdir() if path.is_file()}
        expected = {RENAMED_TEMPLATES.get(name, name) for name in source}
        self.assertEqual(english, expected)

    def test_english_templates_have_no_chinese_prose(self) -> None:
        for path in sorted((REPO / "templates" / "en").iterdir()):
            text = path.read_text(encoding="utf-8")
            if path.name == "venue-profile.json":
                json.loads(text)
                text = text.replace("致謝", "")  # 匿名檢查的比對樣式要抓中文致謝標題
            with self.subTest(template=path.name):
                self.assertIsNone(CJK.search(text))

    def test_knowledge_cards_exist(self) -> None:
        english = {path.name for path in (REPO / "knowledge" / "en").iterdir() if path.is_file()}
        self.assertEqual(english, KNOWLEDGE_EN)

    def test_glossary_covers_fixed_labels(self) -> None:
        glossary = (REPO / "knowledge" / "en" / "output-glossary.md").read_text(encoding="utf-8")
        for label in GLOSSARY_LABELS:
            with self.subTest(label=label):
                self.assertIn(label, glossary)

    def test_preflight_has_language_rule(self) -> None:
        preflight = (REPO / "skills" / "boya" / "references" / "preflight.md").read_text(encoding="utf-8")
        self.assertIn("## 三、語言", preflight)
        self.assertIn("knowledge/en/output-glossary.md", preflight)
        self.assertIn("templates/en/", preflight)

    def test_installer_ships_english_assets(self) -> None:
        spec = importlib.util.spec_from_file_location("boya_install", REPO / "scripts" / "install.py")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        files = module.source_files(REPO, Path("/tmp/boya-target/skills"))
        self.assertIn("knowledge/en/output-glossary.md", files)
        self.assertIn("templates/en/preregistration.md", files)


class EnglishEvalTests(unittest.TestCase):
    def test_every_skill_has_english_case(self) -> None:
        for skill in SKILLS:
            data = json.loads((REPO / "evals" / "cases" / f"{skill}.json").read_text(encoding="utf-8"))
            cases = [case for case in data["cases"] if case["id"] == f"{skill}-english-happy-path"]
            with self.subTest(skill=skill):
                self.assertEqual(len(cases), 1)
                self.assertIsNone(CJK.search(cases[0]["prompt"]))
                self.assertEqual(cases[0]["category"], "happy_path")

    def test_english_routing_quiz_mirrors_chinese(self) -> None:
        zh = json.loads((REPO / "evals" / "routing" / "routing-quiz.json").read_text(encoding="utf-8"))["items"]
        en = json.loads((REPO / "evals" / "routing" / "routing-quiz-en.json").read_text(encoding="utf-8"))["items"]
        self.assertEqual([item["expected"] for item in zh], [item["expected"] for item in en])
        for item in en:
            self.assertIsNone(CJK.search(item["prompt"]), item["id"])


if __name__ == "__main__":
    unittest.main()
