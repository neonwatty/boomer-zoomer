#!/usr/bin/env python3
"""Check recorded run decisions, scorecards and lineage, independently of presentation."""

import argparse
import json
from pathlib import Path
import re

from score import compare, read_card, summarize


def require(ok, message):
    if not ok:
        raise ValueError(message)


def unique(pairs):
    record = {}
    for key, value in pairs:
        require(key not in record, f"duplicate key {key!r}")
        record[key] = value
    return record


def text(value):
    return isinstance(value, str) and value.strip()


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
        return counts[1] < counts[0], False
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
    shared = any(m["critical"] and not m["parent"] and not m["candidate"] for m in matches)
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
        require(changes["gains"] and not changes["declines"],
                "acceptance requires a core gain and no core declines")
        require(choice == "candidate", "acceptance requires a blind vote for the candidate")
    elif status == "variant":
        require(not changes["gains"] and not changes["declines"] and
                None not in visual and visual[1] > visual[0], "variant requires a visual-only gain")
    return shared


def check_attempt(v, root, seen, order, baseline):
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
    order.append(current)
    if not partial:
        return check_scores(v, root, pairs, baseline)


def validate(run, root):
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
    seen, order, best, shared = set(), [], 0, False
    for i, v in enumerate(versions):
        try:
            require(isinstance(v, dict) and type(v.get("id")) is int and v["id"] == i,
                    "expected contiguous iteration IDs starting at zero")
            if not i:
                require(v.get("status") == "original" and v.get("parent") is None,
                        "iteration 0 must be the original with no parent")
                allow_missing = partial and not any(
                    isinstance(x, dict) and x.get("status") == "accepted" for x in versions)
                reviewers(v, seen, False, partial=allow_missing)
                require(allow_missing or "card" in v, "missing baseline card")
                baseline = read_card(evidence(root, v["card"])) if "card" in v else None
                continue
            require(type(v.get("parent")) is int and v["parent"] == best, f"expected parent {best}")
            require(text(v.get("reason")), "missing decision reason")
            require("status" in v, "missing status")
            shared_match = check_attempt(v, root, seen, order, baseline)
            shared = shared or shared_match or v.get("outcome") == "shared"
            if v["status"] == "accepted":
                require("inventory" in run, "cannot accept without an inventory")
                best = i
        except (OSError, ValueError) as error:
            raise ValueError(f"iteration {i}: {error}") from error
    require(type(run.get("selected")) is int and run["selected"] == best, f"expected selected {best}")
    reviewers(final, seen, bool(best), partial=partial or result == "unavailable")
    require(run.get("recommendation") in ("ready", "withheld"), "invalid recommendation")
    if run["recommendation"] == "ready":
        require(result == "pass", "withhold recommendation until final validation passes")
        require(not shared or final.get("resolved") is True, "unresolved shared failure requires withholding")
    return {"attempts_recorded": len(versions) - 1, "selected": best,
            "recommendation": run["recommendation"], "agent_ids": len(seen)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("run", type=Path)
    args = parser.parse_args()
    try:
        run = json.loads(args.run.read_text(encoding="utf-8"), object_pairs_hook=unique)
        print(json.dumps(validate(run, args.run.resolve().parent)))
    except (OSError, ValueError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
