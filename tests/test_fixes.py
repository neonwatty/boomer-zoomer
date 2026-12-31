"""Only a replayed, independently confirmed fix can advance on an exact core tie."""

import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest


SCRIPT = Path(__file__).resolve().parents[1] / "plugins/boomer-zoomer/skills/refine-ux/scripts/validate-run.py"
CARD = {f"{letter}{n}": 1 for letter in "SCFKUTD" for n in range(1, 5)}


class FixTests(unittest.TestCase):
    def setUp(self):
        directory = TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        (self.root / "inventory.md").write_text("Create and cancel requests.", encoding="utf-8")
        self.write("before.json", CARD)
        self.write("after.json", CARD)
        self.receipt = dict(parent=0, candidate=1, check="repeat", verifier="independent",
                            input="Double click Submit, 180 ms apart.", before="Two requests created.",
                            after="One request created.", deliberate="A new request can still be submitted.",
                            confirmed=True)
        self.write("fix.json", self.receipt)
        self.original = dict(id=0, parent=None, status="original", card="before.json",
                             checks=dict(repeat="risk", target="pass", scope="pass"),
                             team=dict(a="a0", b=["b0"]))
        trial = dict(first="progress", prediction="correct", actions=2, extra=0, recovery="N/A",
                     false_completion=False, unintended=False, observed="One request added.")
        self.candidate = {
            "id": 1, "parent": 0, "status": "accepted", "reason": "No double submission.",
            "checks": dict.fromkeys(("product", "behavior", "theme", "repeat", "target", "scope"), "pass"),
            "designer": "designer", "team": {"a": "a", "b": ["x", "y"], "c": "c"},
            "order": {"a": "candidate", "c": "parent"}, "outcome": "clear",
            "cards": ["before.json", "after.json"],
            "scores": {"core": [50, 50], "visual": [4, 4], "max": 8, "task": ["1/1", "1/1"],
                       "choice": "candidate"},
            "matches": [dict(task="create", parent=True, candidate=True, critical=True,
                             trials=[trial, trial.copy()])],
            "fix": dict(check="repeat", verifier="independent", evidence="fix.json"),
        }
        self.run_data = {
            "inventory": "inventory.md", "versions": [self.original, self.candidate],
            "selected": 1, "attempts": 1, "recommendation": "ready",
            "tasks": {"create": dict(start="No requests", goal="Ask for one copy",
                                     success="One request on reload", protect="No other writes",
                                     required="Confirm", predict="Before submit", critical=True,
                                     kind="ordinary", entry="ordinary", budget=5,
                                     probe="Is the request pending? Inspect the queue.")},
            "omitted": {"constrained": "Single item only.", "interrupted": "No saved work."},
            "final": {"result": "pass", "reason": "Cancellation verified.",
                      "team": {"a": "af", "b": ["xf", "yf"], "c": "cf"}},
        }

    def write(self, name, data):
        path = self.root / name
        path.write_text(json.dumps(data), encoding="utf-8")
        return path

    def check(self, error=None):
        # A fix also requires the full trial record when the CLI flag is absent.
        path = self.write("run.json", self.run_data)
        result = subprocess.run([sys.executable, "-B", SCRIPT, path], capture_output=True, text=True)
        self.assertEqual(result.returncode, 2 if error else 0, result.stderr)
        if error:
            self.assertIn(error, result.stderr)
        else:
            self.assertEqual(json.loads(result.stdout)["agent_ids"], 12)

    def test_verified_tie_and_other_inherited_risk(self):
        self.check()
        self.candidate["checks"]["scope"] = "risk"
        self.check("new risk")
        self.original["checks"]["scope"] = "risk"
        self.check("withhold recommendation")
        self.run_data["recommendation"] = "withheld"
        self.check()

    def test_compare_with_actual_parent_after_skipped_round(self):
        self.run_data["versions"].insert(1, dict(id=1, parent=0, status="verification", reason="Recheck."))
        self.run_data.update(attempts=2, selected=2)
        self.candidate["id"] = 2
        self.write("fix.json", dict(self.receipt, parent=1, candidate=2))
        self.check("receipt must match")
        self.write("fix.json", dict(self.receipt, candidate=2))
        self.check()

    def test_no_exception_for_ordinary_gain_or_tradeoff(self):
        self.write("after.json", dict(CARD, K3=2))
        self.candidate["scores"]["core"][1] = 52.08
        self.check("exact core tie")
        self.write("after.json", dict(CARD, K3=2, U3=0))
        self.candidate["scores"]["core"][1] = 50
        self.check("no core declines")

    def test_only_an_accepted_tie_can_use_fix(self):
        self.candidate["status"] = "held"
        self.check("only applies")
        self.candidate["status"] = "accepted"
        del self.candidate["fix"]
        self.check("core gain")

    def test_regular_gates_apply(self):
        self.candidate["scores"]["choice"] = "tie"
        self.check("blind vote")
        self.candidate["scores"]["choice"] = "candidate"
        self.candidate["outcome"] = "shared"
        self.check("clear outcome")
        self.candidate["outcome"] = "clear"
        self.candidate["checks"]["behavior"] = "fail"
        self.check("status rejected")
        self.candidate["checks"]["behavior"] = "pass"
        self.candidate["scores"]["task"][1] = "0/1"
        self.candidate["matches"][0]["candidate"] = False
        self.check("behavioral regression")

    def test_legacy_cli_cannot_skip_contracts_or_observations(self):
        del self.candidate["matches"][0]["trials"]
        self.check("two trials")
        del self.run_data["tasks"]
        self.check("task contracts")

    def test_fix_requires_same_parent_risk_and_candidate_pass(self):
        self.candidate["checks"]["repeat"] = "N/A"
        self.check("same check")
        self.candidate["checks"]["repeat"] = "pass"
        self.candidate["fix"]["check"] = "target"
        self.check("same check")
        self.candidate["fix"]["check"] = "behavior"
        self.check("invalid fix check")

    def test_distinct_verifier_and_internal_path(self):
        self.candidate["fix"]["verifier"] = "y"
        self.check("reused agent")
        self.candidate["fix"]["verifier"] = "independent"
        self.run_data["final"]["team"]["c"] = "independent"
        self.check("reused agent")
        self.candidate["fix"]["evidence"] = "../elsewhere"
        self.check("evidence file")

    def test_matching_receipt(self):
        for changes in (dict(parent=1), dict(parent=False), dict(candidate=2), dict(candidate=True),
                        dict(check="scope"), dict(verifier="other")):
            with self.subTest(changes=changes):
                self.write("fix.json", dict(self.receipt, **changes))
                self.check("receipt must match")
        for changes in (dict(confirmed=1), dict(before=""), dict(input=" "), dict(deliberate=False),
                        dict(after=self.receipt["before"])):
            with self.subTest(changes=changes):
                self.write("fix.json", dict(self.receipt, **changes))
                self.check("verified fix observations")
