# Refine UX · Scoring anchors

**Version 1.0 · A reviewer reference.** Use the six core dimensions for usability. Report the seventh separately as **Visual design & fluidity**. Designers may consult the anchors when interpreting earlier observations. Behavioral and comparative reviewers do not receive this file.

Evaluate one named task in a particular context. A successful dashboard task might end with a correct answer and no clicks. A successful workflow might require multiple deliberate decisions. Judge whether the design serves that task.

## Before scoring

The coordinator fixes the task, initial data, reference outcome, applicable checks, states, viewports and evidence required before seeing revisions. Use the same checks on both versions. Include at least one easy case and one meaningful exception when the product supports them.

- **0** — Observed failure or misleading evidence.
- **1** — A usable path with specific, observed friction. Identify the workaround or extra inference.
- **2** — Direct evidence for the intended behavior. Explain which visible cue or interaction earns it.
- **?** — Evidence missing. Name the next observation needed. A still image cannot prove response time, keyboard behavior or a transition.
- **N/A** — The original task has no such behavior. Document why before the comparison. A missing feature in the revision cannot turn into N/A.

The anchors below take precedence over a general impression. Keep concise labels, meaningful explanations and necessary warnings. Award no points merely for fewer words, more motion or a particular visual style.

## 1. Show, don't tell

Can someone read the interface and discover how to act? Observe the initial state and the visible affordances before showing a solution.

| ID | Criterion | 0 | 1 | 2 |
|---|---|---|---|---|
| S1 | Discoverable controls | No credible target, or a false target dominates. | The intended target looks ambiguous and requires probing. | The intended control looks actionable in the relevant state. |
| S2 | Representation fits the question | The display suggests the wrong answer or obscures an essential distinction. | The answer needs manual translation, arithmetic or a separate legend lookup. | Arrangement, labels and units support the intended comparison or answer directly. |
| S3 | Independence from instructions | Routine operation requires a tutorial or outside explanation. | The person must read procedural copy to operate an otherwise visible control. | The control, short label or example makes the operation clear. Supporting explanation remains optional. |
| S4 | Meaning without color | A meaningful state can only be distinguished by hue. | A second cue exists but its meaning requires inference or lookup. | Text, position, shape or symbol identifies the state without hue. |

**Boundary.** S1 asks where to act. S3 asks how the control works. S2 concerns the meaning of the data. S4 tests a specific visual dependency. Do not charge all four for an unfamiliar icon.

## 2. Minimize cognitive effort

What has to be held in mind at the decision point?

| ID | Criterion | 0 | 1 | 2 |
|---|---|---|---|---|
| C1 | Initial priority | The display directs attention to the wrong task or hides the urgent issue. | The right starting point competes with unrelated, equally prominent elements. | Initial emphasis matches the user's question, comparison or first decision. |
| C2 | Understandable alternatives | Options are indistinguishable or force a guess about how they differ. | Differences can be worked out by decoding wording or opening options in turn. | Meaningful differences between alternatives are directly comparable. |
| C3 | Detail at the right time | Irrelevant complexity obscures the task, or a decision-critical fact is concealed. | The user must sift through secondary content or open an extra layer for a routine fact. | Needed detail is present when relevant and occasional detail is easy to reveal. |
| C4 | Recognition over recall | A required earlier value or choice must be remembered or written down. | It can be retrieved by leaving the decision and returning. | The relevant source, earlier choice or reference is available at the decision. |

**Boundary.** C2 compares current alternatives. C4 concerns information carried from elsewhere. A dense operations table can score 2 for C3 if the visible details all support the decision.

## 3. Make consequences visible

Separate the prediction before acting, acknowledgment at activation, affected object and settled result.

| ID | Criterion | 0 | 1 | 2 |
|---|---|---|---|---|
| F1 | Predictable effect and scope | The action suggests the wrong change, target or quantity. | The change is apparent but its scope needs a guess or lookup. | Before acting, the user can tell what will change and which records it affects. |
| F2 | Acknowledgment | There is no visible response or the interface falsely implies success. | A response appears after an unexplained pause or leaves it unclear whether input registered. | The input is acknowledged promptly through a visible result or a truthful pending state. |
| F3 | Link to affected objects | The effect cannot be connected to the target or the signals conflict. | The link is inferred from adjacency or a general rule in a separate area. | The object shows the effect, or a shared label or container explicitly binds the effect to the complete set and the object's membership is visible. |
| F4 | Settled result | The result disappears, is stale but looks current, or contradicts the actual state. | The result can only be verified by reopening, searching or recalculating. | The correct state is readable after transient feedback ends, including empty or partial results where relevant. |

