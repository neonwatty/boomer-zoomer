"""Exercise real build outputs, with the sample instructions as the fixture."""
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
        for name in ("README.md", "before.png", "revision.png", "original.json", "candidate.json"):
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
        self.assertNotIn("designer", v)
        self.assertNotIn("inventory", data)
        self.assertNotIn("cards", v)
        self.assertEqual(v["scores"]["visual"], [8, 7])
        self.assertTrue(v["views"]["hold"]["image"].startswith("data:image/png;base64,"))
        self.assertEqual(v["comparisons"]["0"]["hold"][0]["right"], [9, 35, 55, 4])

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
        body, data = self.build()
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
