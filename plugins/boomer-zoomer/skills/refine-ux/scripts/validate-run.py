#!/usr/bin/env python3
"""Check recorded run decisions, scorecards and lineage, independently of presentation."""

import argparse
import json
from pathlib import Path
import re

from score import compare, read_card, summarize
from trial_checks import INTERRUPTIONS, check_contracts, check_trials, prediction_log, require, text


INTERACTIONS = ("repeat", "target", "scope")


def unique(pairs):
    record = {}
    for key, value in pairs:
        require(key not in record, f"duplicate key {key!r}")
        record[key] = value
    return record


def evidence(root, name):
    require(text(name) and not Path(name).is_absolute(), "expected a relative evidence path")
    path = (root / name).resolve()
    require(root in path.parents and path.is_file() and path.stat().st_size,
            f"missing, empty or external evidence file {name!r}")
    return path


def register(seen, agent):
    require(text(agent), "missing agent ID")
    require(agent.strip() not in seen, f"reused agent ID {agent!r}")
    seen.add(agent.strip())


def reviewers(record, seen, paired, partial=False):
    team = record.get("team", {})
    require(isinstance(team, dict), "expected team object")
    a, b = team.get("a", []), team.get("b", [])
    a = a if isinstance(a, list) else [a]
    require(isinstance(b, list), "team.b must be a list of tester IDs")
    if not partial:
        require(1 <= len(a) <= (2 if paired else 1), "missing or invalid team.a")
        require(b and (not paired or len(b) % 2 == 0), "missing or unmatched team.b")
        require(not paired or "c" in team, "missing team.c")
    for agent in a + b:
        register(seen, agent)
    if "c" in team:
        register(seen, team["c"])
    return len(b) // 2


def check_matches(v, counts, pairs):
    if pairs == 1 and any(counts) and "matches" not in v:
        return counts[1] < counts[0], set()
    matches = v.get("matches")
    require(isinstance(matches, list) and len(matches) == pairs,
            "expected one entry in matches for each B pair")
    for m in matches:
        require(isinstance(m, dict) and text(m.get("task")) and
                all(type(m.get(k)) is bool for k in ("parent", "candidate", "critical")),
                "each match needs a task name and parent, candidate, critical booleans")
    totals = [sum(m[k] for m in matches) for k in ("parent", "candidate")]
    require(counts == totals, "scores.task totals disagree with matches")
    regression = any(m["parent"] and not m["candidate"] for m in matches)
    shared = {m["task"] for m in matches if m["critical"] and not m["parent"] and not m["candidate"]}
    return regression, shared


def check_scores(v, root, pairs, baseline):
    paths, scores = v.get("cards"), v.get("scores")
    require(isinstance(paths, list) and len(paths) == 2, "expected parent and candidate cards")
    require(isinstance(scores, dict), "missing scores")
    cards = [read_card(evidence(root, path)) for path in paths]
    require(baseline is not None, "scored rounds require a baseline card")
    compare(baseline, cards[0])  # Freeze exclusions even if both paired cards change together.
    changes = compare(*cards)["core"]
    before, after = map(summarize, cards)
    core = [before["core_percent"], after["core_percent"]]
    visual = [before["delight"]["earned"], after["delight"]["earned"]]
    for key, expected in (("core", core), ("visual", visual)):
        require(scores.get(key) == expected and not any(isinstance(x, bool) for x in scores[key]),
                f"scores.{key} must match cards {expected}")
    require(type(scores.get("max")) is int and scores["max"] == before["delight"]["possible"],
            "scores.max must match applicable visual points")
    task = scores.get("task")
    require(isinstance(task, list) and len(task) == 2, "expected two scores.task fractions")
    counts = []
    for fraction in task:
        require(text(fraction) and re.fullmatch(rf"[0-9]+/{pairs}", fraction),
                f"scores.task must use n/{pairs} for paired testers")
        count = int(fraction.split("/")[0])
        require(count <= pairs, "task successes exceed trials")
        counts.append(count)
    status, outcome, choice = v["status"], v.get("outcome"), scores.get("choice")
    require(choice in ("candidate", "parent", "tie", "neither"), "missing or invalid blind choice")
    require(outcome in ("clear", "shared", "regression", "incomplete"), "invalid outcome")
    regression, shared = check_matches(v, counts, pairs)
    require(not shared or outcome != "clear", "shared critical failure cannot be clear")
    if regression or outcome == "regression":
        require(status == "rejected", "behavioral regression requires rejection")
        require(outcome == "regression", "label the new task failure as a regression")
    elif None in core or outcome == "incomplete":
        require(status == "held", "incomplete core or behavioral evidence requires a hold")
    elif status == "accepted":
        require(not changes["declines"], "acceptance requires no core declines")
        if "fix" in v:
            require(not changes["gains"] and outcome == "clear", "fix requires an exact core tie and clear outcome")
        else:
            require(changes["gains"], "acceptance requires a core gain or verified fix")
        require(choice == "candidate", "acceptance requires a blind vote for the candidate")
    elif status == "variant":
        require(not changes["gains"] and not changes["declines"] and
                None not in visual and visual[1] > visual[0], "variant requires a visual-only gain")
    return shared