**Boundary.** F1 asks what changes. U1 asks when it becomes binding. F2 measures acknowledgment. T4 measures when useful work can continue. For F3, a nearby general explanation alone is insufficient for 2. A single clear group label can earn full credit without repeated row badges.

## 4. Maintain continuity

Follow what happens during a change, at the next decision and on return. Use live interaction or recordings where needed.

| ID | Criterion | 0 | 1 | 2 |
|---|---|---|---|---|
| K1 | Target stability | The next intended target is displaced out of reach or a different action takes its place. | The target stays visible but an unexpected shift forces reacquisition. | Controls remain anchored or move predictably without disrupting the next interaction. |
| K2 | Tracking a change | The object or relationship is lost in the transition. | The user must search for it afterward, or can follow it only with animation enabled. | Position, persistent highlighting or meaningful movement makes the change traceable, including with reduced motion. |
| K3 | Handoff to the next step | Attention or keyboard focus lands at a dead end, wrong action or apparently unfinished state. | The next step or completion is discoverable through extra scanning, scrolling or tabbing. | The next relevant target or clear completion is naturally in view and reachable in a logical focus order. |
| K4 | Orientation on return | After an interruption the user cannot determine where they were or what remains. | The user can reconstruct progress by inspecting several places. | Returning reveals the current scope, position and remaining work or completion. |

**Boundary.** C1 concerns entry. K3 concerns the handoff after an action. K1 concerns controls that should stay put. K2 concerns an object or relationship that changes. A stable layout can earn 2 without movement.

## 5. Preserve control

Check the product's existing commitments, exceptions, corrections and recovery paths. Test these on safe examples.

| ID | Criterion | 0 | 1 | 2 |
|---|---|---|---|---|
| U1 | Commitment boundary | A draft looks final, a proposal looks accepted, or a binding action comes as a surprise. | A user must infer commitment from surrounding copy or another screen. | The distinction between proposed, edited and committed states is clear at the point of decision. |
| U2 | Agency and exceptions | A supported choice seems impossible or the UI implies a false all-or-nothing decision. | The alternative exists behind an obscure detour. | The user can choose the intended scope or override a default without disturbing unrelated choices. |
| U3 | Correction or safe exit | No usable correction is apparent, or the user is trapped before a binding action. | A supported correction requires retracing steps or finding a remote control. | The available edit, undo or exit is clear where needed and its effect is predictable. |
| U4 | Recovery from failure | An error leaves the user stuck, misdirected or uncertain whether retry duplicates work. | A safe recovery exists but needs diagnosis, search or a detour. | The problem and a safe next action are clear, with completed work accounted for. |

**Boundary.** U3 tests changing one's mind after a valid action. U4 tests failure or invalid input. Never assume committed work can be undone. Where an action is intentionally irreversible, evaluate the available escape before commitment. A genuinely removed capability fails the functional gate.

## 6. Respect the user's time

Measure effort against a task with the same outcome and obligations. Necessary review, validation and confirmation do not count as waste.

| ID | Criterion | 0 | 1 | 2 |
|---|---|---|---|---|
| T1 | Path overhead | Repeated navigation or a forced detour dominates the chosen path. | At least one avoidable step contributes no new decision, safeguard or information. | Each required step advances the goal or protects a real constraint. |
| T2 | Easy case | An all-clear case must go through irrelevant decisions or exceptional handling. | A shortcut exists but is obscure or appears only after starting unnecessary work. | When defaults are suitable, the user can finish directly with required safeguards. |
| T3 | Repeated work | Previously supplied data or an identical supported action must be repeated across the task. | Some effort is reused but routine re-entry or repetition remains. | Available information or work is reused, with individual exceptions preserved. |
| T4 | Time until usable | An avoidable wait exceeds the agreed task limit or blocks unrelated work. | A shorter, avoidable delay blocks progress within that limit. | The result is usable within the agreed expectation or useful work can continue immediately. |

**Boundary.** Score the chosen nontrivial route under T1, the distinct no-exception route under T2, and repeated input under T3. Do not count the same clicks three times. Measure T4 on comparable devices and data. Mock delays measure the designed waiting experience only.

## 7. Create a sense of fluidity and delight

Evaluate craft in the product's own visual language. A restrained administrative console can earn full marks. Play a single transition, then a short sequence at ordinary and brisk input speeds. Include reversal or interruption where supported, the reduced-motion path, and settled screens at the requested widths. Give specific evidence for the impression. Never infer human delight from an agent's reaction.

