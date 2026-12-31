"""Exercise the decision gates without opening a mockup or mutating fixtures."""

from copy import deepcopy
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "plugins/boomer-zoomer/skills/refine-ux/scripts/validate-run.py"
BASE = {f"{letter}{n}": 1 for letter in "SCFKUTD" for n in range(1, 5)}


def attempt(i, parent):
    return {
        "id": i, "parent": parent, "status": "accepted", "reason": "Clearer scope.",
        "designer": f"d{i}", "checks": dict.fromkeys(("product", "behavior", "theme"), "pass"),
        "team": {"a": f"a{i}", "b": [f"x{i}", f"y{i}"], "c": f"c{i}"},
        "order": {"a": "candidate" if i % 2 else "parent", "c": "parent" if i % 2 else "candidate"},
        "cards": ["before.json", "after.json"], "outcome": "clear",
        "scores": {"core": [50, 52.08], "visual": [4, 4], "max": 8,
                   "task": ["1/1", "1/1"], "choice": "candidate"}
    }


class RunTests(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.directory = Path(temp.name)
        (self.directory / "inventory.md").write_text("Existing actions reviewed.", encoding="utf-8")
        self.write("baseline.json", BASE)
        self.write("before.json", BASE)
        self.write("after.json", dict(BASE, F1=2))
        self.v = attempt(1, 0)
        self.run_data = {
            "inventory": "inventory.md", "selected": 1, "attempts": 1, "recommendation": "ready",
            "versions": [
                {"id": 0, "parent": None, "status": "original", "card": "baseline.json",
                 "team": {"a": "a0", "b": ["b0"]}},
                self.v,
            ],
            "final": {"result": "pass", "reason": "Recovery verified.",
                      "team": {"a": "af", "b": ["xf", "yf"], "c": "cf"}},
        }

    def write(self, file, data):
        path = self.directory / file
        path.write_text(json.dumps(data), encoding="utf-8")
        return path

    def check(self, error=None):
        path = self.write("run.json", self.run_data)
        result = subprocess.run([sys.executable, SCRIPT, path], capture_output=True, text=True)
        if error:
            self.assertNotEqual(result.returncode, 0)
            self.assertIn(error, result.stderr)
            self.assertNotIn("Traceback", result.stderr)
        else:
            self.assertEqual(result.returncode, 0, result.stderr)
            return json.loads(result.stdout)

    def retain_original(self, status):
        self.v["status"] = status
        self.run_data.update(selected=0, recommendation="withheld",
                             final={"result": "unavailable", "reason": "No reserve."})

    def test_unresolved_interaction_only_blocks_selected_design(self):
        original = self.run_data["versions"][0]
        original["checks"] = {"scope": "risk"}
        self.check()
        self.v["status"] = "rejected"
        self.run_data["selected"] = 0
        for state in ("risk", "fail", "missing"):
            original["checks"]["scope"] = state
            self.check("unresolved interaction risk")
        original["checks"]["scope"] = "pass"
        self.v["checks"]["scope"] = "risk"
        self.check()

    def test_order_excludes_unscored_attempts(self):
        self.run_data["versions"][1:] = [dict(id=1, parent=0, status="verification", reason="Check"), attempt(2, 0)]
        self.run_data.update(attempts=2, selected=2)
        self.assertEqual(self.check()["presentation_order"], [dict(id=2, a="parent", c="candidate")])

    def test_valid_decisions_and_files(self):
        self.assertEqual(self.check()["agent_ids"], 11)
        self.v["scores"]["core"][1] = 100
        self.check("scores.core")
        self.v["scores"]["core"][1] = 52.08
        self.v["scores"]["visual"][1] = 8
        self.check("scores.visual")
        self.run_data["inventory"] = "../unknown"
        self.check("evidence file")

    def test_fresh_agents_and_order(self):
        self.v["team"]["b"] = ["x1", "b0"]
        self.check("reused agent")
        self.v["team"]["b"] = ["x1"]
        self.check("unmatched")
        self.v["team"]["b"] = ["x1", "y1"]
        self.run_data["final"]["team"]["a"] = "x1"
        self.check("reused agent")

    def test_reject_loss_of_workflow_or_theme_or_product_fit(self):
        for gate in ("behavior", "theme", "product"):
            with self.subTest(gate=gate):
                self.v["checks"][gate] = "fail"
                self.check("status rejected")
                self.v["checks"][gate] = "pass"
        self.v["checks"]["theme"] = "missing"
        self.check("status held")
        self.retain_original("held")
        self.check("skip UX")
        for field in ("team", "cards", "scores", "outcome", "order"):
            del self.v[field]
        self.check()
        self.v["checks"]["theme"] = "fail"
        self.retain_original("rejected")
        self.check()

    def test_unknowns_and_visual_only(self):
        self.write("after.json", dict(BASE, F1=2, D2="?"))
        self.v["scores"]["visual"][1] = None
        self.check()
        self.write("after.json", dict(BASE, F1="?", D2="?"))
        self.v["scores"]["core"][1] = None
        self.check("incomplete core")
        self.write("after.json", dict(BASE, D2=2))
        self.v["scores"].update(visual=[4, 5], core=[50, 50])
        self.check("core gain")
        self.retain_original("variant")
        self.check()

    def test_decline_despite_total_gain_or_tie(self):
        self.v["scores"]["choice"] = "tie"
        self.check("blind vote")
        self.v["scores"]["choice"] = "candidate"
        self.write("after.json", dict(BASE, F1=2, K3=2, U4=0))
        self.check("no core declines")

    def test_exclusions_remain_frozen_across_pairs(self):
        del self.run_data["versions"][0]["card"]
        self.check("missing baseline card")
        self.run_data["versions"][0]["card"] = "baseline.json"
        two = attempt(2, 1)
        self.run_data["versions"].append(two)
        self.run_data.update(selected=2, attempts=2)
        self.write("a.json", dict(BASE, D2="N/A"))
        self.write("b.json", dict(BASE, D2="N/A", F1=2))
        two["cards"] = ["a.json", "b.json"]
        two["scores"].update(visual=[3, 3], max=6)
        self.check("N/A must match")

    def test_matched_tasks_detect_swapped_successes(self):
        self.v["team"]["b"].extend(["x2", "y2"])
        self.v["scores"]["task"] = ["1/2", "1/2"]
        self.check("matches")
        self.v["matches"] = [
            dict(task="Edit", parent=True, candidate=False, critical=True),
            dict(task="Retry", parent=False, candidate=True, critical=False)]
        self.check("behavioral regression")
        self.v["matches"][1]["candidate"] = False
        self.check("totals disagree")
        self.v["scores"]["task"][1] = "0/2"
        self.v["outcome"] = "regression"
        self.retain_original("rejected")
        self.check()

    def test_behavioral_failures_outweigh_scores(self):
        self.v["scores"]["task"][1] = "0/1"
        self.check("behavioral regression")
        self.v["scores"]["task"][0] = "0/1"
        self.check("matches")
        self.v["matches"] = [dict(task="Retry", parent=False, candidate=False, critical=True)]
        self.check("shared critical")
        self.v["outcome"] = "regression"
        self.check("behavioral regression")
        self.v["outcome"] = "shared"
        self.check("unresolved shared")
        self.run_data["final"]["resolved"] = True
        self.check("recovery evidence")
        self.add_recovery("Retry", "fresh")
        self.assertEqual(self.check()["agent_ids"], 12)
        self.run_data["final"]["result"] = "shared"
        self.check("withhold")
        self.run_data["recommendation"] = "withheld"
        self.check()

    def add_recovery(self, task, tester):
        row = dict(task=task, version=self.run_data["selected"], tester=tester, evidence=tester + ".json")
        final = self.run_data["final"]
        final["resolved"] = True
        final.setdefault("recoveries", []).append(row)
        self.write(row["evidence"], dict(task=task, tester=tester, version=row["version"],
                                         unaided=True, protected=True, observed="Original draft restored."))
        return row

    def test_recovery_requires_specific_independent_proof(self):
        self.v["outcome"] = "shared"
        row = self.add_recovery("Retry", "fresh")
        self.check("task ID")
        self.v["matches"] = [dict(task="Retry", parent=False, candidate=False, critical=True)]
        self.v["scores"]["task"] = ["0/1", "0/1"]
        for changes, error in (
            (dict(task="Details"), "unknown or duplicate"),
            (dict(version=0), "selected version"),
            (dict(tester="x1"), "reused agent"),
            (dict(tester="xf"), "reused agent"),
            (dict(evidence="../elsewhere.json"), "evidence file"),
        ):
            self.run_data["final"]["recoveries"] = [dict(row, **changes)]
            self.check(error)
        self.run_data["final"]["recoveries"] = [row]
        name = row["evidence"]
        path = self.directory / name
        receipt = json.loads(path.read_text())
        for changes in (dict(task="Other"), dict(tester="another"), dict(version=True)):
            self.write(name, dict(receipt, **changes))
            self.check("receipt must match")
        for changes in (dict(observed=" "), dict(protected=False), dict(unaided=1)):
            self.write(name, dict(receipt, **changes))
            self.check("verified recovery")
        path.write_text('{"task":"Retry","task":"Other"}')
        self.check("duplicate key")
        path.write_text("")
        self.check("empty")
        path.write_text("garbage")
        self.check("Expecting value")

    def test_shared_failures_accumulate_even_alongside_a_regression(self):
        self.v["outcome"] = "shared"
        self.v["matches"] = [dict(task="Restore", parent=False, candidate=False, critical=True)]
        self.v["scores"]["task"] = ["0/1", "0/1"]
        two = attempt(2, 1)
        two.update(status="rejected", outcome="regression", matches=[
            dict(task="Edit", parent=True, candidate=False, critical=True),
            dict(task="Retry", parent=False, candidate=False, critical=True)])
        two["team"]["b"].extend(["u", "v"])
        two["scores"]["task"] = ["1/2", "0/2"]
        self.run_data["versions"].append(two)
        self.run_data["attempts"] = 2
        first = self.add_recovery("Restore", "new1")
        self.check("missing recovery evidence")
        second = self.add_recovery("Retry", "new2")
        self.check()
        second["evidence"] = "./" + first["evidence"]
        self.check("reused recovery evidence")
        second["task"] = first["task"]
        self.check("duplicate recovery task")

    def test_perfect_candidate_cannot_mask_a_shared_critical_failure(self):
        self.write("after.json", dict.fromkeys(BASE, 2))
        self.v["scores"].update(core=[50, 100], visual=[4, 8], task=["0/1", "0/1"])
        self.v.update(outcome="shared", matches=[
            dict(task="Recover the original record", parent=False, candidate=False, critical=True)
        ])
        self.run_data["final"]["reason"] = "Other tasks passed."
        self.check("unresolved shared")
        self.run_data["recommendation"] = "withheld"
        self.check()

    def test_holdout_failure_and_partial_records(self):
        self.run_data["final"]["result"] = "failed"
        self.check("withhold")
        self.run_data.update(recommendation="withheld", attempts=3,
                             final={"result": "incomplete", "reason": "Review unavailable."})
        self.v.update(status="held", outcome="incomplete", team={"a": "a1"})
        del self.v["scores"]
        self.run_data["selected"] = 0
        self.check()
        self.run_data["recommendation"] = "ready"
        self.check("withhold")

    def test_true_parent_after_rejection_and_skipped_rounds(self):
        two, three = attempt(2, 1), attempt(3, 1)
        two["status"] = "rejected"
        two["scores"]["choice"] = "parent"
        self.run_data["versions"].extend([two, three, {
            "id": 4, "parent": 3, "status": "verification", "reason": "Repeat recovery."
        }])
        self.check("attempts")
        self.run_data.update(selected=3, attempts=4)
        self.check()
        three["parent"] = 2
        self.check("expected parent 1")
        three["parent"] = 1
        two["order"] = deepcopy(self.v["order"])
        self.check("unbalanced")
        two["order"] = attempt(2, 1)["order"]
        self.run_data["selected"] = 2
        self.check("expected selected 3")
        self.v["id"] = 2
        self.check("contiguous")
