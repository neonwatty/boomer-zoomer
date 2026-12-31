# Evaluation protocol for discussion

> **Archive** · See the [current skill](../../plugins/boomer-zoomer/skills/refine-ux/SKILL.md) and [session notes](../README.md).

This is a proposed workflow. It describes how to evaluate the UX of an interactive mockup. It does not install or run a skill.

## Keep ownership clear

One parent agent coordinates the run. It owns the task, original functional contract, isolated test fixtures, evidence, version history and decision rule. It does not vote. A designer works on a copy. A functional check verifies behavior separately from three kinds of independent evaluation.

| Role | Give it | Keep out | Return |
|---|---|---|---|
| A · Rubric reviewer | [Rubric](rubric-draft.md), task, applicable checks, anonymous versions with matched test evidence | Designer's explanation, behavioral outcomes, preference votes, scores from previous cycles | Separate observations and absolute scores per version. Lock the first scorecard before showing the second. |
| B · Behavioral tester | [Tester brief](tester-draft.md) with just one selected situation, ordinary goal, starting facts, one anonymous UI and stopping rule | Rubric, principles, expected answer, preferred actions, changes, alternative version, source and hidden state | First action, predictions at selected points, attempts and belief about the outcome |
| C · Comparative reviewer | Same task, user context and both anonymous versions in randomized order, with equivalent interaction access | Rubric scores, other agents' answers, author, chronology and the expected winner | Pick one, tie or neither. Cite the task moment that decided it and the strongest tradeoff. |

Use new subagents without inherited conversation history for each role in every cycle. For B, also start fresh for each version, task and user situation. Give the first-time tester only the experience an ordinary user would have. If a browser inspection tool reveals more than a user can see, have the coordinator relay screenshots and execute the tester's requested actions literally. Keep assistive-technology runs separate and use the information that mode exposes.

The minimum paired review is one A, two B and one C per eligible cycle. One ordinary task under one situation gives 20 evaluator sessions over five eligible cycles or 40 over ten, plus the designer, baseline work and any rechecks. Each extra matched behavioral task or situation adds two. Evaluations can run in batches. For a stronger check against order effects, split A into one fresh reviewer per version.

The coordinator should verify distinct reviewer IDs, no inherited history, the assigned anonymous inputs, version hashes and a completed result. Never reuse or resume a reviewer across cycles. If independent execution is unavailable or a reviewer saw the answer, mark that evaluation incomplete and rerun it fresh. A prompt alone cannot enforce independence. Separate contexts still share potential model biases.

## Freeze the task before designing

1. Choose the screen, user goal, data, device and a real endpoint. Define which transitions outside the screen must keep working. Record the entry state, ordinary route, exception, return path, required safeguards and disallowed side effects.
2. Inventory the original capabilities with observable preconditions, outcomes, permissions, defaults, saved choices, calculations, corrections and recovery behavior. Verify the baseline on safe fixtures. Record suspected existing bugs separately. A screenshot supports a visual review only.
3. Permit new layouts, reordered or combined steps, changed navigation, visual explanations and optional shortcuts that preserve semantics. Protect all supported outcomes and choices. Test by intent and resulting state so moving or renaming a button can pass. A changed business rule, missing path or silently weakened confirmation fails even if the happy path works.
4. Include keyboard completion, focus access, meaningful labels, narrow layout, alternatives to hover or color alone and reduced motion where relevant. Existing barriers stay documented. New access barriers block promotion. Missing proof keeps a check pending.
5. Fix the rubric version, applicable checks, user tasks, stopping budget and evidence sources. Use identical starting data for each version with independent state. Keep at least one additional scenario outside the designer's feedback for final verification.

## Run each requested cycle