| ID | Criterion | 0 | 1 | 2 |
|---|---|---|---|---|
| D1 | Motion quality and choreography | Competing, abrupt or excessive movement pulls attention away from the action, or animation continues against reduced-motion preferences. | The change can be followed but timing, easing or sequencing makes one element feel disconnected. | A single action resolves in an intentional sequence. The affected element leads, supporting elements settle together, and reduced motion preserves the hierarchy. A clean instant change can qualify. |
| D2 | Visual craftsmanship and coherence | Conflicting typography, alignment, spacing or component treatments make related parts feel unrelated or unfinished. | The visual language mostly holds but one or more visible inconsistencies break the rhythm across states or widths. | Spacing, type, alignment, surfaces and state treatments form a coherent system even with long values, empty states and narrow screens. |
| D3 | Expressiveness of feedback | The tone or emphasis feels jarring or disproportionate, such as celebrating a routine edit or treating a recoverable issue like a catastrophe. | The response is accurate but interchangeable across unlike events or slightly overemphasized. | The response fits the action, object and stakes. Routine input stays quiet, meaningful milestones feel resolved, and corrections feel calm. Text or a subtle state change can suffice. |
| D4 | Perceived fluidity and polish | A sequence visibly flickers, snaps back, replays obsolete effects or piles up feedback during ordinary input. | Isolated actions look finished but chaining, reversing or repeating them exposes a visible seam, such as a flash or uneven reset. | Across the whole sequence, changes compose smoothly. New input supersedes obsolete effects and the UI settles cleanly at both normal and brisk pace. |

**Boundaries.** K2 asks whether the change is traceable. D1 examines the staging of one change. C1 asks where attention goes. D2 examines the consistency of the visual treatment. F2–F4 cover truth, linkage and persistence. D3 covers proportionality and tone. T4 measures actual blocking. D4 covers the transitions between successive actions. For example, an instant, correct, nonblocking undo can still flash an obsolete success banner on the way back. Cite that separate observation for D4.

Use N/A for D1 or D4 only when the task genuinely has no relevant transition or sequence, fixed across both versions. Missing playback for an applicable interaction earns **?**. Do not require extra animation, decoration, sounds, new branding or extra steps to earn these points.

## Scoring and evidence

1. Before generation, assign each applicable criterion a specific test moment and evidence source. Cover each consequential choice, including recovery and return. If several checks are preassigned to a criterion, retain them all and use the lowest supported score. Missing required evidence means **?**. Freeze checks across versions.
2. Record the criterion, task, state, observation, score and evidence location. Give a defect one primary home. Lower a second score only for an independently observable failure that could persist after fixing the first. If two tests cannot isolate a shared cause, record the secondary effect as a note.
3. For S, C, F, K, U and T, divide earned points by twice the applicable criterion count within each principle. Average the applicable fractions equally and multiply by 100. Round only for display. With all 24 core checks applicable the raw denominator is 48. D1–D4 have a separate subtotal, normally out of 8. Never add D to the core, use it to break ties or substitute it for evidence of usability.
4. Show the six subtotals, separate D subtotal, coverage and exclusions. Compare only identical applicability. An unresolved **?** in the core blocks score-based promotion. A **?** in D makes only D incomplete. If every check in a dimension is inapplicable, show N/A.
5. The composite is a summary of ordinal judgments. Keep the evidence and changes by criterion visible. Never compensate for a functional or critical accessibility regression with a higher score.

**Check for contradictions before submitting.** For every meaningful friction you report, cite its primary criterion and test moment. Apply the anchor, explain the direct evidence for retaining full credit, or flag a gap in the planned checks or rubric. Keep gaps visible even with a perfect score. Do not silently add checks or change anchors during a run.

Return one flat JSON object per version with all 28 IDs as keys (S1–S4, C1–C4, F1–F4, K1–K4, U1–U4, T1–T4, D1–D4). Use integer 0, 1, 2 or the exact strings "?" and "N/A". Keep the evidence for each ID separately. Never change applicability to fit the observed design.

### Worked boundary examples

A button labeled “Continue” could open a draft or send it. If the uncertainty concerns when the draft becomes binding, evaluate U1 at that choice. If the commitment is clear but the recipient is ambiguous, use F1. A visible, actionable button can still earn full S1. If the choice fell outside the planned checks, record the gap.

If two reviewers disagree about whether a global setting clearly applies to a named table, acknowledge the F3 disagreement. Have uncoached testers identify the policy for a specific guest. Check a state with the global control offscreen when relevant. Do not require a badge on every row merely to settle the score.

A dashboard immediately highlights a chosen region. The totals stay unchanged for eight seconds and give no indication that they belong to the old region. The first problem is stale data presented as current under F4. The filter has acknowledged the selection under F2. Score T4 separately only with a predeclared waiting expectation and observed blocking. If the dashboard also drops the date filter, verify that against the functional contract.
