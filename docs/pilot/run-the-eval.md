# Would the agent have caught my next correction?

> **Archive** · See the [current skill](../../plugins/boomer-zoomer/skills/refine-ux/SKILL.md) and [session notes](../README.md).

Use one real task from an earlier design review. Pause just before you intervened. Give a fresh agent the task and the UI as they were then. Keep your next message and the later solution hidden. Would the agent have spotted the problem on its own? Would the resulting change help someone complete the task?

[Draft skill](skill-draft.md) · [Seatify pilot and prompts](seatify.md)

## Keep two questions separate

**Did the skill help the agent?** Compare the same task with and without the skill. Record which of your previous corrections the agent independently anticipated, which useful behavior it would remove, and what unnecessary work it would add. A different solution can pass if it preserves the intended outcome.

**Did the new design help the person?** Give a fresh reviewer the task and the visible interface. Before they act, ask what they expect. Afterward, compare that prediction with the actual result. A scripted click proves a path exists. A screenshot cannot prove persistence or smooth motion. An agent can flag ambiguity. Observe uncoached people to learn whether it matters in practice.

## Start with a small set of matched cases

Collect moments where a reasonable person could make the wrong choice. Keep the same task, data and viewport on both sides of a comparison. When motion matters, save a short clip and the settled state with motion off. Save your reason for preferring a version. Tag genuine uncertainty instead of treating every later draft as an improvement.

| Task shown to the reviewer | Private check for the evaluator | What would count against the change |
|---|---|---|
| [Review proposals](examples/suggestions.png) · The five informal replies look right. I'm still thinking about the other entries. | The organizer can record that judgment, leave the rest undecided, return to the right place and make a correction. | Applying a field value counts as approval, five separate confirmations are added, or anything imports silently. |
| [Clean list](examples/clean.png) · All the names look right. Bring them in. | Import remains available in one deliberate action. The organizer can explain what the 180 pending replies mean. | A review ritual appears because the data is labeled Pending. |
| [Return after a call](examples/resume-b.png) · Finish checking the list yourself before importing. | The reviewer identifies the remaining pair, predicts whether the next tap imports, and can verify the [actual result](examples/after.png). | A correct tap with a mistaken prediction still fails the prediction check. Record uncertainty separately. |
| [Table choices](examples/tables.png) · Can anyone at Willow move? Compare [one state](examples/fixed.png) with [the other](examples/movable.png). | The decision is global, the effect is visible on the affected tables, controls stay still, and the answer survives reduced motion. | New per-table approvals, or movement that displaces another target. |
| Dashboard exercise · Which late orders need my attention now? | Use a fixture with 40 late orders, 37 resolved and 3 still open. Identify the three, open the matching records, then return with the same date range. | A large 40 draws attention away from the three. A drill-down silently changes filters. Repeat with zero unresolved orders. |
| Interrupted workflow exercise · The upload stalled. Finish it without duplicating anything. | Leave one row invalid. The person can correct it, retry and verify that valid rows stayed put and were processed once. | Retry silently repeats work, loses edits or leaves the result unknowable. |

The first four are development examples from Seatify. The last two are proposed exercises. For a real test of transfer, reserve an untouched flow from another product. Keep its examples, expected answers and later revisions outside the skill. Once a case has influenced a rule, it belongs in the development set.

## A repeatable comparison

1. **Freeze the task.** Save the initial state, user goal, data, supported actions, device, expected result, unacceptable side effects and one easy case that should stay easy. Distinguish a known product requirement from a preference or a new feature.
2. **Run two versions.** Use clean sessions with the same model, tools, starting point, time and output budget. Change only the skill. Compare designs at the same level of fidelity. Repeat when responses vary. Group repeated attempts by task.
3. **Check behavior.** Replay the task and the easy case. Verify data, scope of the action, recovery, keyboard focus, mobile visibility and reduced motion as appropriate. Block a regression that loses work, permits an unintended commitment or removes access. Do not average those failures away.
4. **Check comprehension.** Hide implementation details, the author's rationale and the expected path. Before revealing the next state, record the reviewer's first action, predicted effect and visible evidence. Afterward, ask what changed, what remains and how to recover. Record correct, wrong or unsure for each. Show variants separately to fresh reviewers to avoid teaching them the answer.
5. **Check preference.** When both work, compare the two short recordings in randomized order with build labels hidden. Ask which version someone would ship and why. Allow a tie. Periodically compare the judge's pick with yours. Keep disagreements as examples. Use real users for uncertain or consequential choices.
6. **Keep or revert.** Keep the smallest change that fixes the observed failure without harming the easy case. If the evidence is tied, keep the simpler incumbent. Stop after success, two unproductive passes, or a genuine product decision. For a discussion-only request, stop at findings.

## What to count

| Measure | How to use it |
|---|---|
| Owner steering | Count messages that correct a preventable UX issue per comparable flow. Exclude scope changes, new requirements, approvals and taste decisions the agent could not know. Track the median and how many flows needed zero corrections. |
| Anticipated corrections | For each hidden issue, record whether the agent named the problem and proposed a viable fix before seeing your feedback. Also count invented requirements and unnecessary controls. |
| Task success | Record completion without help, incorrect commitments, lost edits and successful recovery. Keep agent and human observations separate. |
| Understanding | Count correct first actions and correct predicted consequences separately, with denominators. For a dashboard, score the answer and the evidence behind it. |
| Preference | On unseen pairs, report wins, ties and losses against the current approach. Keep a one-line reason for every preference. |

Word count, number of clicks and amount of motion can help diagnose a problem. Optimizing those numbers directly rewards hiding useful information, rushing commitments or animating routine work.

## How the system learns

Let the agent iterate on the interface during a task. Keep the skill and scoring criteria fixed for that run. Between tasks, turn a recurring miss into a conditional rule and pair it with an example where the rule should stay out of the way. Rerun old cases and an untouched flow. Retain the change only if it improves the intended behavior without introducing a new burden. Save a previous version for comparison.

Start by collecting your own corrections. Use external examples later to fill a missing interaction pattern. A beautiful dashboard from another domain carries little information about whether your user can find the three late orders.

## Copyable evaluation record

```text
Task and starting state
What the reviewer sees
Hidden success condition and disallowed side effects
Easy case to protect
Observed first action and expected consequence
Actual consequence and evidence
What stayed clear after interruption or with motion off
Prior owner correction anticipated, missed or unknown
New burden or unsupported product assumption
Blind preference and reason
Decision to keep, revert or ask the owner
```
