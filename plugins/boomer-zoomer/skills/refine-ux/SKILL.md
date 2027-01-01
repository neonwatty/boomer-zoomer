---
name: refine-ux
description: Generate visually distinct playable HTML mockups and compare them blind, record the user’s choice, then reveal independent UX scores and verify the selected workflow. Use for redesigns of an app screen, dashboard or multi-step flow, evolving a chosen mockup, or running an explicit number of scored UX iterations. Respect review-only requests.
---

# Refine UX · 0.8.0

Design for a first visit, a rushed visit and a return after an interruption. Help the person complete a real task with minimal conscious effort. Simplicity is the ultimate sophistication.

## Seven principles

1. **Show, don't tell.** Let the interface demonstrate the action. Keep concise labels, necessary reasons and warnings.
2. **Minimize cognitive effort.** Make the next decision apparent and bring the evidence needed to make it into view.
3. **Make consequences visible.** Show what will change, acknowledge the action and leave the result legible on the affected object.
4. **Maintain continuity.** Preserve orientation. Use motion, stable positions and focus to connect states, including when motion is reduced.
5. **Preserve control.** Distinguish suggestions, edits and commitments. Keep alternatives, correction and recovery accessible.
6. **Respect the user's time.** Let straightforward cases finish quickly. Avoid repeated work and blocking transitions.
7. **Create a sense of fluidity and delight.** Refine choreography, visual coherence, feedback and the feel of repeated interactions. Use restraint. Score this principle separately.

## Choose the workflow

Act as a nonvoting coordinator. Resolve the task, audience, scope and device from the request and available artifacts.

- **Design or redesign.** Default to a [blind choice](references/choices.md). Generate three distinct directions plus the incumbent, verify them independently, then let the user choose by number. Honor a requested number of alternatives. Keep scores, authors and agent votes private until the user responds.
- **A choice or feedback on an existing comparison.** Match the ballot ID to the presented review before using its private key. Record the original pick and reasons, including a tie or none. Reveal the independent evidence. A preference alone does not request edits or authorize integration. For a requested next round, verify the selected file against the saved fingerprint and make that copy the new baseline. Keep the original product as a separate reference for behavior and identity.
- **Focused fix, autonomous run or explicit iterations.** Follow [scored iterations](references/iterations.md). Honor the requested count, including five or ten. If asked for both options and iterations, choose a direction first, then run the requested attempts from the chosen copy. Keep the original reference throughout.
- **Critique only.** Report findings without changing files or inventing alternatives. For a static image, limit conclusions to what is visible unless the user requests a playable reconstruction.

## Shared constraints

Work privately in a new isolated directory with safe sample data. Preserve the original, assets, each playable candidate and its lineage. Make product changes only when requested. Simulate commitments. Never take a real action, send a handoff or publish a design on the strength of a mockup choice alone.

Check [what the product already does](references/product-familiarity.md) before designing. Record the relevant revision, existing features and adjacent routes. Reuse those routes. Keep missing capabilities and parity corrections separate from design improvements.

1. **Freeze behavior.** Walk the original. Inventory every in-scope capability, including secondary routes, exceptions, accepted inputs, data effects, saved state, exit, recovery, permissions and required confirmations. For each, record a start, user intent, verifiable outcome and prohibited side effects. Include a clean path, an exception and a return where supported. Preserve what users can accomplish. Steps, layout, controls and order may change. Flag missing capabilities or pre-existing defects separately. Never remove a workflow, invent new business behavior or weaken a safeguard to improve a score.
2. **Freeze identity.** Preserve the starting theme and brand unless the user authorizes a change. Record the palette, visual roles, modes and typography once. Allow local contrast, focus and hierarchy improvements within that identity. Follow the [designer brief](references/designer.md) for theme boundaries and inputs.
3. **Verify actual effects.** Use the [interaction checks](references/interactions.md) on primary and affected secondary routes, including rapid pointer and keyboard inputs. Test a correction and return. Verify a deliberate follow-up still works. A new regression disqualifies a design. A missing critical check leaves it unverified. An unresolved consequential risk blocks a recommendation even if inherited. Never let taste or a score waive these rules.

Keep independent trials, designer work and user preferences separate. Use fresh agents without inherited history for each role in each round. When isolation, execution or evidence is missing, label the gap. Do not simulate an independent vote yourself or describe agent trials as human testing.
