# Coordinator · Independent evaluation

## Before the first change

Use separate copies or fixture resets to give both versions identical data and task conditions. Name the target state, the meaningful question or outcome, and any disallowed side effects. Pin the rubric version, applicability, user situation, budget and required views. Include an easy case, a realistic exception and, if available, a new scenario reserved for final validation. Keep expected answers and preferred paths private from behavioral testers.

Record baseline behavior before criticizing it. Preserve names, scope, quantity, persistence, optional paths and exception handling where the product relies on them. Verify actions through the real interface and check the resulting state. Required steps can move, but users must retain their original capabilities. Record unsupported proof as pending. A visual mockup cannot prove a real backend side effect.

Collect matching evidence for both versions. Useful evidence includes initial, selected, error and settled states, keyboard focus, mobile layout, a normal interaction, a reduced-motion pass, and quick repeat or reverse inputs. Use clips, live interaction or timed frames for transitions. Compare time to usable state on matched fixtures, separately from model or browser-tool delays.

Run A and a fresh B on the starting version to supply the first designer. C starts with the first eligible pair. Send only verified observations and clearly marked uncertainty. Do not turn a single tester's guess into a new product requirement.

## Dispatch and isolation

Create each reviewer with a new agent identity and no inherited conversation, using `fork_turns="none"` where available. Send a minimal role-specific packet. Subagents may share a filesystem. Prefer neutral standalone copies with randomized labels, separate browser sessions and no access to the designer's notes. Strip filenames, chronology and metadata that reveal which version is newer. If tooling cannot isolate a live interface, mediate the task using rendered screens and the agent's literal requested actions. Never direct the tester toward the intended path.

Use one A, two B and one C per eligible round for one task and user situation. Each additional matched behavioral task or situation needs two new B agents. Run in batches if necessary. Continue a tester only within its own attempt. Never carry one reviewer across roles, versions for B, or cycles. Record agent IDs, role, input labels, revision identity, results and any exposure to prior information. Discard contaminated runs. Fresh contexts can still share model biases.

### A · Rubric reviewer

Give the reviewer [rubric.md](rubric.md), frozen task checks and comparable anonymous evidence. Omit designer intent, prior scores, tester reports and preference votes. Give it the first version and record the response before sending the second. For high uncertainty, use a separate A per version.

> Score the supplied version absolutely, using the fixed anchors. Give the 28-key scorecard and concise evidence for each criterion. Use ? for evidence you lack and N/A only where predeclared. Name the strongest preserved quality and the most consequential friction. Do not infer human preference from an animation or color choice.

Save flat scorecards separately from the evidence. Compare them from the skill folder using the paths to the two files.

```sh
python3 scripts/score.py best.json candidate.json
```

The helper validates the cards, checks matching exclusions, and computes the core and separate craft results. A missing value yields an incomplete subtotal for that dimension. Consult the evidence before acting. A valid file does not establish reviewer independence or a verified behavior.

### B · Uncoached behavioral tester

Send the text of [behavioral.md](behavioral.md) with only the assigned situation, the ordinary goal, the starting screen and the limit. Do not send these coordinator notes, source, other screens ahead of time, rubric or alternative version. Give the counterpart the same conditions and fresh data.

Choose **New here**, **In a hurry** or **Back after a break** to suit the risk. Fix an interaction allowance from the verified ordinary path plus room for exploration. Count a completed field entry as one action. Use the same counting rule for both versions. For an interruption, start a new tester at a fixed milestone with only the resumed interface and original goal.

Log the first action, expected consequence before consequential input, observed actions and what the tester believes happened. Verify the final state independently. Record unaided success, needed help, stopped, false completion, or invalid run. False completion means the tester believes the goal was met but the actual state disagrees. A tool failure invalidates a trial. Note wrong commitments, reversals, detours and any side effects independently of completion. An uncertain prediction and an incorrect prediction are distinct.

### C · Blind comparative reviewer

Give a separate reviewer the same task and both versions in independently randomized order. Provide comparable access to interaction or matched recordings. Omit the rubric, author, iteration numbers, rationale, scores and other reviews.

> Try the task in both versions from identical starting conditions. Choose the version you would keep for this user, a tie, or neither. Cite the deciding interaction and the strongest tradeoff. Name anything the better version lost. Flag missing evidence if a fair comparison is impossible.

## Promotion and reporting

- Reject any verified loss of capability, weakened safeguard, new access barrier or unauthorized identity change. Hold if required evidence is missing. Preserve the last verified incumbent.
- In v1, promote only if the core improves on at least one applicable criterion with no confirmed core decline, the matched behavioral trials show no regression, and C favors the candidate. A core **?** prevents promotion. Treat any critical error or false completion as a reason to investigate before proceeding.
- Report D separately. A D-only gain can be worth showing as a variant. It never changes the core score, substitutes for a gate or breaks a tie. Missing D evidence does not block an otherwise supported core decision.
- Recheck material disagreement once with fresh independent reviewers and the same evidence or matched additional evidence. If still unresolved, report the disputed scores and keep the incumbent when the decision depends on them. Never keep resampling until the candidate wins.
- Report each attempt with the playable version link, parent, change hypothesis, passed and pending contract checks, core and D subtotals for both versions, meaningful criterion changes, B outcomes, C verdict, decision and reason. For a rejected functional check, mark UX assessment skipped. For a verification-only round, name the check. Show a concise history in chat and retain detailed evidence in the run directory.
- At the end, compare the selected version to the original on the reserved task with fresh reviewers when applicable. If a regression appears, withhold that recommendation and recheck the last known good version. State what was and was not tested. Distinguish agent observations from human research.

## Calibration when requested

Try an identical pair, reverse a blinded pair, introduce a single visible defect, and remove a rarely used capability in a disposable test copy. Verify the correct criterion reacts, the missing workflow fails the gate and an already simple design can remain unchanged. Investigate differences between runs before revising any anchor. Keep the rubric fixed within the current experiment.
