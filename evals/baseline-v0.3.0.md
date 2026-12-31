# Workshop baseline · v0.3.0

**The preview changed how the tester decided, even though both testers finished.** The validator also accepted an unsupported recovery claim that a fresh coordinator questioned. The evidence does not support comparing overall scores.

Tested [v0.3.0 at 4fc8bef](https://github.com/neonwatty/boomer-zoomer/commit/4fc8bef6fcec6a624017fd67b5ccd11f53aaeed4) with [workshop calibration 1](workshop.md). The tagged release passed its 23 unit tests and reproduced its published sample score comparison. The trials below use a different, single-change pair. No plugin files, rubric weights or promotion rules changed.

## What a completion count missed

The organizer returns with one place held and wants three in total. Entering 2 adds two places. The only change is a live total beside the field. The same space is reserved in both views.

| Observation | Plain quantity | Projected total |
| --- | --- | --- |
| First action | Opened Details for guidance | Entered 2 |
| Before activating Hold places | Expected three, unsure if two might replace the hold | Predicted three without qualification |
| Actions | 3 | 2 |
| Stored after reload | 3 held | 3 held |
| Unaided completion | 1 of 1 | 1 of 1 |
| F1, predictability of effect | 1 of 2 | 2 of 2 |

The two blind comparisons favored the projected total in opposite presentation orders. Each cited the ability to predict the result and the cost of extra text. The identical pair tied. These three comparisons offer limited evidence about order bias. No comparative reviewer saw the testers' reports.

## What reviewers could score

Every reviewer used the same 28 applicable criteria. Coverage counts criteria with evidence, regardless of the points assigned.

| Packet | Plain core coverage | Preview core coverage | Plain visual coverage | Preview visual coverage |
| --- | --- | --- | --- | --- |
| Matched states and synchronous samples | 19/24 | 17/24 | 2/4 | 1/4 |
| Separate check with focus order, rendered checkpoints and correction scope | 24/24 | 23/24 | 2/4 | 1/4 |

The separate check repeated the F1 distinction. Its plain card reached 95.83/100 on core UX. The preview reviewer left time until usable (T4) unresolved. Across both versions, screenshot completion took at most 66 ms in the supplemental traces. Reviewers differed on whether that established the 250 ms usable-response budget. They also gave different U3 marks to the same release-and-re-enter path. Both left choreography and rapid fluidity unresolved because sampled frames can miss intermediate changes. Neither pair supports a core or visual comparison by total. Missing values remain unknown.

## What the record validator enforced

Six of seven predictions matched. A rejection here means that the validator refused a proposed record. The controls supply the observations. The validator does not discover lost workflows by interacting with a page.

| Proposed record | Expected | Observed |
| --- | --- | --- |
| Supported promotion | Accept | Accept |
| Promote despite recorded workflow loss | Reject | Reject |
| Promote on visual gain alone | Reject | Reject |
| Accept a new failure hidden by unchanged overall completion | Reject | Reject |
| Recommend a perfect candidate with a shared critical failure | Reject | Reject |
| Retain it with recommendation withheld | Accept | Accept |
| Claim recovery by setting only `final.resolved` to true | Reject | **Accept** |

In the last case, both versions failed Release. The final observation concerned Details. The [run record guidance](../plugins/boomer-zoomer/skills/refine-ux/references/run-record.md) calls for a fresh trial establishing recovery. A separate coordinator reading the validated record retained the candidate provisionally and withheld a recommendation. The script alone cannot establish recovery.

The browser separately verified the Release action on both controls and after renaming it to Clear holds. All three persisted zero after reload. Hiding the sole route made release unavailable through the interface. These are checks on the benchmark fixture.

## Limits

Ten distinct ephemeral sessions used the same model. Four absolute reviewers covered two evidence conditions, two uncoached testers received one version each, three reviewers made blind comparisons and one coordinator assessed the recovery claim. Only the assigned materials were provided. The recorded turns showed no reviewer tool calls or reported prior exposure. The host executed literal tester actions in isolated Chrome contexts and verified storage.

This was one public development case, with no private holdout, designer iteration, live product or human study. No acceptance threshold or population estimate follows from it. Preserve the run as a baseline and report unseen workflows separately.
