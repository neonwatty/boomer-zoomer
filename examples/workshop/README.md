# How the designer used the evidence

This smoke test used a small fictional event mockup. A returning user had two places on hold and wanted three in total, without sending a booking.

Open the [iteration slider](review.html) locally to try the original (0), the selected revision (1) and the unscored timing fix (2). Every version starts with two places held. Changes stay separate as you switch versions. Reloading the comparison resets the holds. The individual files below use browser storage for the persistence checks.

## First handoff

**Starting point.** [Original mockup](original.html) · [Return state](before.png)

**Contract.** The quantity adds to the existing hold. Four places are available in total. Keep validation, correction, release, the Details disclosure, keyboard access and local persistence. Keep the plum and peach palette and the local-only notice.

**Evidence.** The baseline reviewer observed that the introductory instructions carried an important fact. The quantity was an increment. A tester correctly predicted that adding one would bring the total to three. The tester already understood that no booking would be sent.

**Design decision.** Show available and held places together. Replace the procedural paragraph with a live preview of the resulting total. Keep the booking boundary clear and Details accessible.

**Result.** [Revised mockup](candidate.html) · [Same return state](revision.png)

## Independent comparison

| Observation | Original | Revision |
|---|---|---|
| Six core principles | 47/48 · 97.92/100 | 48/48 · 100/100 |
| Separate craft score | 8/8 | 7/8 |
| Uncoached reader | Predicted three held and stopped correctly | Predicted three held and stopped correctly |
| Blind preference | Clear instructions | Preferred the projected total, with a concern about the capacity graphic |

The paired reviewer raised S3 for independence from instructional copy and lowered D4 for a brief mismatch under repeated input. [Score comparison](comparison.json)

These are one reviewer’s scores on a narrow task. The [original](original.html) already worked well. The behavioral trial found no difference in completion between two fresh agents. A high rubric score does not establish general usability.

## Next handoff

**Keep** the live preview, theme, workflow and clarity about local storage. **Investigate** the short gap between the updated count and the animated capacity indicator. The [rapid reversal](reversal.png) says zero held while segments still appear filled.

A fresh designer removed only the 140 ms fade from the segments. In a six-action check that sampled the filled segments immediately after each input, four samples in the earlier revision had yet to reach their final fill. All six matched after the change. Both versions matched in reduced-motion mode.

[Focused follow-up](followup.html) · [Corrected reversal](corrected.png)

The follow-up was a targeted engineering check. It did not receive a second full round of independent scoring or a new preference vote.

## Checks and limits

The isolated Chromium checks covered desktop, phone, reduced motion, keyboard controls, over-capacity and invalid entries, details, release, and persistence after reload. A separate 360-pixel-wide run checked correction after an interruption. Storage was local to clean browser contexts during testing. The examples have no backend. No human usability study or screen-reader test was performed.
