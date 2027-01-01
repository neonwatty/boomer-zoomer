# Coordinator · Private run record

This record is for [scored iterations](iterations.md). A [blind option round](choices.md) keeps a separate manifest, key and owner selection.

For a follow-up, `original` at iteration 0 means the verified chosen copy with no parent inside this run. Preserve its cross-round lineage in the previous selection record. Keep one `run.json` beside the evidence. Run `python3 scripts/validate-run.py --require-trials /path/to/run.json` from the skill directory before reporting a refinement. Add the [viewer fields](review.md) to the same file. The decision check is independent of presentation. It does not certify actual isolation, product coverage, the accuracy of observations or the quality of the design.

## Example decision record

This synthetic example is runnable beside copies of the workshop sample's `original.json`, `candidate.json`, `README.md` and `predictions.jsonl`. Use real evidence files and real agent IDs in a run. All evidence paths are relative to the run directory and must stay inside it.

```json
{
  "title": "Workshop holds", "attempts": 1, "selected": 1,
  "inventory": "README.md", "recommendation": "ready",
  "predictions": "predictions.jsonl",
  "omitted": {
    "constrained": "This single-field fixture has one quantity with no other editable holds.",
    "interrupted": "The fixture has no unfinished draft to resume."
  },
  "tasks": {
    "hold": {"kind": "ordinary", "entry": "ordinary",
             "probe": "A person may expect the field to set a total. Compare the forecast to the stored sum.",
             "start": "Two held locally", "goal": "Have three held",
             "success": "Three held after reload", "protect": "No booking sent",
             "required": "Confirm within capacity", "budget": 4,
             "predict": "Before confirmation", "critical": true}
  },
  "versions": [
    {
      "id": 0, "parent": null, "status": "original", "summary": "Existing hold form",
      "checks": {"repeat": "pass", "target": "N/A", "scope": "pass"},
      "card": "original.json", "team": {"a": "a0", "b": ["b0"]}
    },
    {
      "id": 1, "parent": 0, "status": "accepted", "summary": "Preview total",
      "reason": "The next total is clear before holding. Reversal still needs polish.",
      "designer": "d1", "checks": {"product": "pass", "behavior": "pass", "theme": "pass",
                                   "repeat": "pass", "target": "N/A", "scope": "pass"},
      "team": {"a": "a1", "b": ["x1", "y1"], "c": "c1"},
      "order": {"a": "parent", "c": "candidate"},
      "matches": [{"task": "hold", "parent": true, "candidate": true, "critical": true,
        "trials": [
          {"first": "progress", "prediction": "correct", "actions": 1, "extra": 0,
           "recovery": "N/A", "false_completion": false, "unintended": false,
           "observed": "Confirmed one more. Three persisted. No booking."},
          {"first": "progress", "prediction": "correct", "actions": 1, "extra": 0,
           "recovery": "N/A", "false_completion": false, "unintended": false,
           "observed": "Predicted three and confirmed. Three persisted. No booking."}
        ]}],
      "cards": ["original.json", "candidate.json"], "outcome": "clear",
      "scores": {"core": [97.92, 100], "visual": [8, 7], "max": 8,
                 "task": ["1/1", "1/1"], "choice": "candidate"}
    }
  ],
  "final": {"result": "pass", "reason": "Returning organizers could release places.",
            "team": {"a": "af", "b": ["xf", "yf"], "c": "cf"}}
}
```

## Prediction evidence

Append to one private JSON Lines file as each tester reaches the frozen decision. Use their exact ID from `team.b`. Capture the tester’s own words **before** dispatching input, then the input and its verified effect. Testers may interleave. Keep the original transcript for an independent check. For example, the first tester above contributes three lines.

```jsonl
{"tester":"x1","expect":"I think this will add one without booking."}
{"tester":"x1","action":"Confirm one more place"}
{"tester":"x1","effect":"Three held on reload. No booking."}
```

Require this sequence for `correct`, `incorrect` and `uncertain`. Compare the meaning yourself. The validator checks identity, order and nonempty evidence for each matched trial. It cannot establish authenticity or judge the words. Never infer a forecast from success or reconstruct it afterward. If evidence is incomplete, use `unknown` and explain the gap in `observed`. Use `N/A` only for an unreached or inapplicable decision, with a reason and no prediction events. Omit the file reference when there are no events. Keep baseline and reserved results separate.

## Recording decisions

The example illustrates the record format for a narrow fixture. For a full workflow, supply distinct [task kinds and probes](trials.md). Use `omitted` only for a kind the actual workflow cannot support, with a specific reason. Leave it out when all three are present. Keep the reserve outside the primary contracts and away from the designer and testers.

- Include the [interaction checks](interactions.md) on the original and each design. Keep observations and any N/A reasons with the private evidence. A known unresolved risk on the selected design requires `withheld`, even if reserved validation passed. Carry any unresolved finding into each affected design.
- For presentation order, use the validator’s `presentation_order` output after reconciling each recorded first label with the actual dispatch log. It reports A and C separately by attempt ID. Never infer order from parent-first tables or send the ledger to reviewers.

