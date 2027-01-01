"""Check blind choice packaging and selection against real local files."""

import base64
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest


ROOT = Path(__file__).resolve().parents[1]
BUILDER = ROOT / "plugins/boomer-zoomer/skills/refine-ux/scripts/build-choices.py"
CARD = {f"{letter}{n}": 1 for letter in "SCFKUTD" for n in range(1, 5)}


class ChoiceTests(unittest.TestCase):
    def setUp(self):
        folder = TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name) / "run"
        self.root.mkdir()
        self.source = self.root / "choices.json"
        self.output = self.root / "round"
        self.key = self.output / "key.json"
        self.selection = self.output / "selection.json"
        self.screens = [
            dict(label="Inbox", width=960, height=760),
            dict(label="Details", width=390, height=844),
        ]
        self.entries = []
        self.manifest = dict(task="Open </script><h1>mail</h1>", screens=self.screens,
                             entries=self.entries, notes="private memo")
        (self.root / "checks.md").write_text("private evidence")
        (self.root / "card.json").write_text(json.dumps(CARD))
        for i, status in enumerate(("pass", "risk", "pass", "fail", "missing")):
            views = [f"{i}-{j}.html" for j in range(2)]
            for j, name in enumerate(views):
                (self.root / name).write_text(f"<p>Résumé {i}.{j}</p>", encoding="utf-8")
            self.entries.append(dict(id=f"private-{i}", status=status, views=views,
                                     evidence="checks.md", designer="private author"))
        self.entries[1]["card"] = "card.json"

    def cli(self, *args, valid=True, output=None):
        self.source.write_text(json.dumps(self.manifest))
        result = subprocess.run([sys.executable, BUILDER, self.source, output or self.output, *args],
                                capture_output=True, text=True)
        if valid:
            self.assertEqual(result.returncode, 0, result.stderr)
        else:
            self.assertNotEqual(result.returncode, 0)
            self.assertNotIn("Traceback", result.stderr)

    def pick(self, *args, valid=True):
        ballot = json.loads(self.key.read_text())["ballot"]
        self.cli("--ballot", ballot, "--pick", *args, valid=valid)

    def follow_up(self):
        previous = self.root / "previous.json"
        previous.write_bytes(self.selection.read_bytes())
        self.manifest["from_selection"] = previous.name
        return self.root / "next"

    def test_only_eligible_views_in_key_order_and_no_private_fields(self):
        self.screens[0]["notes"] = "private hint"
        self.screens[1]["storage"] = {"event": "</script><h1>mail</h1>"}
        self.cli()
        page = (self.output / "review.html").read_text(encoding="utf-8")
        for secret in ("private-", "private memo", "private evidence", "private author",
                       "private hint", "checks.md", "card.json", "core_percent", "<h1>mail"):
            self.assertNotIn(secret, page)
        block = re.search(r'<script\b(?=[^>]*type="application/json")[^>]*id="choices"[^>]*>(.*?)</script>', page, re.S)
        self.assertIsNotNone(block)
        key = json.loads(self.key.read_text())
        self.assertRegex(key["ballot"], r"^[0-9a-f]{10}$")
        self.assertEqual(key["baseline"], self.entries[0]["id"])
        self.assertCountEqual([o["id"] for o in key["omitted"]], [e["id"] for e in self.entries[3:]])
        options = key["options"]
        eligible = {row["id"]: row for row in self.entries[:3]}
        self.assertCountEqual([item["id"] for item in options], eligible)
        expected = []
        for item in options:
            entry = eligible[item["id"]]
            self.assertEqual(item["status"], entry["status"])
            if "card" in entry:
                self.assertEqual(item["score"]["core_percent"], 50)
                self.assertEqual(item["score"]["delight"], {"earned": 4, "possible": 8})
            else:
                self.assertIsNone(item["score"])
            expected.append([base64.b64encode((self.root / name).read_bytes()).decode("ascii")
                             for name in entry["views"]])
        del self.screens[0]["notes"]
        self.assertEqual(json.loads(block.group(1)), dict(ballot=key["ballot"],
                         task=self.manifest["task"], screens=self.screens, options=expected))

    def test_number_only_applies_to_its_own_ballot_even_with_identical_inputs(self):
        self.cli()
        key = json.loads(self.key.read_text())
        ballot = key["ballot"]
        other = self.root / "other"
        self.cli("--ballot", ballot, output=other, valid=False)
        self.assertFalse(other.exists())
        self.cli(output=other)
        second = json.loads((other / "key.json").read_text())["ballot"]
        self.assertNotEqual(ballot, second)
        self.cli("--pick", "02", valid=False)
        self.cli("--pick", "02", "--ballot", second, valid=False)
        self.cli("--pick", "02", "--ballot", ballot, output=other, valid=False)
        self.assertFalse(self.selection.exists())
        self.assertFalse((other / "selection.json").exists())
        self.cli("--pick", "02", "--ballot", ballot)
        saved = json.loads(self.selection.read_text())
        self.assertEqual(saved["ballot"], ballot)
        self.assertEqual(saved["picks"], [key["options"][1]["id"]])

    def test_follow_up_requires_the_chosen_views_in_screen_order(self):
        chosen = self.entries[2]
        self.cli()
        options = json.loads(self.key.read_text())["options"]
        number = next(i for i, entry in enumerate(options, 1) if entry["id"] == chosen["id"])
        self.pick(f"{number:02d}")
        saved = json.loads(self.selection.read_text())
        views = [dict(path=name, sha256=hashlib.sha256((self.root / name).read_bytes()).hexdigest())
                 for name in chosen["views"]]
        self.assertEqual(saved["continuation"], dict(id=chosen["id"], views=views))

        output = self.follow_up()
        self.cli(output=output, valid=False)  # The winner is still present, but not first.
        self.entries.pop(2)
        renamed = ["incumbent-a.html", "incumbent-b.html"]
        for old, new in zip(chosen["views"], renamed):
            (self.root / old).rename(self.root / new)
        self.entries[0]["views"] = renamed[::-1]
        self.cli(output=output, valid=False)
        self.entries[0]["views"] = renamed
        self.cli(output=output)
        key = json.loads((output / "key.json").read_text())
        self.assertEqual(key["baseline"], self.entries[0]["id"])
        saved["why"] = "Changed after the follow-up was built"
        (self.root / "previous.json").write_text(json.dumps(saved))
        self.cli("--ballot", key["ballot"], "--pick", "02", output=output, valid=False)
        self.assertFalse((output / "selection.json").exists())

    def test_selection_uses_original_numbers_and_both_writes_are_exclusive(self):
        self.cli()
        key = self.key.read_bytes()
        self.cli(valid=False)
        self.assertEqual(self.key.read_bytes(), key)
        self.pick("02", "03", "--why", "Easier to scan")
        saved = self.selection.read_bytes()
        self.assertEqual(json.loads(saved)["picks"], [o["id"] for o in json.loads(key)["options"][1:]])
        self.assertEqual(json.loads(saved)["why"], "Easier to scan")
        self.assertIsNone(json.loads(saved)["continuation"])
        self.pick("none", valid=False)
        self.assertEqual(self.selection.read_bytes(), saved)
        self.cli(output=self.follow_up(), valid=False)

    def test_invalid_picks_leave_room_for_an_explicit_none(self):
        self.cli()
        for args in (("00",), ("04",), ("two",), ("01", "01"), ("01", "1"), ("none", "01")):
            with self.subTest(args=args):
                self.pick(*args, valid=False)
                self.assertFalse(self.selection.exists())
        self.pick("none")
        saved = json.loads(self.selection.read_text())
        self.assertEqual(saved["picks"], [])
        self.assertIsNone(saved["continuation"])
        self.cli(output=self.follow_up(), valid=False)

    def test_independent_vote_and_owner_choice_stay_separate(self):
        self.manifest["reviewer"] = {"picks": ["private-3"], "why": "secret reviewer notes"}
        self.cli(valid=False)  # An excluded option is ineligible.
        self.manifest["reviewer"]["picks"] = ["private-1"]
        self.cli()
        self.assertNotIn("secret reviewer notes", (self.output / "review.html").read_text())
        options = json.loads(self.key.read_text())["options"]
        owner = next(i for i, opt in enumerate(options, 1) if opt["id"] == "private-0")
        self.pick(str(owner), "--why", "My choice")
        result = json.loads(self.selection.read_text())
        self.assertEqual(result["reviewer"], self.manifest["reviewer"])
        rows = {row["id"]: row for row in result["comparison"]}
        self.assertTrue(rows["private-0"]["owner"])
        self.assertFalse(rows["private-0"]["reviewer"])
        self.assertIsNone(rows["private-0"]["core_percent"])
        self.assertTrue(rows["private-1"]["reviewer"])
        self.assertFalse(rows["private-1"]["owner"])
        self.assertEqual(rows["private-1"]["core_percent"], 50)
        self.assertEqual(rows["private-1"]["visual"], {"earned": 4, "possible": 8})

    def test_recheck_sources_before_recording_a_pick(self):
        self.cli()
        for name, replacement in (("1-0.html", "<p>Different</p>"), ("checks.md", "Revised"),
                                  ("card.json", json.dumps(dict(CARD, S1=2)))):
            with self.subTest(name=name):
                path = self.root / name
                original = path.read_bytes()
                path.write_text(replacement)
                self.pick("01", valid=False)
                self.assertFalse(self.selection.exists())
                path.write_bytes(original)
        self.manifest["task"] = "Different task"
        self.pick("01", valid=False)
        self.assertFalse(self.selection.exists())

    def test_reject_reordered_key_or_changed_review(self):
        self.cli()
        original = self.key.read_bytes()
        changed = json.loads(original)
        changed["options"].reverse()
        self.key.write_text(json.dumps(changed))
        self.pick("01", valid=False)
        self.assertFalse(self.selection.exists())
        self.key.write_bytes(original)
        page = self.output / "review.html"
        page.write_bytes(page.read_bytes() + b"<div>Added</div>")
        self.pick("01", valid=False)
        self.assertFalse(self.selection.exists())

    def test_reject_inconsistent_scores_and_invalid_storage(self):
        self.screens[0]["storage"] = {"places": 2}
        self.cli(valid=False)
        del self.screens[0]["storage"]
        self.entries[0]["card"] = "baseline.json"
        baseline = self.root / "baseline.json"
        baseline.write_text(json.dumps(dict(CARD, D4="N/A")))
        self.cli(valid=False)
        baseline.write_text(json.dumps(dict(CARD, C1="?")))
        self.cli()
        options = {option["id"]: option for option in json.loads(self.key.read_text())["options"]}
        self.assertIsNone(options["private-0"]["score"]["core_percent"])

    def test_require_eligible_baseline_and_a_distinct_alternative(self):
        self.entries[0]["status"] = "fail"
        self.cli(valid=False)
        self.entries[0]["status"] = "risk"
        self.entries[1]["status"] = self.entries[2]["status"] = "missing"
        self.cli(valid=False)
        self.entries[2]["status"] = "pass"
        for a, b in zip(self.entries[0]["views"], self.entries[2]["views"]):
            (self.root / b).write_bytes((self.root / a).read_bytes())
        self.cli(valid=False)
        (self.root / "2-0.html").write_text("<p>Distinct</p>")
        self.cli()

    def test_require_matching_local_views_and_nonempty_evidence(self):
        outside = self.root.parent / "outside.html"
        outside.write_text("<p>Outside</p>")
        (self.root / "link.html").symlink_to(outside)
        (self.root / "empty.md").write_bytes(b"")
        entry = self.entries[1]
        for changes in (dict(views=["1-0.html"]), dict(views=["../outside.html", "1-1.html"]),
                        dict(views=["link.html", "1-1.html"]), dict(evidence="empty.md"),
                        dict(evidence="../outside.html"), dict(card="checks.md")):
            with self.subTest(changes=changes):
                self.entries[1] = dict(entry, **changes)
                self.cli(valid=False)
                self.assertFalse(self.output.exists())
