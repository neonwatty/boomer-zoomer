# Coordinator · Independent evaluation

The paired evaluation and promotion rules below apply to [scored iterations](iterations.md). For [blind design choices](choices.md), reuse the role isolation, evidence standards and prompts. The owner selects a direction independently of the score.

## Before the first change

Use separate copies or resets for identical data and task conditions. Freeze the rubric version, applicability, checks, views, user situation and action budget. Specify success, critical failures and prohibited side effects. Map high-stakes choices to evidence before and after activation, including return, retry and cancellation where relevant. Use the three [task kinds](trials.md), including a realistic exception where supported, and keep one distinct scenario private for final validation. Keep expected answers and preferred paths private from testers.

Use [task contracts](trials.md) for the baseline, matched trials and final validation. Record baseline behavior before criticizing it. Preserve names, scope, quantity, persistence, optional paths and exception handling where the product relies on them. Verify actions through the real interface and check the resulting state. Required steps can move, but users must retain their original capabilities. Record unsupported proof as pending. A visual mockup cannot prove a real backend side effect.

Collect the [minimum evidence](evidence.md) once for each version under matched conditions. Useful evidence includes initial, selected, error and settled states, keyboard focus, mobile layout, a normal interaction, a reduced-motion pass, and quick repeat or reverse inputs. Use clips, live interaction or timed frames for transitions. Compare time to usable state on matched fixtures, separately from model or browser-tool delays.

Run A and a fresh B on the starting version to supply the first designer. C starts with the first eligible pair. Send only verified observations and clearly marked uncertainty. Do not turn a single tester's guess into a new product requirement.

## Dispatch and isolation

Create each reviewer with a new agent identity and no inherited conversation, using `fork_turns="none"` where available. Use neutral standalone copies, separate browser sessions and fresh anonymous labels. Remove revealing filenames, chronology and metadata. Keep the product inventory, reviewer logs, annotated viewer and designer's notes private. Subagents may share files. If a live interface cannot be isolated, mediate via rendered screens and the agent's literal requested actions without hints.

For each eligible pair use one A, two B and one C. Each additional matched behavioral task or situation needs two new B agents. Run in batches if needed. Never reuse reviewers across roles, rounds or versions for B. Log identities, role, input labels, revision mapping, evidence paths, results and any prior exposure in the private [run record](run-record.md). A host may attach the original request even to a fresh agent. Keep schedules, hidden checks, label mappings and prior critiques out of that request. If a reviewer receives information that could reveal a side, the answer or a preferred route, replace the trial in a clean context or mark it incomplete. Record any weaker exposure explicitly. Check the actual packets and role histories for prior exposure, unintended tools or shared context. A new ID alone cannot prove isolation. Discard contaminated trials and mark missing replacements incomplete. Fresh agents can share model biases.

**Balance order privately.** Generate the schedule in coordinator-only notes after launch. Do not announce a fixed last order. Schedule A and C independently. For each block of two eligible pairs randomly choose which version goes first in the first pair and reverse that order in the next. An odd final pair can differ by one. Keep each schedule and label mapping hidden. Record actual presentation order. Count rechecks, final validation and calibration controls separately.

### A · Rubric reviewer

Give the reviewer [rubric.md](rubric.md), [evidence.md](evidence.md), frozen task checks with their exact intents and comparable anonymous evidence. Omit designer intent, prior scores, tester reports and preference votes. Give it the first version and record the response before sending the second. For high uncertainty, use a separate A per version.

> Score the supplied version absolutely with the fixed anchors. Give the 28-key scorecard and concise evidence for each criterion. Use ? for missing evidence and N/A only where predeclared. Identify strengths and any meaningful friction. Map each concern to a criterion and explain the score, or flag a coverage gap. Avoid double counting. Do not infer human preference from animation or color.

Save flat scorecards separately from the evidence. Compare them from the skill folder using the paths to the two files.

```sh
python3 scripts/score.py best.json candidate.json
```

The helper validates cards, checks matching exclusions and computes Core UX and the separate Visual design & fluidity subtotal (D). A missing value makes that dimension incomplete. Check the observations against the scores. A valid file cannot establish reviewer independence or verified behavior.

### B · Uncoached behavioral tester

