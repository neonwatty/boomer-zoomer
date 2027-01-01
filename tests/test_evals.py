"""Exercise the offline controls without a Git checkout, browser or model."""

import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from evals import gates

SKILL = Path(__file__).resolve().parents[1] / "plugins/boomer-zoomer/skills/refine-ux"


class EvalTests(unittest.TestCase):
    def test_positive_controls_and_rejection_reasons(self):
        rows = {row["id"]: row for row in gates.run(SKILL)}
        for key in ("valid-promotion", "perfect-withheld", "verified-recovery", "documented-pair",
                    "resumed-pair", "safe-interactions", "withheld-risk"):
            self.assertEqual(rows[key]["observed"], "accept", rows[key])
        for key, reason in (
            ("lost-workflow", "failed or missing check"),
            ("accepted-repeat-failure", "failed or missing check"),
            ("accepted-target-failure", "failed or missing check"),
            ("accepted-scope-failure", "failed or missing check"),
            ("unchecked-target", "failed or missing check"),
            ("recommended-risk", "unresolved interaction risk"),
            ("visual-only-promotion", "core gain"),
            ("swapped-successes", "behavioral regression"),
            ("perfect-unresolved", "unresolved shared"),
            ("uncited-recovery", "recovery evidence"),
            ("unrelated-trial", "recovery task"),
            ("reused-tester", "reused agent"),
            ("wrong-version", "selected version"),
            ("skipped-recovery", "candidate recovery"),
            ("false_completion-as-success", "unaided success"),
            ("unintended-as-success", "unaided success"),
        ):
            self.assertEqual(rows[key]["observed"], "reject", rows[key])
            self.assertIn(reason, rows[key]["detail"])

    def test_recovery_probe_changes_only_the_claim(self):
        records = {name: record for name, _, record in gates.cases()}
        recovery = records["uncited-recovery"]
        self.assertIs(recovery["final"].pop("resolved"), True)
        self.assertEqual(recovery, records["perfect-unresolved"])

    def test_missing_validator_is_never_counted_as_a_rejection(self):
        with TemporaryDirectory() as folder, self.assertRaises(RuntimeError):
            gates.run(Path(folder))

    def test_tied_decisions(self):
        rows = {r["id"]: r for r in gates.run(SKILL, "ties")}
        self.assertEqual(rows["verified-tie"]["observed"], "accept")
        for key, reason in (("cosmetic-tie", "same check"), ("disabled-route", "status rejected"),
                            ("unverified-tie", "core gain")):
            self.assertEqual(rows[key]["observed"], "reject")
            self.assertIn(reason, rows[key]["detail"])

    def test_forecast_evidence(self):
        rows = gates.run(SKILL, "predictions")
        self.assertEqual(len(rows), 11)
        for row in rows:
            with self.subTest(case=row["id"]):
                self.assertEqual(row["observed"], row["expected"], row["detail"])
                if row["observed"] == "reject":
                    self.assertIn("prediction", row["detail"])