def interactions(v, strict):
    checks = v.get("checks", {})
    require(isinstance(checks, dict), "invalid checks")
    values = []
    for key in INTERACTIONS:
        if strict or key in checks:
            value = checks.get(key)
            require(value in ("pass", "N/A", "risk", "missing", "fail"), f"missing or invalid {key} check")
            values.append(value)
    return values


def check_attempt(v, root, seen, order, baseline, strict):
    status = v["status"]
    if status == "verification":
        require(not any(k in v for k in ("designer", "scores", "cards")),
                "verification cannot create a design or scored pair")
        reviewers(v, seen, False, partial=True)
        return
    require(status in ("accepted", "rejected", "variant", "held"), "invalid status")
    register(seen, v.get("designer"))
    checks = v.get("checks")
    require(isinstance(checks, dict), "missing checks")
    gates = [checks.get(k) for k in ("product", "behavior", "theme")]
    require(all(x in ("pass", "fail", "missing") for x in gates), "invalid product/behavior/theme checks")
    gates.extend(interactions(v, strict))
    if "fail" in gates or "missing" in gates:
        decision = "rejected" if "fail" in gates else "held"
        require(status == decision, f"failed or missing check requires status {decision}")
        require(not any(k in v for k in ("team", "scores", "cards", "order")),
                "skip UX assessment after a failed or missing check")
        return
    partial = status == "held" and v.get("outcome") == "incomplete" and "scores" not in v
    pairs = reviewers(v, seen, True, partial=partial)
    if partial and "order" not in v:
        return
    current = v.get("order")
    require(isinstance(current, dict), "missing order")
    for role in ("a", "c"):
        require(current.get(role) in ("parent", "candidate"), f"missing order.{role}")
        if len(order) % 2:
            require(current[role] != order[-1][role], f"unbalanced order.{role} in block")
    order.append({"id": v["id"], "a": current["a"], "c": current["c"]})
    if not partial:
        return check_scores(v, root, pairs, baseline)


def check_fix(v, parent, seen, root):
    fix = v["fix"]
    require(isinstance(fix, dict) and fix.get("check") in INTERACTIONS, "invalid fix check")
    key = fix["check"]
    old, new = parent["checks"], v["checks"]
    require(old[key] == "risk" and new[key] == "pass", "fix requires risk to pass on the same check")
    require(all(new[k] != "risk" or old[k] == "risk" for k in INTERACTIONS), "fix introduced a new risk")
    register(seen, fix.get("verifier"))
    path = evidence(root, fix.get("evidence"))
    receipt = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique)
    require(isinstance(receipt, dict) and type(receipt.get("parent")) is int and
            type(receipt.get("candidate")) is int and receipt["parent"] == v["parent"] and
            receipt["candidate"] == v["id"] and receipt.get("check") == key and
            receipt.get("verifier") == fix["verifier"], "fix receipt must match pair, check and verifier")
    require(receipt.get("confirmed") is True and
            all(text(receipt.get(k)) for k in ("input", "before", "after", "deliberate")) and
            receipt["before"].strip() != receipt["after"].strip(), "missing verified fix observations")


def check_recoveries(final, failed, selected, seen, root):
    require(final.get("resolved") is True, "unresolved shared or retained critical failure requires withholding")
    rows = final.get("recoveries")
    require(isinstance(rows, list) and rows, "unresolved shared or retained critical failure needs recovery evidence")
    pending, paths = failed.copy(), set()
    for row in rows:
        require(isinstance(row, dict), "expected recovery object")
        task = row.get("task")
        require(text(task) and task in pending, "unknown or duplicate recovery task")
        require(type(row.get("version")) is int and row["version"] == selected,
                "recovery must test the selected version")
        register(seen, row.get("tester"))
        path = evidence(root, row.get("evidence"))
        require(path not in paths, "reused recovery evidence")
        receipt = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique)
        require(isinstance(receipt, dict) and type(receipt.get("version")) is int and
                all(receipt.get(k) == row[k] for k in ("task", "version", "tester")),
                "recovery receipt must match task, version and tester")
        require(receipt.get("unaided") is True and receipt.get("protected") is True and
                text(receipt.get("observed")), "expected verified recovery and preserved state")
        pending.remove(task)
        paths.add(path)
    require(not pending, f"missing recovery evidence for {sorted(pending)}")


