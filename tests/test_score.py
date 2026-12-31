"""Exercise the shipped scorecard CLI with temporary JSON files."""

import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest


ROOT = Path(__file__).resolve().parents[1]
SCORER = ROOT / "plugins/boomer-zoomer/skills/refine-ux/scripts/score.py"
BASE = {f"{letter}{n}": 1 for letter in "SCFKUTD" for n in range(1, 5)}


class ScoreTests(unittest.TestCase):
    def score(self, *cards, error=None):
        with TemporaryDirectory() as directory:
            paths = []
            for i, card in enumerate(cards):
                path = Path(directory) / f"{i}.json"
                payload = card if isinstance(card, str) else json.dumps(card)
                path.write_text(payload, encoding="utf-8")
                paths.append(path)
            result = subprocess.run(
                [sys.executable, SCORER, *paths], capture_output=True, text=True
            )
        if error:
            self.assertNotEqual(result.returncode, 0)
            self.assertIn(error, result.stderr)
            return
        self.assertEqual(result.returncode, 0, result.stderr)
        return json.loads(result.stdout)

    def test_craft_does_not_change_core(self):
        pair = self.score(BASE, dict(BASE, D1=2, D2=2, D3=2, D4=2))
        for version, points in (("incumbent", 4), ("candidate", 8)):
            self.assertEqual(pair[version]["core_percent"], 50)
            self.assertEqual(pair[version]["delight"], {"earned": points, "possible": 8})

    def test_incomplete_scores_remain_separate(self):
        craft = self.score(dict(BASE, D4="?"))["incumbent"]
        self.assertEqual(craft["core_percent"], 50)
        self.assertIsNone(craft["delight"]["earned"])
        core = self.score(dict(BASE, C3="?"))["incumbent"]
        self.assertIsNone(core["core_percent"])
        self.assertEqual(core["missing_evidence"], ["C3"])
        self.assertEqual(core["delight"]["earned"], 4)

    def test_equal_weight_for_applicable_principles(self):
        card = dict.fromkeys(BASE, "N/A")
        card.update(S1=2, C1=0, C2=0, C3=0, C4=0)
        result = self.score(card)["incumbent"]
        self.assertEqual(result["core_percent"], 50)
        self.assertEqual(result["principles"]["S"], {"earned": 2, "possible": 2})
        self.assertEqual(result["delight"], {"earned": None, "possible": 0})

    def test_changes_keep_unknowns_out_of_gains_and_declines(self):
        before = dict(BASE, S1="N/A", T4="?")
        after = dict(before, C2=2, D2=0, T4=2)
        changes = self.score(before, after)["changes"]
        self.assertEqual(changes["core"], {"gains": {"C2": [1, 2]}, "declines": {}})
        self.assertEqual(changes["delight"], {"gains": {}, "declines": {"D2": [1, 0]}})
        self.assertEqual(changes["unresolved"], ["T4"])

    def test_rejects_mismatched_exclusions(self):
        for key in ("F2", "D1"):
            with self.subTest(key=key):
                self.score(BASE, {**BASE, key: "N/A"}, error="N/A must match")

    def test_rejects_bad_cards(self):
        self.score([], error="flat JSON object")
        self.score({}, error="missing")
        self.score(dict(BASE, X1=2), error="unexpected")
        self.score('{"S1": 0, "S1": 2}', error="duplicate criterion")
        for value in (True, 1.0, -1, 3, "1", None):
            with self.subTest(value=value):
                self.score(dict(BASE, U1=value), error="U1 must be")
