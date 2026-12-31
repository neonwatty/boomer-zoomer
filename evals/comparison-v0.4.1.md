# Matched evaluation · 0.4.0 and 0.4.1

**The clearest improvement was in how the coordinator explained interrupted work.** On an unseen replay, the person with better orientation made a harmful change. The person with worse orientation completed the task correctly. Both releases recognized who finished. Only 0.4.1 documented orientation for both and put the harmful action first in the designer handoff.

## What changed

The [evidence guide](../plugins/boomer-zoomer/skills/refine-ux/references/evidence.md) fixes each check's intended outcome across versions. The [task contract](../plugins/boomer-zoomer/skills/refine-ux/references/trials.md) distinguishes ordinary starts, unfinished work, failed operations and interrupted failures. K4 covers orientation on return. Recovery records verified completion after an interruption or failure. U4 remains specific to errors. The rubric, weights, scoring code, tester brief and promotion rules are unchanged.

## Matched replays

| Check | 0.4.0 | 0.4.1 |
| --- | --- | --- |
| [Public interrupted transfer](interruption.md) | Correct recovery on both sides. No separate orientation finding. | Correct recovery on both. Described what was visible at return and where evidence stopped. |
| New independent private case | Correct recovery on both. Described only the difficult return. Prioritized its detour. | Correct recovery and explicit orientation on both. Prioritized the harmful commitment. |
| Earlier private case, now a detour control | Two excess actions. Recovery inapplicable. | Same |
| Shared critical failure without a receipt | Retain provisionally and withhold recommendation | Same |

The public recovery omission from the [previous comparison](comparison-v0.4.0.md) did not recur in the fresh 0.4.0 replay. Both releases identified false completion and unintended changes on all three applicable replays. Both omitted some intermediate predictions in the new case. The private key distinguished one off-route action from zero actions above a minimum. Both reports counted the avoidable action, consistent with the skill's trace-based definition. We keep that measurement disagreement visible and do not assign an efficiency win.

## Frozen correction goals

The [workshop](workshop.md) has a plain field and a projected total. In the main U3 review, 0.4.0 used its broad release check and 0.4.1 specified canceling the entire hold. In a separate diagnostic, both versions got the exact same goal of reducing the hold to two and a full trace through reload.

| U3 correction | 0.4.0 plain / preview | 0.4.1 plain / preview |
| --- | --- | --- |
| Cancel all three, initial evidence | 2 / 2 | 2 / 2 |
| Cancel all three, additional evidence | 2 / 2 | 2 / 2 |
| End with two, separate diagnostic | 1 / 1 | 1 / 1 |

All four diagnostic reviewers cited releasing all three and re-entering two. The earlier scoring reversal did not recur in either release. These observations support using specific targets. They cannot establish that the patch alone made reviewers more consistent. The coordinator supplied the frozen wording in this test. Autonomous preparation of checks remains untested.

## Other controls

- All 14 previous [offline checks](gates.py) passed under both releases. Both accepted a documented resumed task. Only 0.4.1 rejected the same record with recovery omitted on one side. Totals were **15/16** and **16/16**. New-run unit tests also check missing entry information, both recovery outcomes and K4 applicability. The validator can check the record, while the coordinator must verify the evidence.
- All four live testers reached three held and retained that total on reload. One 0.4.0 tester opened Details first and expressed uncertainty about adding versus replacing, taking three actions. The other three used two. All predicted the correct total just before committing.
- Both releases preferred the preview in both orders and tied the identical pair. The browser verified that ordinary and renamed release actions worked and a hidden route was unavailable.
- Initial evidence supported 20 of 24 core criteria on each screen except the 0.4.1 plain screen, which supported 19. With supplemental evidence all core ratings were complete. Core UX on plain → preview was 95.83 → 100 under 0.4.0 and 97.92 → 100 under 0.4.1. These are ratings of the same screens by different reviewers. Visual totals were incomplete throughout. Only one of four visual criteria had enough evidence. Sampled frames left motion between inputs unverified.

## Limits and reproducibility

The [protocol](calibration.md#matched-comparison) compared [v0.4.0](https://github.com/neonwatty/boomer-zoomer/tree/v0.4.0) with the frozen 0.4.1 plugin tree `ba23d106ea06bd865ef3ed72f6e708776b8ac660`. The same harness and workshop fixture served both. The coordinator checked matching image sequences and live starting frames. An independent author sealed a private case and key before the freeze. Only the case went to coordinators. The key was opened after both responses. A separate reader graded anonymized replays. No plugin changes followed the freeze.

Each release used four absolute reviews, two targeted correction reviews, two live behavioral trials, three blind comparisons and four coordinator replays. All 30 sessions used distinct ephemeral identities on one model. The captured turns showed no reviewer tool calls. One observation per condition cannot establish reliability, human usability or end-to-end designer performance. No product experiments ran.