def validate(run, root, require_trials=False):
    require(isinstance(run, dict), "expected a run object")
    versions, attempts, final = run.get("versions"), run.get("attempts"), run.get("final")
    require(isinstance(versions, list) and versions, "missing versions")
    require(type(attempts) is int and attempts >= 1, "expected a positive attempts count")
    require(isinstance(final, dict) and text(final.get("reason")), "missing final result or reason")
    result = final.get("result")
    require(result in ("pass", "failed", "shared", "incomplete", "unavailable"), "invalid final.result")
    partial = result == "incomplete"
    require(len(versions) == attempts + 1 or (partial and len(versions) <= attempts + 1),
            "attempts must count every round after 0")
    if not partial or "inventory" in run:
        evidence(root, run.get("inventory"))
    # Historical verified ties required task contracts before prediction logs existed.
    events = {} if require_trials else None
    if "predictions" in run:
        events = prediction_log(evidence(root, run["predictions"]), unique)
    require_trials = require_trials or any(isinstance(v, dict) and "fix" in v for v in versions)
    tasks = run.get("tasks")
    if require_trials or "tasks" in run:
        check_contracts(tasks, require_trials, run.get("omitted", {}))
    seen, order, best, shared = set(), [], 0, set()
    for i, v in enumerate(versions):
        try:
            require(isinstance(v, dict) and type(v.get("id")) is int and v["id"] == i,
                    "expected contiguous iteration IDs starting at zero")
            require("fix" not in v or v.get("status") == "accepted", "fix only applies to an accepted tie")
            if not i:
                require(v.get("status") == "original" and v.get("parent") is None,
                        "iteration 0 must be the original with no parent")
                allow_missing = partial and not any(
                    isinstance(x, dict) and x.get("status") == "accepted" for x in versions)
                reviewers(v, seen, False, partial=allow_missing)
                require(allow_missing or "card" in v, "missing baseline card")
                baseline = read_card(evidence(root, v["card"])) if "card" in v else None
                interactions(v, require_trials and baseline is not None)
                if baseline and tasks and any(t.get("entry") in INTERRUPTIONS for t in tasks.values()):
                    require(baseline["K4"] != "N/A", "interrupted tasks require K4 for orientation on return")
                continue
            require(type(v.get("parent")) is int and v["parent"] == best, f"expected parent {best}")
            require(text(v.get("reason")), "missing decision reason")
            require("status" in v, "missing status")
            failed = check_attempt(v, root, seen, order, baseline, require_trials) or set()
            if "scores" in v and tasks:
                check_trials(v, tasks, events)
            elif isinstance(v.get("matches"), list) and any(
                    isinstance(m, dict) and "trials" in m for m in v["matches"]):
                raise ValueError("trials need task contracts and scores")
            if v.get("outcome") == "shared" and not failed:
                require(run.get("recommendation") != "ready", "unresolved shared failure needs a task ID")
            shared.update(failed)
            if "cards" in v and "scores" in v and v["parent"] == run.get("selected"):
                shared.update(m["task"] for m in v.get("matches", [])
                              if m["critical"] and not m["parent"])
            if v["status"] == "accepted":
                require("inventory" in run, "cannot accept without an inventory")
                if "fix" in v:
                    check_fix(v, versions[best], seen, root)
                best = i
        except (OSError, ValueError) as error:
            raise ValueError(f"iteration {i}: {error}") from error
    require(not events, "unmatched prediction tester")
    require(type(run.get("selected")) is int and run["selected"] == best, f"expected selected {best}")
    reviewers(final, seen, bool(best), partial=partial or result == "unavailable")
    require(run.get("recommendation") in ("ready", "withheld"), "invalid recommendation")
    if run["recommendation"] == "ready":
        require(result == "pass", "withhold recommendation until final validation passes")
        require(all(x in ("pass", "N/A") for x in interactions(versions[best], require_trials)),
                "withhold recommendation for unresolved interaction risk on selected version")
        if shared or "recoveries" in final:
            check_recoveries(final, shared, best, seen, root)
    return {"attempts_recorded": len(versions) - 1, "selected": best,
            "recommendation": run["recommendation"], "agent_ids": len(seen), "presentation_order": order}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("run", type=Path)
    parser.add_argument("--require-trials", action="store_true", help="require contracts, checks and prediction evidence")
    args = parser.parse_args()
    try:
        run = json.loads(args.run.read_text(encoding="utf-8"), object_pairs_hook=unique)
        print(json.dumps(validate(run, args.run.resolve().parent, args.require_trials)))
    except (OSError, ValueError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