- Set iteration 0’s `card` to its baseline scorecard. Every scored pair must retain exactly its N/A criteria. Fresh ratings of applicable criteria may vary.
- Number every attempt from 1, including rejected and verification rounds. Each `parent` is the incumbent entering that round. Only `accepted` advances it. Mark the last incumbent as `selected`. Always record the decision `reason`.
- For each design check product fit, preserved behavior (including access and safeguards), and theme. Any `fail` requires `rejected`. Otherwise any `missing` requires `held`. In both cases omit reviewers, order, cards and scores for that round. For `verification`, record the actual check and omit designer, cards and scores.
- For each eligible comparison, record fresh IDs. A can be a pair of IDs if scored separately. List B in parent/candidate pairs per matched task. Record which side each of A and C saw first (`parent` or `candidate`). Reverse each role's order within each two-comparison block. Retain the private label mapping, task logs, individual results, evidence, exposure, controls and any recheck in the supporting notes.
- List cards and scores **parent first** regardless of order. Use `null` for unscored totals. Use paired unaided completion fractions and C's `candidate`, `parent`, `tie` or `neither` choice. Apply the [promotion rules](evaluation.md) by task. Label any regression `outcome: regression` even if aggregate completion improved. Otherwise use `shared` for a shared critical failure, `incomplete` for insufficient evidence or `clear` for no such finding. A visual-only gain can be a `variant`.
- Use `--require-trials` for new runs. Freeze primary `tasks` once, including [entry conditions](trials.md). Keep any criterion-specific targets with the evidence. Every scored round includes every task, with one `matches` row per B pair in team order. List the [two trials](trials.md) parent first. The parent and candidate booleans record unaided success. Keep the full trace with the evidence. The validator also reads historical records without the newer fields when the flag is omitted. Recovery requirements still apply.
- Record final reserved validation separately, including fresh reviewers for a comparison. If iteration 0 remains selected, a single fresh A and B suffice. Use `pass`, `failed`, `shared`, `unavailable` (no reserved task) or `incomplete`. Keep `recommendation` at `withheld` unless validation passed. After a shared critical failure or one on the selected version, also follow [recovery verification](#recovery-verification).
- If the evaluation itself stops early, use `final.result: incomplete` with the blocker. Keep the requested attempt count and omit unstarted rounds. Record blocked evaluations as `held` with `outcome: incomplete`, omitting unavailable scores and identities. Never invent reviewers. For critique or historical review, display available evidence without claiming this validation passed.

## Verified fix on a core tie

Use `fix` only on an accepted attempt whose core criteria are all unchanged and whose [independent replay](interactions.md#independent-replay-on-a-core-tie) confirmed a consequential fix. Record the decision in `reason` and add the following field to the attempt.

```json
{"fix": {"check": "repeat", "verifier": "fresh-7", "evidence": "repeat-1.json"}}
```

Keep a separate receipt in `repeat-1.json`. Use the actual parent and candidate IDs, the same check and the same fresh verifier ID.

```json
{
  "parent": 0, "candidate": 1, "check": "repeat", "verifier": "fresh-7",
  "input": "With an empty queue, submit one request twice at the same point, 180 ms apart.",
  "before": "Two new request IDs persisted on reload.",
  "after": "One new request ID persisted on reload.",
  "deliberate": "A second intentional submission added its own request and preserved the first.",
  "confirmed": true
}
```

A `fix` requires full trial contracts and interaction checks even without `--require-trials`. The validator checks the pair, gate transition, verifier identity and required observations. The coordinator checks the raw traces and whether the evidence supports confirmation. Keep the receipt private. Existing final validation and recovery requirements still apply.

## Recovery verification

Carry forward each critical task failed by the selected version or by both sides, including failures on rejected attempts or alongside another regression. Use stable `matches[].task` IDs from the frozen contract. If any such failure is unnamed, unsupported or unresolved, keep the recommendation `withheld`. Retaining a provisional best is still allowed.

Before recommending the selected version, rerun each failed task under its frozen conditions with a fresh uncoached tester. Use one new tester per task, separate from all other roles and final validation. Check the actual outcome, identity and protected state against the contract. Keep the source observations private. Add these fields inside `final` only after all checks pass.

```json
{
  "resolved": true,
  "recoveries": [
    {"task": "retry", "version": 2, "tester": "b-new", "evidence": "retry.json"}
  ]
}
```

Each row needs its own nonempty JSON file inside the run directory. Repeat the task ID, selected version and tester exactly. For example, `retry.json` might contain the following observation.

```json
{
  "task": "retry", "version": 2, "tester": "b-new",
  "unaided": true, "protected": true,
  "observed": "After retry and reload, the same draft contained the corrected item. No duplicate was created."
}
```

The validator checks coverage, identifiers, file contents and the recorded success flags. The coordinator verifies that the observed result and protected state actually meet the original contract and that the tester had no prior exposure. A different task passing cannot resolve this failure.
