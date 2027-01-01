# Boomer Zoomer

A Codex plugin for choosing and refining interactive mockups. Compare three visibly different designs alongside the original. Pick a direction before seeing the independent review. Use the evidence to refine the chosen version and catch broken workflows.

> Use Boomer Zoomer’s `refine-ux` skill on this guest import mockup. Give me three distinct ways to organize the review. Preserve the existing workflows and brand. Let me choose before showing me the scores.

[Install](#install) · [Seven diagrams](docs/diagrams.md) · [Design notes and experiments](docs/README.md) · [Scoring anchors](plugins/boomer-zoomer/skills/refine-ux/references/rubric.md)

## What would the next tap do?

Two places are already on hold. You want three in total. The original asks you to read a paragraph to work out what entering **1** means. The revision previews the result beside the quantity field.

<p>
  <img src="examples/workshop/before.png" width="285" alt="Original workshop mockup with two held places and instructions above the quantity field">
  <img src="examples/workshop/revision.png" width="285" alt="Revised mockup showing the message With 1 more, you’d hold 3">
</p>

In this [workshop trial](examples/workshop/README.md) both testers chose the correct action. The blind reviewer preferred the preview. A separate check caught a brief mismatch between the capacity graphic and the count during a rapid reversal. The designer removed the fade on the affected segments.

Open the [original workshop slider](examples/workshop/review.html) in a browser from a local checkout to try the earlier Explore interaction. Try **Hold places** in the original, move the slider, then come back. Each version remembers its own changes while the comparison is open.

## Install

With a Codex CLI that supports plugins, add this repository as a marketplace and install its plugin.

```sh
codex plugin marketplace add neonwatty/boomer-zoomer
codex plugin add boomer-zoomer@boomer-zoomer
```

Start a new Codex session and ask for the **Boomer Zoomer** plugin and its **refine-ux** skill. The [marketplace](.agents/plugins/marketplace.json) contains one [plugin](plugins/boomer-zoomer/plugin.json). See the [OpenAI plugin packaging guide](https://developers.openai.com/plugins/build/plugins) for the underlying layout.

A full run needs independent subagents, a way to exercise the mockup and Python 3 for the bundled helpers. Static images support a limited visual critique. If the reviewer cannot observe an interaction, it stays unverified.

## Choose a design

1. **Freeze the workflow.** Check [what already exists](plugins/boomer-zoomer/skills/refine-ux/references/product-familiarity.md) and preserve the original, its data, capabilities, theme and safeguards.
2. **Generate alternatives.** Independent designers use the same constraints and seven principles. Each proposes a different way to organize the decision. Simple recolors do not qualify.
3. **Verify before showing.** Replay the original workflows, check the consequences of rapid actions and test a correction or return. Exclude regressions and unverified critical paths. Fresh participants try the task. A rubric reviewer scores each design and a separate reviewer chooses blind.
4. **Pick by number.** Open the [blind review](plugins/boomer-zoomer/skills/refine-ux/references/choices.md). Choose the screen above the mockup and slide between designs below. Each live preview retains its own progress. Keep one, select a tie or choose none. Copy feedback from **My review** to include the comparison’s unique ballot ID, or reply directly in the conversation.
5. **Reveal the evidence.** See the independent choice, task outcome, core UX score out of 100 and separate visual design and fluidity score out of the applicable 8. Scores can challenge your preference without overruling it. A favorite with an unresolved consequential issue needs repair before a recommendation.
6. **Evolve the chosen version.** Ask for a specific refinement or another round. The selected files become the [next baseline](plugins/boomer-zoomer/skills/refine-ux/references/choices.md#6-continue-from-the-selected-artifact). Check their fingerprints before editing and keep the original workflow and brand constraints. Choosing a direction does not authorize product integration.

The [private round instructions](plugins/boomer-zoomer/skills/refine-ux/references/choices.md#4-show-a-blind-review) include a minimal manifest and commands for packaging a comparison and saving the owner's choice. Only the offline review HTML goes to the owner before the reveal. Keep the key, evidence, identities and votes private.

## Explicit scored iterations

For a focused fix, an autonomous run or a requested count, use the [scored workflow](plugins/boomer-zoomer/skills/refine-ux/references/iterations.md). Each attempt starts from the retained version and gets an independent comparison. The rubric, behavior and blind promotion rules apply here. The annotated [review](plugins/boomer-zoomer/skills/refine-ux/references/review.md) preserves the full history, with a slider below the captures and numbered comments in the right margin.

### Evidence and behavior

Test an ordinary goal, a goal with a meaningful constraint, and a return to unfinished work where supported. Use one of these to test a real choice between two plausible actions. Keep the alternatives private. Match every goal to an outcome you can verify and ask for predictions from information the tester can see. Reserve a different scenario for final validation.

Replay [interaction checks](plugins/boomer-zoomer/skills/refine-ux/references/interactions.md) on affected paths. Verify what repeated input does, where the next tap or key lands and what actually changed. When a different layout or state can change the outcome, try one plausible alternative. Check that a deliberate follow-up still works. A confirmed regression rejects the revision. Withhold a recommendation while a consequential risk remains unresolved.

If every applicable core criterion is unchanged, the coordinator can request a [fresh verification](plugins/boomer-zoomer/skills/refine-ux/references/run-record.md#verified-fix-on-a-core-tie). Reproduce a consequential defect on the incumbent and replay the same inputs on the candidate. Confirm that the legitimate action still works. A hypothetical risk, a visual preference or a tied blind vote cannot advance the candidate.

Freeze a [short task contract](plugins/boomer-zoomer/skills/refine-ux/references/trials.md) for each matched goal. Give reviewers the same starting state, exact outcome and constraints for each check across versions. A change in route is allowed. A change in the goal invalidates the comparison.

On interrupted work, report what the user can tell on return (K4) and whether they actually finish safely (recovery). A detour alone counts as extra work. Track unaided completion, first action, prediction, excess actions and recovery separately. Flag false completion and unintended effects. The designer gets the highest-priority observation and the capability to protect.

At the prediction point, [record the tester's expectation](plugins/boomer-zoomer/skills/refine-ux/references/run-record.md#prediction-evidence) before the action and verify its effect. A missing forecast is unknown even when the task succeeded. Explicit uncertainty is a separate observation.

Use the [minimum evidence for each criterion](plugins/boomer-zoomer/skills/refine-ux/references/evidence.md). Keep unknowns visible. For every critical failure shared by both sides or recorded against the selected version, a recommendation needs a fresh trial on the selected version and [a matching receipt](plugins/boomer-zoomer/skills/refine-ux/references/run-record.md#recovery-verification). The coordinator verifies the underlying evidence.

## Try it on the included example

Clone the repository and open it in Codex. Try a small run first.

> Use the Boomer Zoomer plugin to refine `examples/workshop/original.html` for one iteration. A returning organizer has two places on hold and wants three in total without making a booking. Work on a copy and report what changed.

For a review without edits, ask for a critique only. For a longer run, request five or ten iterations and name the device or user situation. Asking for three options produces three parallel designs. Asking for three iterations produces sequential attempts. Fundamental theme changes require an explicit request.

## Reproduce the scoring

Run these commands from the repository root. The helper uses only the Python standard library.

```sh
python3 plugins/boomer-zoomer/skills/refine-ux/scripts/score.py examples/workshop/original.json examples/workshop/candidate.json
python3 -m unittest discover -s tests
```

The [sample scorecards](examples/workshop/comparison.json) illustrate how a gain in one usability criterion can coincide with a decline in craft. The helper checks the arithmetic and coverage. The [evaluation protocol](plugins/boomer-zoomer/skills/refine-ux/references/evaluation.md) explains how the coordinator verifies evidence and decides which version to keep.

## Reproduce an annotated iteration review

The [run record](plugins/boomer-zoomer/skills/refine-ux/references/run-record.md) and [viewer fields](plugins/boomer-zoomer/skills/refine-ux/references/review.md) belong in one private JSON file beside the evidence. In a normal run the coordinator handles both commands. For a manual rebuild use new output paths.

```sh
cd plugins/boomer-zoomer/skills/refine-ux
python3 scripts/validate-run.py --require-trials /path/to/run.json
python3 scripts/build-review.py /path/to/run.json /path/to/review.html
```

For historical records missing newer task, interaction or prediction evidence, omit `--require-trials`. Recovery checks still apply.

The offline review includes the specified captures. Add `--live` only for trusted, self-contained simulations. Add `--fragment` for hosts that accept inline HTML. Share the output only with people allowed to see the underlying material.

See the [0.6 and 0.7 comparison](evals/comparison-v0.7.0.md) and [calibration checks](evals/calibration.md) for the latest results and reproduction steps. Earlier evaluations cover [verified fixes](evals/comparison-v0.6.0.md), [interaction checks](evals/comparison-v0.5.0.md), [repair desk calibration](evals/repair.md), [interruption and correction](evals/comparison-v0.4.1.md), [matched 0.3 and 0.4 results](evals/comparison-v0.4.0.md), the [0.3 baseline](evals/baseline-v0.3.0.md) and the [experiment plan](docs/experiments.md).

## Contributing

See [local setup and pull request checks](CONTRIBUTING.md) to enable the Git hooks and run the same checks as CI.
