"""Check the shortlist on the opening pair of the offline viewer."""
import json
from pathlib import Path
import re
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest


ROOT = Path(__file__).resolve().parents[1]
BUILDER = ROOT / "plugins/boomer-zoomer/skills/refine-ux/scripts/build-review.py"


class KeyChangesTests(unittest.TestCase):
    def setUp(self):
        screens = ["start", "check", "review", "finish"]
        views = {key: {"image": "capture.png"} for key in screens}
        note = {"title": "Check terms", "before": "Hidden", "after": "Visible", "why": "Verify scope"}
        self.notes = {key: [note] for key in screens}
        self.run = {
            "title": "Agreement", "selected": 1, "key_changes": ["review", "check"],
            "screens": [{"id": key, "title": key.title()} for key in screens],
            "versions": [
                dict(id=0, parent=None, status="original", summary="Start", views=views.copy()),
                dict(id=1, parent=0, status="accepted", summary="Show terms", views=views,
                     comparisons={"0": self.notes}),
            ],
        }

    def build(self, error=None):
        with TemporaryDirectory() as folder:
            path = Path(folder)
            (path / "capture.png").write_bytes(b"capture")
            (path / "run.json").write_text(json.dumps(self.run))
            result = subprocess.run([sys.executable, BUILDER, "run.json", "review.html"],
                                    cwd=path, capture_output=True, text=True)
            if error:
                self.assertNotEqual(result.returncode, 0)
                self.assertIn(error, result.stderr)
                return
            self.assertEqual(result.returncode, 0, result.stderr)
            html = (path / "review.html").read_text()
            return json.loads(re.search(r'data-run>(.*?)</script>', html).group(1))

    def test_order_and_shared_blocker(self):
        self.run.update(recommendation="withheld", final={"reason": "Terms expire."}, blocker="check")
        self.notes["check"] = []
        payload = self.build()
        self.assertEqual(payload["key_changes"], ["review", "check"])
        self.assertEqual(payload["screens"], self.run["screens"])
        self.assertEqual(payload["blocker"], "check")
        self.assertIn("Terms expire.", payload["warning"])

    def test_invalid_shortlists_and_blockers(self):
        for keys in (None, [], "start", ["start", "start"], [{}], ["gone"], list(self.notes)):
            with self.subTest(keys=keys):
                self.run["key_changes"] = keys
                self.build("key_changes")
        self.run.update(key_changes=["start"], blocker="start")
        self.build("blocker")
        self.run.update(warning="Check", blocker="finish")
        self.build("blocker")
        del self.run["key_changes"]
        self.build("key_changes")

    def test_matched_opening_views_and_notes(self):
        self.run["selected"] = 0
        self.run["versions"][1]["status"] = "rejected"
        self.build()
        self.notes["check"] = []
        self.build("comparison notes")
        self.run["versions"][0]["views"].pop("check")
        self.build("matched opening")

    def test_legacy(self):
        del self.run["key_changes"]
        self.assertNotIn("key_changes", self.build())
