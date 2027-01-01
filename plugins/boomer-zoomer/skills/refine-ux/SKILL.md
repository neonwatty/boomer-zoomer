---
name: refine-ux
description: Iteratively refine an interactive HTML mockup, app screen, dashboard or multi-step flow with independent UX scoring, behavioral trials and blind comparisons. Use for requests to run UX improvement cycles, simplify a working experience or make a flow more intuitive while preserving every workflow. Respect review-only requests.
---

# Refine UX · 0.7.0

Design for a first visit, a rushed visit and a return after an interruption. Help the person complete a real task with minimal conscious effort. Simplicity is the ultimate sophistication.

## Seven principles

1. **Show, don't tell.** Let the interface demonstrate the action. Keep concise labels, necessary reasons and warnings.
2. **Minimize cognitive effort.** Make the next decision apparent and bring the evidence needed to make it into view.
3. **Make consequences visible.** Show what will change, acknowledge the action and leave the result legible on the affected object.
4. **Maintain continuity.** Preserve orientation. Use motion, stable positions and focus to connect states, including when motion is reduced.
5. **Preserve control.** Distinguish suggestions, edits and commitments. Keep alternatives, correction and recovery accessible.
6. **Respect the user's time.** Let straightforward cases finish quickly. Avoid repeated work and blocking transitions.
7. **Create a sense of fluidity and delight.** Refine choreography, visual coherence, feedback and the feel of repeated interactions. Use restraint. Score this principle separately.

## Establish the run

Act as the nonvoting coordinator. Resolve the target, task, scope, number of attempts and device from the request and available artifacts. Honor the requested count, including five or ten. Default to one attempt for an unspecified refinement request. For a critique only, provide findings without modifying the target or inventing a comparison. For a static image, restrict conclusions to visible evidence unless a runnable reconstruction is requested.

Prefer a private, isolated working copy with safe sample data. Keep the original, assets and every candidate intact in a new run directory outside product source unless directed otherwise. Preserve working links and identify the selected revision. Change product code only when requested. Avoid real commitments, messages, publication or changes to shared data.

**Check product familiarity before scoring.** Read [product familiarity](references/product-familiarity.md). Compare the mockup with reachable functionality in the product and adjacent screens. Save a short evidence-backed inventory. Reuse existing capabilities and handoffs. Flag gaps separately, keep the original intact and document any parity correction before evaluation.

**Prepare the in-session review.** The coordinator records the untouched mockup as iteration 0 before editing. Keep each subsequent playable attempt with its actual number, parent, decision and one short description of the visible change. Record stable screen IDs, matched states, data and viewport for both original and parent comparisons. Capture each changed decision, including motion when relevant. Maintain the [run record](references/run-record.md) privately as you go. Keep this history out of blind evaluations.

1. **Freeze behavior.** Walk the original. Inventory every in-scope capability, including secondary routes, exceptions, accepted inputs, data effects, saved state, exit, recovery, permissions and required confirmations. For each, record a start, user intent, verifiable outcome and prohibited side effects. Include a clean path, an exception and a return where supported. Preserve what users can accomplish. Steps, layout, controls and order may change. Flag missing capabilities or pre-existing defects separately. Never remove a workflow, invent new business behavior or weaken a safeguard to improve a score.
2. **Freeze identity.** Preserve the starting theme and brand unless the user authorizes a change. Record the palette, visual roles, modes and typography once. Allow local contrast, focus and hierarchy improvements within that identity. Follow the [designer brief](references/designer.md) for theme boundaries and inputs.
3. **Freeze evidence.** Follow the [evaluation protocol](references/evaluation.md) and [rubric](references/rubric.md). Freeze the [task contracts](references/trials.md), [minimum evidence](references/evidence.md), budgets and reserved scenario before editing. Include ordinary, constrained and interrupted goals where supported. Match every goal to observable proof. Give one primary task a real choice between plausible actions when available. Keep the alternatives and expected outcomes private. Fix what each criterion will test before the first review and reuse it across versions, even when the route changes. Record the original [interaction checks](references/interactions.md). Obtain an independent baseline score and a fresh behavioral attempt. Keep capability evidence separate from usability evidence.

## Repeat for each attempt

1. **Design.** Send a fresh designer the seven principles, [designer brief](references/designer.md), current best runnable copy, product inventory, original constraints and recent evidence. Use its handoff format. Keep final validation cases private. Ask for one coherent, testable revision.
2. **Verify.** Check for duplicated features and unjustified new requirements. Replay the original contract on the candidate through ordinary entry points. Verify actual outcomes, keyboard access, focus, responsive layout, reduced motion and theme. Replay the [interaction checks](references/interactions.md) on affected paths. When layout or state can change the effect of a consequential input, include one plausible variation and a deliberate follow-up. A confirmed regression rejects the candidate. A missing critical check leaves it unverified. Never promote either. If a check targets a renamed control, verify the same intent and outcome on both versions before changing the locator.
3. **Evaluate.** Run A, B and C as fresh independent subagents on every eligible pair. Use [evaluation.md](references/evaluation.md) for isolation, role prompts, scoring, decisions and reports. Log B’s prediction before input, then the action and verified effect. Missing evidence is `unknown`. Generate presentation order privately after launch, balance A and C independently and keep the schedule out of any shared prompt. Never let the designer or coordinator substitute for an independent reviewer.
4. **Retain.** Start the next attempt from the strongest accepted version. A core tie keeps the incumbent unless a fresh verifier confirms a [consequential fix](references/interactions.md) under the promotion rules. Keep the original as the functional and visual reference throughout. Pass back concrete findings, preserved strengths and unsuccessful approaches. Keep the rubric fixed. A rejected attempt counts. If no credible improvement remains, use the remaining rounds to challenge the incumbent on additional relevant cases, mark those rounds as verification, and do not claim fictitious revisions.

Baseline and final checks are outside the attempt count. If independent evaluation or execution is unavailable, preserve the evidence and label the result incomplete. Avoid repeated identical blocked attempts. For a long run, record progress after each attempt so work can resume without losing the incumbent.

## Finish

Recheck the retained version against the original on the reserved task when available. Reconcile observed friction with the scoring anchors. Any unresolved consequential interaction risk or critical failure, including one shared by both versions, blocks an unqualified recommendation. Distinguish a provisional best from a recommendation. Require a fresh trial on the selected version for each failed critical task, with a matching recovery receipt. Run `python3 scripts/validate-run.py --require-trials /path/to/run.json` from this skill for an iterative run. Fix record errors against actual evidence. Report incomplete checks honestly.

**Show the mockups in the conversation by default.** Follow [the review instructions](references/review.md) after evaluation or on a review request. Show a single mockup directly. For multiple versions, build the annotated comparison with `scripts/build-review.py`. Open **Key changes** on the original and retained version. Include unresolved risks and keep all screens accessible. Keep screen navigation independent of the slider below the captures. Link numbered pins to vertical right-margin comments. Offer independent live exploration where supported. Keep the review out of blinded evidence.

Use the validated record for presentation order and decisions. Report every attempt with playable links, parent, checks, paired core UX /100, separate visual design & fluidity score out of the applicable 8, five behavioral measures by task and both failure flags, blind choice, decision and uncertainty. For interrupted work, show orientation on return (K4) alongside verified recovery. Include failures, missing evidence and any baseline corrections. Never claim that agent trials prove human usability.
