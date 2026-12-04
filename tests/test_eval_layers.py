import importlib.util
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]


def load(name, file):
    spec = importlib.util.spec_from_file_location(name, REPO / "scripts" / file)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class EvalLayerTests(unittest.TestCase):
    def test_first_skill(self):
        quiz = load("routing", "run-routing-quiz.py")
        skills = ["research-code", "research-design", "boya"]
        self.assertEqual(quiz.first_skill("research-design, not research-code", skills), "research-design")
        self.assertIsNone(quiz.first_skill("no idea", skills))

    def test_judge_prompt_and_parse(self):
        judge = load("judge", "judge-eval-results.py")
        prompt = judge.judge_prompt("req", "out", ["do A"], ["do B"])
        self.assertIn('"id": "M1"', prompt)
        self.assertIn('"id": "N1"', prompt)
        self.assertEqual(judge.parse_verdicts('x {"verdicts": [{"id": "M1", "pass": true}]} y'), [{"id": "M1", "pass": True}])
        self.assertIsNone(judge.parse_verdicts("not json"))


if __name__ == "__main__":
    unittest.main()