Send [behavioral.md](behavioral.md) with only the assigned situation, ordinary goal, starting screen and limit. Omit these notes, source, future screens, rubric and alternative version. Use identical conditions and reset data. At the frozen prediction point, request the expected result of the tester's own proposed action. Save their exact reply in the [private prediction log](run-record.md#prediction-evidence) before executing it. Never name the intended control. If the reply is missing or late, keep the task outcome and report the prediction as `unknown`.

Choose **New here**, **In a hurry** or **Back after a break** to suit the risk. Fix an interaction allowance from the verified ordinary path plus room for exploration. Count a completed field entry as one action. Use the same counting rule for both versions. For an interruption, start a new tester at a fixed milestone with only the resumed interface and original goal.

Record [five measures and two flags](trials.md) for each trial. Log first action, expected consequence, actions, hesitation and claimed outcome. Verify the resulting state and side effects independently. Distinguish uncertainty from incorrect predictions. Record unaided success, needed help, stopped, false completion (claimed success contradicted by state), or invalid trial. Exclude tool failures from completion counts and replace invalid trials with fresh testers. Never infer hesitation from agent latency.

### C · Blind comparative reviewer

Give a separate reviewer the same task and both versions in C's concealed order. Provide comparable access to interaction or matched recordings. Omit the rubric, author, iteration numbers, rationale, scores and other reviews.

> Try the task in both versions from identical starting conditions. Check each outcome against the user's goal and constraints before judging ease. Choose the version you would keep, a tie if there is no meaningful difference, or neither if both fail the goal. Cite the deciding interaction and strongest tradeoff, including anything lost. Never infer improvement from a more polished appearance or from presentation order. Flag missing evidence that prevents a fair choice.

## Promotion and reporting

1. Apply the [interaction checks](interactions.md) before review. Reject any verified loss of capability, weakened safeguard, new access barrier or unauthorized identity change. Check false completion, wrong commitments and critical errors against actual state. Reject confirmed behavioral regressions, including a new critical failure, even with a higher score. Compare matched tasks individually so an easy success cannot hide a new failure.
2. Hold if required evidence is missing, a core score is **?**, or a decision depends on unresolved disagreement. If A judged a different intent, hold that comparison and recheck the original target. If observations conflict with full credit, check A's explanation or record a gap. Recheck material disagreement once with fresh reviewers and the same checks on matched evidence. Keep both findings. Include material changes in how a fresh panel scores an unchanged parent. Check its frozen intent and observations before attributing a difference to design. Never resample for a win or revise the frozen criteria.
3. Require C to prefer the candidate, no core decline and no matched behavioral regression. Normally promotion requires at least one core criterion gain. If **every applicable core criterion is unchanged**, allow promotion only for an [independently verified consequential fix](interactions.md) with complete, clear matched trials. Record the [fix evidence](run-record.md) and state the reason without adding points. Otherwise retain the incumbent. A gain in D alone can be shown as a variant. D never breaks ties and missing D evidence makes only D incomplete.
4. **Separate selection from recommendation.** If both versions fail a critical task, the better verified version may still be retained for further work under rule 3. Also carry forward failures on the retained parent when the other version was rejected or held. Withhold a recommendation and surface the unresolved failure until fresh uncoached trials on the selected version verify the same failed tasks and protected state. Check the [receipts](run-record.md) against the raw evidence. At the end compare selected and original on the reserved task with fresh reviewers when available. Withhold on a regression and recheck the last known good version.
5. Report actual A and C order from the validated ledger, keeping parent-first score displays separate. Show three separate results for the actual scored pair. Give Core UX out of 100, Visual design & fluidity out of the applicable maximum (usually 8), and unaided completions out of valid trials. Report each playable link, parent, hypothesis, passed and pending checks, criterion changes, B outcomes by task including detours, prediction, recovery and flags, K4 separately for interrupted tasks, C verdict, decision and reason. Label skipped evaluations and verification-only rounds. Keep reserved results separate. Summarize in chat and retain evidence locally. Agent trials cannot establish human usability.

## Calibration

Occasionally insert a concealed identical pair for a fresh C, especially across a series of experiments. For calibration runs also reverse a blind comparison with another C, introduce one ambiguous action and remove a secondary capability in disposable copies. Investigate unsupported preferences, missed ambiguity or a lost workflow passing verification. Exclude controls from iteration counts, decisions and product results.
