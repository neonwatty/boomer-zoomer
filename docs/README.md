# Design notebook

[Repository home](../README.md) · [Current skill](../plugins/boomer-zoomer/skills/refine-ux/SKILL.md) · [Seven diagrams](diagrams.md)

The underlying question is whether an agent can find and fix a confusing interaction before a human has to explain it again. The [design notes](design-notes.md) trace the approach and the [diagrams](diagrams.md) show how the original feedback loop evolved into the current protocol.

## Current reference

- [How to verify the product before redesigning](../plugins/boomer-zoomer/skills/refine-ux/references/product-familiarity.md)
- [Run record and decision validation](../plugins/boomer-zoomer/skills/refine-ux/references/run-record.md)
- [Experiments and release checks](experiments.md)
- [Private regression replays, interaction variation and prediction evidence in 0.7](../evals/comparison-v0.7.0.md)
- [Verified fixes, task planning and review navigation in 0.6](../evals/comparison-v0.6.0.md)
- [Designer handoff and theme boundaries](../plugins/boomer-zoomer/skills/refine-ux/references/designer.md)
- [Seven principles and all 28 scoring anchors](../plugins/boomer-zoomer/skills/refine-ux/references/rubric.md)
- [Independent evaluation, functional checks and promotion](../plugins/boomer-zoomer/skills/refine-ux/references/evaluation.md)
- [Instructions for the uncoached tester](../plugins/boomer-zoomer/skills/refine-ux/references/behavioral.md)
- [How the coordinator presents the iteration history](../plugins/boomer-zoomer/skills/refine-ux/references/review.md)

## Experiments and interactive sketches

Open the HTML examples in a browser from a local checkout. The sample records are fictional. All examples run locally. The two sketches keep their choices only while the page is open.

| Example | Question |
|---|---|
| [Seatify pilot and exact prompts](pilot/seatify.md) | Can an agent anticipate a missing review action? |
| [Before and after a tap](../examples/comparisons/seatify-ux-prediction.html) | Can a reviewer predict what happens after choosing the right button? |
| [Blind comparison sketch](../examples/comparisons/ux-comparison-sketch.html) | Which of two ways to move a task feels better? The revealed prediction is scripted. |
| [Workshop trial](../examples/workshop/README.md) | What should a fresh designer keep and what should it change? |
| [Workshop iteration slider](../examples/workshop/review.html) | Can you see what changed and try the same action in all three versions? |

The comparison canvas and personal preference collection remain ideas for later work. The plugin does not collect votes or train a model.

## Early drafts

These documents record the design process. Follow the current references above for a live run.

1. [First skill draft](pilot/skill-draft.md)
2. [Running a small evaluation and recording feedback](pilot/run-the-eval.md)
3. [Six-principle scoring draft](pilot/rubric-draft.md)
4. [Behavioral tester draft](pilot/tester-draft.md)
5. [Evaluation protocol and scoring disagreement](pilot/evaluation-protocol.md)
