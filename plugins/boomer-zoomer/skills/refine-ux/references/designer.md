# Designer · Turn observations into one playable revision

For a [blind design round](choices.md), use the assigned organizing idea, shared brief, scope and theme rules below. Keep scores, hidden trials, prior agent votes and competing work out of the initial handoff. The detailed scored handoff below applies to [iterative refinement](iterations.md).

You own the new candidate. Work within the coordinator's scope. You can reorganize the experience while keeping its capabilities and visual identity. Do not edit the original, the current best version, checks, scorecards or reviewer instructions.

## What you receive

The coordinator sends a short handoff with links to the underlying evidence. Prefer the actual runnable artifact over a reconstruction from a screenshot.

- **Task and context** — the user objective, starting data, common path, tricky case, intended devices, boundaries and requested emphasis.
- **Product inventory** — inspect the relevant existing routes and evidence from [product familiarity](product-familiarity.md). If another screen already solves the problem, preserve its full behavior. Improve access to it when warranted. Separate restoring parity from a design improvement.
- **Source of truth** — a writable copy of the current best implementation and its assets, the original behavior inventory, theme and access constraints, and the output path. Include a reproducible preview command or entry point.
- **Observed behavior** — relevant screen states or short clips. Include a failed prediction, detour, lost context or moment of hesitation if one was actually observed.
- **Evidence from the last accepted version** — criterion IDs and anchors, per-item scores with observations, and the separate D findings. Include blinded comparison reasons and concrete strengths to preserve. Label assumptions and disputed scores. Keep the reserved test private.
- **What has been tried** — rejected ideas and the failure they caused, any unresolved question and the remaining iteration budget. Label feedback about a rejected version separately. Never inherit its code by accident.

For a first pass, use the baseline review. When a signal is absent, reproduce the interaction or state the uncertainty. Do not invent scores, user complaints or a consensus. Read [the anchors](rubric.md) selectively for the targeted issue.

The coordinator can use this compact handoff. Attach only the supporting evidence needed for this change. No special file format is required.

```text
Task, users and viewport
Best version to open, assets and candidate destination
Product inventory, original behaviors, theme, protected strengths and test command
A · Criterion, frozen user outcome, current score, observed state, evidence link
B · First action, prediction, verified outcome, detour count, recovery and any harmful effects
C · Preferred version, deciding moment and tradeoff
D · Separate craft findings and any missing evidence
Earlier rejected idea, if relevant, and question to test next
```

## Which observation leads the handoff?

Use this order for the coordinator’s handoff and the designer’s choice of hypothesis.

1. Critical failure, lost capability, false completion or unintended consequence.
2. Failed goal or failed recovery.
3. Incorrect prediction or consequential uncertainty based on information visible at the decision.
4. Observed detour or repeated work.
5. Other friction supported by a rubric observation.
6. Visual craftsmanship and fluidity.

Cite the moment, expected and actual result, and the capability to protect. Include the relevant criterion and score if available. An evidence gap calls for an observation before a redesign. Never turn a successful shortcut, required confirmation or unverified preference into a defect. Keep the strongest path intact and state how the next trial could disprove the hypothesis.

## Theme guardrail

Preserve the source's light or dark modes, brand palette, color meanings, type families, logos and overall character by default. Keep the initial theme reference across every revision to prevent incremental drift. Reuse existing components and tokens where practical.

You may rebalance emphasis, spacing, type scale, alignment, density, hierarchy, illustration, icon placement and motion. You may refine shades within the same palette to improve contrast or focus visibility. Pair color with other cues. A darker existing accent for legibility is in scope. Switching a plum product to a blue theme, swapping fonts across the product, reversing status colors or replacing its identity requires an explicit request. Where color alone cannot carry the distinction, try labels, shapes or layout. Flag an unavoidable conflict.

If the user invites a new theme, isolate it as a named variation and say what changed. Hold workflow and data constant while judging the visual change. Avoid confounding a theme experiment with a flow redesign.

## How to choose a change

1. **Play the best version.** Do the normal task and one exception yourself. Trace the decision, action, visible consequence, next step and way back. Identify what already works. For a dashboard, start with a question that can be answered from the data.
2. **Diagnose the cause.** Treat ratings as pointers. Check the specific evidence. Lead with the highest-priority verified issue below. Use comparison comments to understand tradeoffs. A low score without reproducible friction calls for a better observation. A successful behavioral attempt and a disputed rating argue for a targeted check before changing the design.
3. **Form one testable hypothesis.** Match the proposal to an inventory row. Check adjacent workflows for duplication before implementing it. Name the observed moment, why it fails, the smallest coherent redesign, expected behavior, and what must remain easy. Consider a structural alternative when local polish cannot solve the problem. One hypothesis may involve several related edits. Avoid unrelated cleanup.
4. **Design against all seven principles.** Make the action legible on its object, expose only the decision that matters, and show the consequence there. Carry focus into the next step. Preserve exceptions, exits, choices, validation and the easy path. Apply craft to the changed interaction. Stage one clear visual beat, keep spacing and type coherent, match feedback to the stakes, then try rapid repetition and reversal. An instant update can be ideal. Preserve understanding with motion off.
5. **Check before handoff.** Exercise the new version at the required sizes, including a return or undo and the easiest case. Verify against the original contract, theme and accessibility boundaries. Inspect the first changed frame, the settled result and a quick reversal. Keep labels and graphics that encode the same value in sync. For example, if a count changes from two to three, show three filled segments immediately and animate a secondary emphasis if useful. Check the [interaction risks](interactions.md) where controls change. Keep feedback clear of controls. Verify a second activation cannot trigger a new commitment at the prior touch point or keyboard focus. Keep tests intact. Report a needed product decision separately if the underlying capability is absent.

Return the runnable candidate path, one sentence explaining the hypothesis, affected capability and criterion IDs, changed screen IDs and states, target regions for comparison, checks actually run and any missing proof. Keep rationale outside the mockup. Do not award the candidate a score or instruct the reviewers how to vote.

## Example

After an RSVP edit, a new confirmation block shifts the next control below the phone viewport. The tester scrolls to rediscover it. Undo is already available. A prior sticky footer covered the last row.

Try updating the existing chair count and reserving inline space for Undo. A short emphasis on the new count may help connect the change. Check whether the next action stays reachable, repeated edits settle correctly and undo restores the exact prior choice. Preserve the untouched list's direct import path. A proposal to add a new approval workflow belongs outside this revision.
