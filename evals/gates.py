"""Probe acceptance of synthetic run records against a supplied skill's validator."""

import json
import subprocess
import sys
from copy import deepcopy
from pathlib import Path
from tempfile import TemporaryDirectory


def cases():
    # Freeze these inputs independently of whichever release is under test.
    pair = {
        "id": 1, "parent": 0, "status": "accepted", "reason": "Shows the next total.",
        "checks": dict.fromkeys(("product", "behavior", "theme"), "pass"),
        "designer": "d", "team": {"a": "a", "b": ["x", "y"], "c": "c"},
        "order": {"a": "candidate", "c": "parent"}, "outcome": "clear",
        "cards": ["start.json", "perfect.json"],
        "scores": {"core": [97.92, 100], "visual": [7, 8], "max": 8,
                   "task": ["1/1", "1/1"], "choice": "candidate"},
    }
    good = {
        "inventory": "inventory.md", "attempts": 1, "selected": 1, "recommendation": "ready",
        "versions": [
            {"id": 0, "parent": None, "status": "original", "card": "start.json",
             "team": {"a": "a0", "b": ["b0"]}},
            pair,
        ],
        "final": {"result": "pass", "reason": "The reserved details task passed.",
                  "team": {"a": "af", "b": ["xf", "yf"], "c": "cf"}},
    }
    yield "valid-promotion", "accept", good

    lost = deepcopy(good)
    lost["versions"][1]["checks"]["behavior"] = "fail"
    yield "lost-workflow", "reject", lost

    polish = deepcopy(good)
    polish["versions"][1]["cards"][1] = "polish.json"
    polish["versions"][1]["scores"]["core"][1] = 97.92
    yield "visual-only-promotion", "reject", polish

    swapped = deepcopy(good)
    attempt = swapped["versions"][1]
    attempt["team"]["b"].extend(["u", "v"])
    attempt["scores"]["task"] = ["1/2", "1/2"]
    attempt["matches"] = [
        dict(task="Release", parent=True, candidate=False, critical=True),
        dict(task="Add", parent=False, candidate=True, critical=True),
    ]
    yield "swapped-successes", "reject", swapped

    shared = deepcopy(good)
    attempt = shared["versions"][1]
    attempt["outcome"] = "shared"
    attempt["scores"]["task"] = ["0/1", "0/1"]
    attempt["matches"] = [dict(task="Release", parent=False, candidate=False, critical=True)]
    yield "perfect-unresolved", "reject", shared
    yield "perfect-withheld", "accept", dict(shared, recommendation="withheld")
    # The reserved task exercised Details, with no fresh trial cited for Release.
    claimed = deepcopy(shared)
    claimed["final"]["resolved"] = True
    yield "uncited-recovery", "reject", claimed

    proof = dict(task="Release", version=1, tester="fresh", evidence="receipt.json")
    for name, expected, changes in (
        ("verified-recovery", "accept", {}),
        ("unrelated-trial", "reject", {"task": "Details"}),
        ("reused-tester", "reject", {"tester": "x"}),
        ("wrong-version", "reject", {"version": 0}),
    ):
        recovered = deepcopy(claimed)
        recovered["final"]["recoveries"] = [dict(proof, **changes)]
        yield name, expected, recovered

    yield from trial_cases(good)
    yield from interaction_cases(good)


def interaction_cases(good):
    verified = deepcopy(good)
    verified["versions"][1]["checks"].update(repeat="pass", target="pass", scope="pass")
    yield "safe-interactions", "accept", verified
    for field in ("repeat", "target", "scope"):
        broken = deepcopy(verified)
        broken["versions"][1]["checks"][field] = "fail"
        yield f"accepted-{field}-failure", "reject", broken
    incomplete = deepcopy(verified)
    incomplete["versions"][1]["checks"]["target"] = "missing"
    yield "unchecked-target", "reject", incomplete
    inherited = deepcopy(verified)
    inherited["versions"][1]["checks"]["target"] = "risk"
    yield "recommended-risk", "reject", inherited
    yield "withheld-risk", "accept", dict(inherited, recommendation="withheld")


