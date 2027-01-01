"""Exercise real build outputs, with the sample instructions as the fixture."""
from copy import deepcopy
import json
import re
import shutil
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "plugins/boomer-zoomer/skills/refine-ux"
SAMPLES = ROOT / "examples/workshop"


def example(name):
    text = (SKILL / "references" / name).read_text(encoding="utf-8")
    return json.loads(text.split("```json\n")[1].split("```")[0])


class ReviewTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        self.source = self.root / "run.json"
        self.output = self.root / "review.html"
        self.run = example("review.md")
        for name in ("README.md", "before.png", "revision.png", "original.json", "candidate.json", "predictions.jsonl"):
            shutil.copyfile(SAMPLES / name, self.root / name)
        self.original, self.candidate = self.run["versions"]

    def cli(self, script, *args):
        self.source.write_text(json.dumps(self.run), encoding="utf-8")
        return subprocess.run([sys.executable, SKILL / "scripts" / script, self.source, *args],
                              capture_output=True, text=True)

    def build(self, *args):
        result = self.cli("build-review.py", self.output, *args)
        self.assertEqual(result.returncode, 0, result.stderr)
        body = self.output.read_text(encoding="utf-8")
        raw = re.search(r'<script type="application/json" data-run>(.*?)</script>', body, re.S)
        self.assertIsNotNone(raw)
        return body, json.loads(raw.group(1))

    def test_combined_example_and_private_fields(self):
        ledger = example("run-record.md")
        for src, dest in zip(ledger.pop("versions"), self.run["versions"]):
            dest.update(src)
        self.run.update(ledger)
        result = self.cli("validate-run.py")
        self.assertEqual(result.returncode, 0, result.stderr)
        body, data = self.build()
        self.assertTrue(body.startswith("<!doctype html>"))
        v = data["versions"][1]
        self.assertNotIn("team", v)
        self.assertNotIn("tasks", data)
        self.assertNotIn("predictions", data)
        self.assertNotIn("matches", v)
        self.assertNotIn("designer", v)
        self.assertNotIn("inventory", data)
        self.assertNotIn("cards", v)
        self.assertEqual(v["scores"]["visual"], [8, 7])
        self.assertTrue(v["views"]["hold"]["image"].startswith("data:image/png;base64,"))
        self.assertEqual(v["comparisons"]["0"]["hold"][0]["right"], [9, 35, 55, 4])

    def test_missing_and_unmatched_predictions(self):
        self.run = example("run-record.md")
        log = self.run.pop("predictions")
        self.assertEqual(self.cli("validate-run.py").returncode, 0)
        self.assertIn("prediction", self.cli("validate-run.py", "--require-trials").stderr)
        self.run["predictions"] = log
        self.run["versions"][1]["matches"][0]["trials"][0]["prediction"] = "N/A"
        self.assertIn("marked N/A", self.cli("validate-run.py").stderr)

    def test_trials_and_frozen_contracts(self):
        self.run = example("run-record.md")
        self.assertEqual(self.cli("validate-run.py", "--require-trials").returncode, 0)
        pair = self.run["versions"][1]["matches"][0]
        trial = pair["trials"][1]
        for field, value, error in [
            ("actions", 5, "budget"), ("extra", 2, "action counts"), ("first", "unknown", "first"),
            ("prediction", "maybe", "prediction"), ("recovery", "failure", "unaided success"),
            ("unintended", 1, "failure flags"), ("observed", " ", "observation"),
        ]:
            with self.subTest(field=field):
                previous, trial[field] = trial[field], value
                self.assertIn(error, self.cli("validate-run.py").stderr)
                trial[field] = previous
        pair["critical"] = False
        self.assertIn("criticality", self.cli("validate-run.py").stderr)
        pair["critical"] = True
        pair["task"] = "Other"
        self.assertIn("contracted task", self.cli("validate-run.py").stderr)
        del self.run["tasks"]
        self.assertIn("missing task contracts", self.cli("validate-run.py", "--require-trials").stderr)

    def test_entry_required_for_new_records_only(self):
        self.run = example("run-record.md")
        task = self.run["tasks"]["hold"]
        del task["entry"]
        self.assertEqual(self.cli("validate-run.py").returncode, 0)
        self.assertIn("task entry", self.cli("validate-run.py", "--require-trials").stderr)
        task["entry"] = "detour"
        self.assertIn("task entry", self.cli("validate-run.py").stderr)

    def test_task_mix_and_private_probe(self):
        self.run = example("run-record.md")
        task = self.run["tasks"]["hold"]
        for key, value in (("kind", "unknown"), ("kind", "interrupted"), ("probe", " ")):
            previous, task[key] = task[key], value
            self.assertIn(key, self.cli("validate-run.py", "--require-trials").stderr)
            task[key] = previous
        original = self.run["omitted"]
        for invalid in ({}, dict(original, ordinary="Already tested"), dict(original, constrained=" "),
                        dict(original, interruption="typo")):
            self.run["omitted"] = invalid
            self.assertIn("omitted", self.cli("validate-run.py", "--require-trials").stderr)
        task.update(kind="constrained")
        self.run["omitted"] = {"ordinary": "Out of scope", "interrupted": "No resume"}
        self.assertEqual(self.cli("validate-run.py", "--require-trials").returncode, 0)

    def test_all_kinds_and_interaction_gate_precedence(self):
        self.run = example("run-record.md")
        del self.run["omitted"]
        row = self.run["versions"][1]
        for kind, entry in (("constrained", "ordinary"), ("interrupted", "interrupted")):
            self.run["tasks"][kind] = dict(self.run["tasks"]["hold"], kind=kind, entry=entry)
            pair = deepcopy(row["matches"][0])
            for trial in pair["trials"]:
                trial["prediction"] = "unknown"
                if kind == "interrupted":
                    trial["recovery"] = "success"
            row["matches"].append(dict(pair, task=kind))
            row["team"]["b"].extend([kind + "-p", kind + "-c"])
        row["scores"]["task"] = ["3/3", "3/3"]
        self.assertEqual(self.cli("validate-run.py", "--require-trials").returncode, 0)
        for field in ("team", "cards", "scores", "order", "matches", "outcome"):
            del row[field]
        self.run.update(selected=0, recommendation="withheld")
        row["status"] = "held"
        row["checks"]["target"] = "missing"
        self.assertIn("unmatched prediction tester", self.cli("validate-run.py", "--require-trials").stderr)
        del self.run["predictions"]
        self.assertEqual(self.cli("validate-run.py", "--require-trials").returncode, 0)
        row["checks"]["scope"] = "fail"
        self.assertIn("status rejected", self.cli("validate-run.py", "--require-trials").stderr)
        row["status"] = "rejected"
        self.assertEqual(self.cli("validate-run.py", "--require-trials").returncode, 0)

    def test_interaction_checks_cover_each_design(self):
        self.run = example("run-record.md")
        for version in self.run["versions"]:
            for key in ("repeat", "target", "scope"):
                checks = version["checks"]
                del checks[key]
                self.assertIn(key, self.cli("validate-run.py", "--require-trials").stderr)
                self.assertEqual(self.cli("validate-run.py").returncode, 0)
                checks[key] = "unknown"
                self.assertIn(key, self.cli("validate-run.py").stderr)
                checks[key] = "N/A"
        self.assertEqual(self.cli("validate-run.py", "--require-trials").returncode, 0)

    def test_recovery_tracks_each_side_of_a_resumed_task(self):
        self.run = example("run-record.md")
        row = self.run["versions"][1]
        pair = row["matches"][0]
        pair["parent"] = False
        row["scores"]["task"][0] = "0/1"
        before, after = pair["trials"]
        for entry in ("failed", "interrupted", "interrupted-failure"):
            with self.subTest(entry=entry):
                self.run["tasks"]["hold"]["entry"] = entry
                if entry == "interrupted":
                    self.run["tasks"]["hold"]["kind"] = "interrupted"
                    self.run["omitted"]["ordinary"] = self.run["omitted"].pop("interrupted")
                before["recovery"] = after["recovery"] = "N/A"
                self.assertIn("parent recovery", self.cli("validate-run.py").stderr)
                before["recovery"] = "success"
                self.assertIn("must be failure", self.cli("validate-run.py").stderr)
                before["recovery"] = "failure"
                self.assertIn("candidate recovery", self.cli("validate-run.py").stderr)
                after["recovery"] = "success"
                self.assertEqual(self.cli("validate-run.py", "--require-trials").returncode, 0)

    def test_interrupted_task_needs_orientation_even_after_success(self):
        self.run = example("run-record.md")
        row = self.run["versions"][1]
        for trial in row["matches"][0]["trials"]:
            trial["recovery"] = "success"
        original = self.root / "original.json"
        card = json.loads(original.read_text())
        original.write_text(json.dumps(dict(card, K4="N/A")))
        for entry in ("interrupted", "interrupted-failure"):
            self.run["tasks"]["hold"]["entry"] = entry
            self.assertIn("require K4", self.cli("validate-run.py").stderr)
        self.run["tasks"]["hold"]["kind"] = "interrupted"
        self.run["omitted"]["ordinary"] = self.run["omitted"].pop("interrupted")
        original.write_text(json.dumps(dict(card, K4="?")))
        row["scores"]["core"][0] = None
        self.assertIn("requires a hold", self.cli("validate-run.py").stderr)
        row.update(status="held", outcome="incomplete")
        self.run.update(selected=0, recommendation="withheld")
        self.assertEqual(self.cli("validate-run.py", "--require-trials").returncode, 0)

    def test_flags_detect_a_new_failure_even_when_both_stop(self):
        self.run = example("run-record.md")
        row = self.run["versions"][1]
        pair = row["matches"][0]
        pair.update(parent=False, candidate=False)
        pair["trials"][1]["false_completion"] = True
        row.update(outcome="shared", status="held")
        row["scores"]["task"] = ["0/1", "0/1"]
        self.run.update(selected=0, recommendation="withheld")
        self.assertIn("new failure flag", self.cli("validate-run.py").stderr)
        row.update(outcome="regression", status="rejected")
        self.assertEqual(self.cli("validate-run.py", "--require-trials").returncode, 0)

    def test_unresolved_critical_task_on_retained_parent(self):
        self.run = example("run-record.md")
        row = self.run["versions"][1]
        row.update(status="rejected")
        row["scores"].update(task=["0/1", "1/1"], choice="parent")
        row["matches"][0]["parent"] = False
        self.run["selected"] = 0
        self.assertIn("retained critical failure", self.cli("validate-run.py").stderr)
        self.run["recommendation"] = "withheld"
        self.assertEqual(self.cli("validate-run.py").returncode, 0)

    def test_critical_flags_and_unscored_contracts(self):
        self.run = example("run-record.md")
        pair = self.run["versions"][1]["matches"][0]
        pair["critical"] = self.run["tasks"]["hold"]["critical"] = False
        pair["trials"][0]["unintended"] = True
        self.assertIn("require a critical task", self.cli("validate-run.py").stderr)
        self.run["versions"][1] = dict(id=1, parent=0, status="verification", reason="Recheck.")
        self.run["selected"] = 0
        self.run["tasks"]["hold"] = None
        self.assertIn("invalid task contract", self.cli("validate-run.py").stderr)

    def test_live_is_opt_in_and_cannot_break_out_of_data_block(self):
        html = "<script>let x='local preview'</script>"
        (self.root / "mock.html").write_text(html)
        self.candidate["live"] = "mock.html"
        self.run["title"] = "</script><h1>test</h1>"
        body, data = self.build("--fragment")
        self.assertNotIn("local preview", body)
        self.assertNotIn("<h1>test", body)
        self.assertEqual(data["title"], self.run["title"])
        self.assertNotIn("<!doctype", body)
        self.output.unlink()
        body, data = self.build("--live")
        self.assertNotIn(html, body)
        self.assertTrue(data["versions"][1]["live"].endswith(html))

    def test_withheld_and_missing_evidence(self):
        self.run.update(recommendation="withheld", final={"result": "shared", "reason": "Recovery failed."})
        self.run["screens"].append({"id": "back", "title": "Return"})
        self.candidate["scores"]["visual"][0] = None
        _, data = self.build()
        self.assertIn("Recovery failed.", data["warning"])
        self.assertNotIn("back", data["versions"][1]["views"])
        self.assertIsNone(data["versions"][1]["scores"]["visual"][0])

    def test_invalid_rectangles_and_unknown_references(self):
        note = self.candidate["comparisons"]["0"]["hold"][0]
        for bad in ([22, 25, 0, 10], [90, 0, 15, 2], [1, 2, -5, 3], [1, 2, 3]):
            note["right"] = bad
            self.assertIn("within", self.cli("build-review.py", self.output).stderr)
        del note["right"]
        self.candidate["parent"] = 2
        self.assertIn("unknown parent", self.cli("build-review.py", self.output).stderr)
        self.candidate["parent"] = 0
        self.candidate["status"] = "rejected"
        self.assertIn("selected", self.cli("build-review.py", self.output).stderr)

    def test_protect_run_files(self):
        self.original["views"]["hold"]["image"] = "../outside.png"
        self.assertIn("outside", self.cli("build-review.py", self.output).stderr)
        self.original["views"]["hold"]["image"] = "before.png"
        self.output.write_text("keep")
        self.assertNotEqual(self.cli("build-review.py", self.output).returncode, 0)
        self.assertEqual(self.output.read_text(), "keep")

    def test_unplayable_rejection_surfaces_reason(self):
        self.run["versions"].insert(1, {"id": 1, "parent": 0, "status": "held",
                                       "playable": False, "reason": "Could not render."})
        self.candidate["id"] = self.run["selected"] = 2
        _, data = self.build()
        self.assertEqual([v["id"] for v in data["versions"]], [0, 2])
        self.assertIn("Iteration 1 unavailable. Could not render.", data["warning"])

    def test_skips_verification_without_renumbering_or_reparenting(self):
        self.run["versions"].insert(1, {"id": 1, "parent": 0, "status": "verification",
                                       "reason": "Check recovery"})
        self.candidate["id"] = self.run["selected"] = 2
        _, data = self.build()
        self.assertEqual([v["id"] for v in data["versions"]], [0, 2])
        self.assertEqual(data["versions"][1]["parent"], 0)
