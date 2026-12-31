# Coordinator · Private run record

Keep one `run.json` beside the evidence. Run `python3 scripts/validate-run.py /path/to/run.json` from the skill directory before reporting a refinement. Add the [viewer fields](review.md) to the same file. The decision check is independent of presentation. It does not certify actual isolation, product coverage, the accuracy of observations or the quality of the design.

## Example decision record

This synthetic example is runnable beside copies of the workshop sample's `original.json`, `candidate.json` and `README.md`. The latter describes the existing capabilities. Use real evidence files and real agent IDs in a run. All evidence paths are relative to the run directory and must stay inside it.

```json
{
  "title": "Workshop holds", "attempts": 1, "selected": 1,
  "inventory": "README.md", "recommendation": "ready",
  "versions": [
    {
      "id": 0, "parent": null, "status": "original", "summary": "Existing hold form",
      "card": "original.json", "team": {"a": "a0", "b": ["b0"]}
    },
    {
      "id": 1, "parent": 0, "status": "accepted", "summary": "Preview total",
      "reason": "The next total is clear before holding. Reversal still needs polish.",
      "designer": "d1", "checks": {"product": "pass", "behavior": "pass", "theme": "pass"},
      "team": {"a": "a1", "b": ["x1", "y1"], "c": "c1"},
      "order": {"a": "parent", "c": "candidate"},
      "cards": ["original.json", "candidate.json"], "outcome": "clear",
      "scores": {"core": [97.92, 100], "visual": [8, 7], "max": 8,
                 "task": ["1/1", "1/1"], "choice": "candidate"}
    }
  ],
  "final": {"result": "pass", "reason": "Returning organizers could release places.",
            "team": {"a": "af", "b": ["xf", "yf"], "c": "cf"}}
}
```

## Recording decisions

- Set iteration 0’s `card` to its baseline scorecard. Every scored pair must retain exactly its N/A criteria. Fresh ratings of applicable criteria may vary.
- Number every attempt from 1, including rejected and verification rounds. Each `parent` is the incumbent entering that round. Only `accepted` advances it. Mark the last incumbent as `selected`. Always record the decision `reason`.
- For each design check product fit, preserved behavior (including access and safeguards), and theme. Any `fail` requires `rejected`. Otherwise any `missing` requires `held`. In both cases omit reviewers, order, cards and scores for that round. For `verification`, record the actual check and omit designer, cards and scores.
- For each eligible comparison, record fresh IDs. A can be a pair of IDs if scored separately. List B in parent/candidate pairs per matched task. Record which side each of A and C saw first (`parent` or `candidate`). Reverse each role's order within each two-comparison block. Retain the private label mapping, task logs, individual results, evidence, exposure, controls and any recheck in the supporting notes.
- List cards and scores **parent first** regardless of order. Use `null` for unscored totals. Use paired unaided completion fractions and C's `candidate`, `parent`, `tie` or `neither` choice. Apply the [promotion rules](evaluation.md) by task. Label any regression `outcome: regression` even if aggregate completion improved. Otherwise use `shared` for a shared critical failure, `incomplete` for insufficient evidence or `clear` for no such finding. A visual-only gain can be a `variant`.
- If more than one pair of B testers ran, or **both** testers failed the same task, include one `matches` entry per B pair on the attempt, in `team.b` order. For example, `"matches": [{"task":"Retry after cancellation","parent":false,"candidate":false,"critical":true}]`. Parent and candidate booleans mean unaided success. Set criticality from the frozen task definition. Totals must match `scores.task`. A new failure requires rejection even when another task improved. A shared critical failure still blocks a recommendation when another task regressed.
- Record final reserved validation separately, including fresh reviewers for a comparison. If iteration 0 remains selected, a single fresh A and B suffice. Use `pass`, `failed`, `shared`, `unavailable` (no reserved task) or `incomplete`. Keep `recommendation` at `withheld` unless validation passed. After any shared critical failure, also require `final.resolved: true` and cite the fresh trial establishing resolution.
- For an interrupted run, use `final.result: incomplete` with the blocker. Keep the requested attempt count and omit unstarted rounds. Record blocked evaluations as `held` with `outcome: incomplete`, omitting unavailable scores and identities. Never invent reviewers. For critique or historical review, display available evidence without claiming this validation passed.
