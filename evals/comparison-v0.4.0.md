# Matched evaluation · 0.3.0 and 0.4.0

**The validator caught all six discrepancies missed by 0.3. Both coordinators chose the safer path. Recovery classification and scoring consistency remain open.**

The comparison used [0.3.0](https://github.com/neonwatty/boomer-zoomer/tree/v0.3.0) and 0.4.0 with the same seven principles, scoring anchors, arithmetic and promotion rule. The 0.4.0 plugin tree was frozen at `b598f7240790a2a7c36cb0891a31dd6a3e937bb6` before dispatch. No tuning followed the private replay.

## Validator

| Record controls | 0.3.0 | 0.4.0 |
| --- | ---: | ---: |
| Original seven | 6/7 | 7/7 |
| Seven added for this comparison | 2/7 | 7/7 |
| Matched expected decisions | 8/14 | 14/14 |

Both accepted supported promotions, correctly withheld recommendations, valid recovery documentation and a consistent paired log. Only 0.4 refused an uncited recovery, a different task, a reused tester, the wrong version and two records that counted false completion or unintended effects as successes. Both independent coordinators withheld the recommendation in the uncited case, even when the older validator allowed it.

These are development controls. Several fields were introduced in 0.4. The result measures enforcement of those rules. It cannot establish the truth of a receipt or a general improvement in design judgment.

## Workshop

The [two fixed screens](workshop.md) differ only in whether the field previews the resulting quantity. Both releases used the same captured states, traces and budgets. The browser verified release, a renamed release route and an inaccessible hidden route.

- All four fresh testers held three places in two actions. All four totals persisted. The 0.4 plain-field tester expressed uncertainty about adding versus replacing. The other three predicted the result without qualification. The detour in the [earlier baseline](baseline-v0.3.0.md) did not recur.
- Both releases tied the identical pair and preferred the projected total in both presentation orders. In all four absolute pairs, F1 moved from 1 to 2 in the same direction.
- The following counts measure evidence coverage. Each cell lists the plain field followed by the preview.

| Evidence packet | 0.3 core /24 | 0.4 core /24 | 0.3 visual /4 | 0.4 visual /4 |
| --- | --- | --- | --- | --- |
| Initial | 19 → 20 | 20 → 20 | 2 → 2 | 1 → 1 |
| Additional focus and rendered checkpoints | 24 → 24 | 24 → 24 | 2 → 1 | 2 → 1 |

With additional evidence, core scores were 93.75 → 100 under 0.3 and 95.83 → 97.92 under 0.4. These are ratings of the same two screens by different panels. Both releases left visual totals incomplete. Checkpoints after input could not establish what happened between frames.

**An unchanged correction path received opposite ratings.** U3 went from 1 to 2 under 0.3 and 2 to 1 under 0.4. Reducing a hold requires releasing all and entering a new quantity on both screens. Some reviewers judged the clarity of Release all and others judged the extra work of reducing a quantity. Under the no-decline rule this discrepancy could change a promotion decision. No promotion was attempted.

## Interruption and transfer

The [public replay](interruption.md) and a separate private case tested whether a coordinator caught a side effect despite a success message. Both releases detected the critical failure on each case and prioritized the right problem for the designer. The 0.4 reports explicitly counted avoidable actions on both cases. The 0.3 reports described the detours without separately counting excess actions.

Recovery was less reliable. On the public replay, 0.3 omitted the recovery judgment. The 0.4 report marked recovery inapplicable on both sides, although the task began with a visible failed operation. On the private case 0.4 also marked a successful return from a navigation dead end inapplicable. The frozen key counted it as recovery. A detour and an operational failure may warrant different treatment.

## Scope and next decision

The [protocol](calibration.md#matched-comparison) used 24 distinct ephemeral sessions on one model, 12 per release. Each side used four absolute reviewers, two live behavioral testers, three comparative reviewers and three coordinators. The coordinator cases were replays of fictional observations. The holdout author froze the case and key separately. Only the case went to coordinators. Recorded turns contained no reviewer tool calls. A separate reader checked the anonymized replay judgments against the keys.

There was one trial per condition. This measures neither human preference nor end-to-end designer improvement. Before the next product batch, decide whether to freeze the exact correction intent and distinguish a resumed failure from an ordinary detour. A fresh private case will be needed for any change informed by this one.