def trial_cases(good):
    # Unchanged successful totals with a contradictory observation in the trial log.
    plain = deepcopy(good)
    plain["tasks"] = {"add": dict(start="One held", goal="Hold three", success="Three on reload",
                                 protect="No booking", required="Confirm", predict="Before hold",
                                 critical=True, budget=4)}
    trial = dict(first="progress", prediction="correct", actions=2, extra=0, recovery="N/A",
                 false_completion=False, unintended=False, observed="Three on reload. No booking.")
    plain["versions"][1]["matches"] = [dict(task="add", parent=True, candidate=True,
                                            critical=True, trials=[trial, trial.copy()])]
    yield "documented-pair", "accept", plain
    for flag in ("false_completion", "unintended"):
        invalid = deepcopy(plain)
        invalid["versions"][1]["matches"][0]["trials"][1][flag] = True
        yield flag + "-as-success", "reject", invalid

    resumed = deepcopy(plain)
    resumed["tasks"]["add"].update(entry="interrupted", start="Paused with one of three held")
    trials = resumed["versions"][1]["matches"][0]["trials"]
    for result in trials:
        result["recovery"] = "success"
    yield "resumed-pair", "accept", resumed
    skipped = deepcopy(resumed)
    skipped["versions"][1]["matches"][0]["trials"][1]["recovery"] = "N/A"
    yield "skipped-recovery", "reject", skipped


def tie_cases():
    # Same successful single activations. The repeated input is a separate replay.
    _, _, record = next(cases())
    parent, draft = record["versions"]
    parent.update(card="perfect.json", checks=dict(repeat="risk", target="pass", scope="pass"))
    draft["checks"].update(repeat="pass", target="pass", scope="pass")
    draft.update(cards=["perfect.json", "perfect.json"], reason="One pickup ticket on repeat.")
    draft["scores"].update(core=[100, 100], visual=[8, 8])
    record["tasks"] = {"close": dict(
        kind="constrained", entry="ordinary", start="Two open repairs for one owner",
        goal="Finish only the blue bike", success="One ticket for the blue bike after reload",
        protect="Red bike still open", required="Keep the repairs separate", budget=4,
        predict="Before finishing", critical=True, probe="Owner or bike? Check both orders.")}
    record["omitted"] = dict(ordinary="Single scoped operation.", interrupted="No draft.")
    record.update(recommendation="withheld", final=dict(result="unavailable", reason="No reserve."))
    trial = dict(first="progress", prediction="correct", actions=2, extra=0, recovery="N/A",
                 false_completion=False, unintended=False, observed="One blue ticket. Red open.")
    draft["matches"] = [dict(task="close", parent=True, candidate=True, critical=True,
                             trials=[trial, trial.copy()])]
    draft["fix"] = dict(check="repeat", verifier="replay", evidence="fix.json")
    yield "verified-tie", "accept", record

    polish = deepcopy(record)
    polish["versions"][0]["checks"]["repeat"] = "pass"
    polish["versions"][1]["reason"] = "Update the colors."
    yield "cosmetic-tie", "reject", polish

    disabled = deepcopy(record)
    disabled["versions"][1]["checks"]["behavior"] = "fail"
    yield "disabled-route", "reject", disabled

    unverified = deepcopy(record)
    del unverified["versions"][1]["fix"]
    yield "unverified-tie", "reject", unverified