1. **Design.** Give the designer the principles, current best version, contract and prior findings. Ask for one coherent improvement, with a specific anticipated effect. Retain the previous version and record the candidate separately.
2. **Verify.** Replay the original contract and regression checks. A confirmed failure rejects the attempt before UX scoring. If proof is unavailable, report the gap. Do not label an unverified path preserved.
3. **Evaluate.** Run A, B and C independently on eligible pairs. Randomize presentation order and hide version names. Keep the incumbent available. B gets one product experience, never a comparison. The coordinator checks actual outcomes against a hidden answer key and records observable actions rather than inferred emotions.
4. **Decide.** For initial calibration, promote only with preserved behavior, a supported rubric gain without a confirmed decline, no behavioral regression and a blind preference for the candidate. Keep the incumbent on a tie. If a disagreement could change the winner, repeat the disputed check once with fresh agents. If it persists, record the disputed range and withhold promotion. A critical mistake, such as an unintended submission, requires direct investigation.
5. **Report.** Keep a row per attempt with both revision IDs, functional checks passed and pending, criterion changes and evidence, behavioral results on each version, blind verdict, decision and next target. Separate observed faults from hypotheses. Store the full scorecards outside the short report.

Count the requested number of revision attempts separately from baseline and final checks. A rejected attempt still counts. Start the next attempt from the best accepted version. If no credible change remains, use a requested round to challenge the incumbent on an additional realistic case and mark it as a verification round. Do not fabricate edits or wins. Finish by comparing the best retained version against the original on the reserved scenario.

## Behavioral task design

Assign a concrete constraint instead of an age. A new user lacks product vocabulary. A hurried user has a limited interaction budget. A returning user sees an actual partially completed state with no transcript. To simulate an interruption mid-task, replace the agent at a fixed milestone and show only the resumed screen and goal. Hold the condition constant within each pair.

**Example tester task**

> You have returned from a call. You want to keep both guests named Remy Park on the draft list. The couple wants to check it before anything is imported. Do what you can and stop when you think the draft is ready.

**Private coordinator checks**

- Both records remain distinct. The choice is recorded. Nothing is imported. Unrelated decisions remain intact. Verify each outcome through the mockup's observable state or test fixture.
- Before a potentially consequential tap, collect the predicted effect, including uncertainty. Record the first action and actual outcome separately. Do not tell the tester which button to use or whether the prediction was right.
- Choose a task-specific limit from the verified ordinary route plus a small exploration allowance. For example, allow four intentional actions for a two-action task. Count a completed field entry as one action. Record scrolling and backtracking consistently. Measure actual UI latency separately from agent deliberation.
- Record **unaided success**, **needed help**, **stopped**, **false completion** or **invalid run**. Track harmful side effects separately. False completion means the tester thinks the goal was achieved but the verified state disagrees. A tool failure is an invalid run, never a UX score.

## A calibration finding from Seatify

Two independent reviewers saw the [initial table choices](examples/tables.png), [fixed state](examples/fixed.png) and [movable state](examples/movable.png). On six selected criteria they both scored S1 and S4 at 2, K1 at 1 and declined to score K2 or T4 from stills. F3 split between 1 and 2. One reviewer treated the group heading and general instruction as sufficient. The other wanted a clearer connection to Willow.

After a narrower F3 definition, two new reviewers saw just the fixed screen and still split 1–2. Two separate uncoached readers then each saw one anonymously named state and answered whether the planner could move Imogen Torres. Both identified Willow and correctly interpreted their assigned policy. These were single-screen comprehension probes. They do not establish real-user performance or prove the rest of the workflow.

Keep F3 marked disputed for this example. Calibrate against a clearly disconnected case, an unmistakable shared group label and a borderline case. Avoid adding badges to every row just to obtain a point. The next useful experiment is whether the correct interpretation survives when the global control scrolls out of view.

## How to challenge the evaluator

Run the same version twice under anonymous labels. Reverse the order of a pair. Introduce one known defect at a time, such as a misleading total or a shifting button. Separately remove a rare workflow to test the functional gate. Include an already simple screen where adding guidance is a regression. Track per-criterion agreement, unscorable checks, missed regressions and order-dependent winners. Keep calibration cases separate from new validation cases.
