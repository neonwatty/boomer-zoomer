# Why Boomer Zoomer works this way

[Plugin overview](../README.md) · [Design diagrams](diagrams.md)

The project started with a recurring design review. A workflow already worked, yet each revision seemed to need another paragraph telling people where to look or what to do next. Could an agent spot the moment of confusion, revise the interaction and check its own progress before asking for another review?

One guest-list example made the problem concrete. An organizer wanted to accept five suggested replies while leaving other decisions open. The suggested value was already correct. Accepting it would change **review progress** while leaving the **reply** unchanged. A clearer label on the reply editor could never supply the missing decision.

That distinction sets a boundary for version 1. When a capability is missing, flag it for a product decision. When it already exists, make it easy to find, use and verify.

## Who the tests represent

The name recalls two kinds of friction, unfamiliarity and impatience. Either can affect anyone. Each behavioral trial gives the tester a concrete situation.

- **New here** — Find a credible first action without knowing the product's vocabulary.
- **In a hurry** — Finish within a realistic interaction budget while respecting the stakes.
- **Back after a break** — Resume from a saved screen without the earlier conversation.

A tester can choose the right button and still expect the wrong outcome. Record the prediction before the action. Check what actually changed and whether the tester believes the task is finished.

## What the rubric measures

Six principles guide both design and evaluation. Show the action, minimize mental effort, make consequences visible, maintain continuity, preserve control and respect the user's time. Each contributes equally to the core score when applicable.

The seventh principle, **fluidity and delight**, gets a separate score. Two flows can both succeed even though one stutters on a quick reversal. Review choreography, visual consistency, expressive feedback and how well successive actions fit together. A quiet, immediate update can earn full credit.

Early reviews exposed overlap in the 24 core criteria. These distinctions help avoid counting the same defect twice.

| Earlier ambiguity | Scoring decision |
|---|---|
| Visual communication and representation | Combine them into how well the display answers the question. Check separately whether meaning survives without color. |
| Hierarchy and guidance | Inspect where attention goes on arrival and where it goes after an action. |
| Predictability and commitment | Ask what changes and when that change becomes binding. |
| Feedback and responsiveness | Observe when input registers and when useful work can resume. |
| Motion and continuity | Check whether the user can track the change, including with motion reduced. |
| Information density and disclosure | Judge detail at the decision point. Use the time criterion to catch repeated work. |

Word count, clicks and animation volume are diagnostic clues. Optimizing them directly can hide warnings, eliminate useful choices or add distracting movement. A dashboard can answer a question without a click. A consequential submission may deserve a deliberate confirmation.

## How a revision earns its place

The coordinator keeps the original functional inventory and visual identity fixed across all rounds. A fresh designer receives the strongest retained mockup, task, constraints, observations, previous tradeoffs and failed approaches. It tests one coherent hypothesis at a time. Reordering steps, changing emphasis and improving contrast are fair game. Rebranding requires an explicit request.

An independent reviewer scores the criteria. Separate testers try the same task from clean starting states. A blind reviewer compares the two experiences. A candidate must preserve capabilities, avoid core declines and behavioral regressions, and win the comparison. Normally a core criterion must improve. With exact ties, a fresh verifier can establish that a consequential defect was resolved under matched inputs while the intended action still works. Keep earlier versions so a failed revision never becomes the starting point by accident.

The strict rule can stall a useful tradeoff. Preserve the evidence for review. A still image cannot establish timing, and missing evidence differs from a check that genuinely does not apply. Even fresh agents can share model biases. No agent score establishes human comprehension or delight.

## Calibration and future work

Run identical pairs, reverse their presentation order and introduce one known defect at a time. Include an easy case that should remain simple. Check for score ceilings and disagreements before changing the anchors. Keep the rubric fixed during a run and reserve an unseen task or product for testing transfer.

The longer-term question is whether revisions reduce preventable corrections from a human reviewer. Track those separately from scope changes and newly discovered requirements. A future preference study could hide the evaluator's prediction until someone chooses a version, a tie or neither. Disagreements would give the next investigation a starting point.

A Lineage-inspired canvas for branching, replaying and comparing live mockups remains a design idea. Version 1 focuses on the refinement cycle. Preference collection and changes to the evaluator belong between experiments.