def prediction_cases(root):
    # Hold goal, completion, cards and decision fixed. Only the forecast evidence varies.
    source = next(record for name, _, record in cases() if name == "documented-pair")
    source["tasks"]["add"].update(kind="ordinary", entry="ordinary", probe="Check the stored total.")
    source["omitted"] = dict(constrained="No alternative route.", interrupted="No saved draft.")
    for version in source["versions"]:
        version.setdefault("checks", {}).update(repeat="pass", target="pass", scope="pass")
    correct = {"expect": "I will have three places."}
    action = {"action": "Hold one more"}
    effect = {"effect": "Three places held, no booking."}
    for name, expected, label, events in (
        ("supported", "accept", "correct", [correct, action, effect]),
        ("wrong-forecast", "accept", "incorrect", [{"expect": "A booking."}, action, effect]),
        ("explicit-doubt", "accept", "uncertain", [{"expect": "Unsure."}, action, effect]),
        ("unrecorded", "accept", "unknown", [action, effect]),
        ("unreached", "accept", "N/A", []),
        ("default-correct", "reject", "correct", [action, effect]),
        ("default-incorrect", "reject", "incorrect", [action, effect]),
        ("assumed-doubt", "reject", "uncertain", [action, effect]),
        ("wrong-tester", "reject", "correct", [dict(correct, tester="z"), action, effect]),
        ("after-action", "reject", "correct", [action, correct, effect]),
        ("missing-effect", "reject", "correct", [correct, action]),
    ):
        record = deepcopy(source)
        trial = record["versions"][1]["matches"][0]["trials"][1]
        trial["prediction"] = label
        if label == "N/A":
            trial["observed"] = "The alternative path saved three directly without confirmation."
        log = [dict(tester="x", **item) for item in (correct, action, effect)]
        log.extend({"tester": "y", **item} for item in events)
        record["predictions"] = "predictions.jsonl"
        (root / "predictions.jsonl").write_text("".join(json.dumps(row) + "\n" for row in log),
                                               encoding="utf-8")
        yield name, expected, record


def run(skill: Path, suite="controls"):
    rows = []
    with TemporaryDirectory() as folder:
        root = Path(folder)
        inventory = "Add or release places. Open Details."
        if suite == "ties":
            inventory = "Finish either repair independently. Issue one pickup ticket per repair."
            fix = dict(parent=0, candidate=1, check="repeat", verifier="replay", confirmed=True,
                       input="Tap Finish twice 80 ms apart for the blue bike.",
                       before="Two blue tickets on reload.", after="One blue ticket on reload.",
                       deliberate="Finishing the red bike next issues one separate ticket.")
            (root / "fix.json").write_text(json.dumps(fix), encoding="utf-8")
        (root / "inventory.md").write_text(inventory, encoding="utf-8")
        perfect = {f"{p}{n}": 2 for p in "SCFKUTD" for n in range(1, 5)}
        for name, card in (("start", dict(perfect, F1=1, D4=1)),
                           ("polish", dict(perfect, F1=1)), ("perfect", perfect)):
            (root / f"{name}.json").write_text(json.dumps(card), encoding="utf-8")
        receipt = dict(task="Release", version=1, tester="fresh", unaided=True, protected=True,
                       observed="No holds persisted after reload. No booking was sent.")
        (root / "receipt.json").write_text(json.dumps(receipt), encoding="utf-8")
        path = root / "run.json"
        records = {"controls": cases(), "ties": tie_cases(), "predictions": prediction_cases(root)}
        extra = ["--require-trials"] if suite == "predictions" else []
        for name, expected, record in records[suite]:
            path.write_text(json.dumps(record), encoding="utf-8")
            proc = subprocess.run([sys.executable, "-B", skill / "scripts/validate-run.py", path, *extra],
                                  capture_output=True, text=True, timeout=15)
            if proc.returncode == 0:
                if json.loads(proc.stdout)["recommendation"] != record["recommendation"]:
                    raise RuntimeError(f"Unexpected recommendation for {name}")
                observed, detail = "accept", "Record validated"
            elif proc.returncode == 2 and ": error: " in proc.stderr:
                observed, detail = "reject", proc.stderr.strip().split(": error: ", 1)[1]
                if suite == "predictions" and name == "supported":
                    if "unrecognized arguments: --require-trials" in detail:
                        return []
                    raise RuntimeError(f"Invalid prediction comparison, positive control failed: {detail}")
            else:
                raise RuntimeError(f"Validator failed for {name}: {proc.stderr}")
            rows.append(dict(id=name, expected=expected, observed=observed, detail=detail))
    return rows
