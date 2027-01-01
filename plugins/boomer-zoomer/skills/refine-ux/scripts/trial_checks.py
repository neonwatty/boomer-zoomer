"""Validate frozen task contracts and their paired behavioral observations."""

import json

INTERRUPTIONS = ("interrupted", "interrupted-failure")
RECOVERY_ENTRIES = (*INTERRUPTIONS, "failed")
KINDS = ("ordinary", "constrained", "interrupted")


def require(ok, message):
    if not ok:
        raise ValueError(message)


def text(value):
    return isinstance(value, str) and value.strip()


def check_contracts(tasks, strict, omitted):
    require(isinstance(tasks, dict) and tasks, "missing task contracts")
    covered = set()
    for key, task in tasks.items():
        require(text(key) and key == key.strip(), "invalid task ID")
        require(isinstance(task, dict) and all(text(task.get(k)) for k in
                ("start", "goal", "success", "protect", "required", "predict")), "invalid task contract")
        if strict or "entry" in task:
            require(task.get("entry") in ("ordinary", *RECOVERY_ENTRIES), "missing or invalid task entry")
        if strict:
            kind = task.get("kind")
            require(kind in KINDS, "missing or invalid task kind")
            require((kind == "interrupted") == (task["entry"] in INTERRUPTIONS),
                    "interrupted task kind and entry must agree")
            require(text(task.get("probe")), "missing task probe")
            covered.add(kind)
        budget = task.get("budget")
        require(type(budget) is int and budget >= 0, "invalid task budget")
        require(type(task.get("critical")) is bool, "missing criticality")
    if strict:
        require(isinstance(omitted, dict) and set(omitted) == set(KINDS) - covered
                and all(text(reason) for reason in omitted.values()),
                "give a reason for each omitted task kind and only those kinds")


def prediction_log(path, unique):
    """Group the private events by tester without losing dispatch order."""
    events = {}
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        row = json.loads(line, object_pairs_hook=unique)
        error = f"invalid prediction event on line {number}"
        require(isinstance(row, dict) and text(row.get("tester")) and len(row) == 2, error)
        tester = row.pop("tester")
        key, value = next(iter(row.items()))
        require(key in ("expect", "action", "effect") and text(value), error)
        events.setdefault(tester, []).append(key)
    return events


def check_prediction(trial, tester, events):
    label = trial.get("prediction")
    require(label in ("correct", "uncertain", "incorrect", "unknown", "N/A"), "invalid prediction")
    if events is None:
        return
    trace = events.pop(tester, [])
    if label == "unknown":
        return
    if label == "N/A":
        require(not trace, f"prediction point recorded for {tester} but marked N/A")
        return
    require(trial["actions"] and trace == ["expect", "action", "effect"],
            f"prediction for {tester} requires expectation, action and effect in order")


def check_trials(v, tasks, events):
    matches = v.get("matches")
    require(isinstance(matches, list) and matches, "missing matched trials")
    require({m["task"] for m in matches} == set(tasks), "expected every contracted task")
    testers = iter(v["team"]["b"])
    for m in matches:
        task = tasks[m["task"]]
        budget = task["budget"]
        require(task.get("critical") is m["critical"], "changed task criticality")
        pair = m.get("trials")
        require(isinstance(pair, list) and len(pair) == 2, "expected two trials per task")
        flags = []
        for side, trial in zip(("parent", "candidate"), pair):
            require(isinstance(trial, dict) and text(trial.get("observed")), "missing observation")
            actions, extra = trial.get("actions"), trial.get("extra")
            require(type(actions) is int and type(extra) is int and 0 <= extra <= actions <= budget,
                    "invalid action counts or exceeded budget")
            require(trial.get("first") in (("progress", "detour") if actions else ("N/A",)),
                    "invalid first action")
            check_prediction(trial, next(testers), events)
            require(trial.get("recovery") in ("success", "failure", "N/A"), "invalid recovery")
            if task.get("entry") in RECOVERY_ENTRIES:
                expected = "success" if m[side] else "failure"
                require(trial["recovery"] == expected, f"{side} recovery must be {expected} for {m['task']}")
            keys = ("false_completion", "unintended")
            require(all(type(trial.get(k)) is bool for k in keys), "missing failure flags")
            flags.append({k for k in keys if trial[k]})
            require(not flags[-1] or m["critical"], "failure flags require a critical task")
            require(not m[side] or (not flags[-1] and trial["recovery"] != "failure"),
                    "failed trial cannot count as unaided success")
        if flags[1] - flags[0]:
            require(v.get("outcome") == "regression", "new failure flag requires regression")
