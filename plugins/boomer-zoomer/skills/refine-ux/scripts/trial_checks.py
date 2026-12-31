"""Validate frozen task contracts and their paired behavioral observations."""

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


def check_trials(v, tasks):
    matches = v.get("matches")
    require(isinstance(matches, list) and matches, "missing matched trials")
    require({m["task"] for m in matches} == set(tasks), "expected every contracted task")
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
            require(trial.get("prediction") in ("correct", "uncertain", "incorrect", "N/A"),
                    "invalid prediction")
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
