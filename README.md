# Boomer Zoomer

A Codex plugin for refining interactive mockups. Give it a workflow and a number of attempts. It tests revisions against the original behavior, sends them to independent reviewers and shows you the versions together in the conversation.

> Use Boomer Zoomer’s `refine-ux` skill on this guest import mockup for five iterations. Test phone and desktop. Keep every workflow and the current theme. Show me which changes earned their place.

[Install](#install) · [Seven diagrams](docs/diagrams.md) · [Design notes and experiments](docs/README.md) · [Scoring anchors](plugins/boomer-zoomer/skills/refine-ux/references/rubric.md)

## What would the next tap do?

Two places are already on hold. You want three in total. The original asks you to read a paragraph to work out what entering **1** means. The revision previews the result beside the quantity field.

<p>
  <img src="examples/workshop/before.png" width="285" alt="Original workshop mockup with two held places and instructions above the quantity field">
  <img src="examples/workshop/revision.png" width="285" alt="Revised mockup showing the message With 1 more, you’d hold 3">
</p>

In this [workshop trial](examples/workshop/README.md) both testers chose the correct action. The blind reviewer preferred the preview. A separate check caught a brief mismatch between the capacity graphic and the count during a rapid reversal. The designer removed the fade on the affected segments.

Open the [iteration slider](examples/workshop/review.html) in a browser from a local checkout. Try **Hold places** in the original, move the slider, then come back. Each version remembers its own changes while the comparison is open.

## Install

With a Codex CLI that supports plugins, add this repository as a marketplace and install its plugin.

```sh
codex plugin marketplace add neonwatty/boomer-zoomer
codex plugin add boomer-zoomer@boomer-zoomer
```

Start a new Codex session and ask for the **Boomer Zoomer** plugin and its **refine-ux** skill. The [marketplace](.agents/plugins/marketplace.json) contains one [plugin](plugins/boomer-zoomer/plugin.json). See the [OpenAI plugin packaging guide](https://developers.openai.com/plugins/build/plugins) for the underlying layout.

A full run needs independent subagents, a way to exercise the mockup and Python 3 for the scoring helper. Static images support a limited visual critique. If the reviewer cannot observe an interaction, it stays unverified.

## How it works

1. **Record the starting point.** Capture the original capabilities, theme, meaningful states and success conditions. Work on isolated copies with sample data.
2. **Try a coherent change.** The [designer](plugins/boomer-zoomer/skills/refine-ux/references/designer.md) receives the best runnable version and specific evidence about where people may struggle.
3. **Protect existing workflows.** Reject a revision that removes a supported action, changes a business rule, introduces an access barrier or changes the brand without permission.
4. **Evaluate independently.** One reviewer scores the rubric. Two uncoached testers each get a single version. Another reviewer compares anonymous versions. The coordinator keeps the evidence and makes the decision.
5. **Start the next round from the best retained version.** Every attempt stays available, including rejected ones. A tie keeps the existing version.
6. **Review the versions in the conversation.** The [coordinator](plugins/boomer-zoomer/skills/refine-ux/references/review.md) shows one mockup directly or a slider from iteration 0 through every playable revision. Jump to the selected version or inspect a rejected one. If a client lacks inline previews, the coordinator provides a local comparison and links.

The six core principles have 24 criteria, summarized on a 100-point scale. Four more criteria measure fluidity and delight separately, normally out of 8. Craft cannot break a tie or compensate for a lost capability. Agent trials provide hypotheses about usability. Check important decisions with real people.

## Try it on the included example

Clone the repository and open it in Codex. Try a small run first.

> Use the Boomer Zoomer plugin to refine `examples/workshop/original.html` for one iteration. A returning organizer has two places on hold and wants three in total without making a booking. Work on a copy and report what changed.

For a review without edits, ask for a critique only. For a longer run, request five or ten attempts and name the device or user situation you care about. The default is one attempt. Fundamental theme changes require an explicit request.

## Reproduce the scoring

Run these commands from the repository root. The helper uses only the Python standard library.

```sh
python3 plugins/boomer-zoomer/skills/refine-ux/scripts/score.py examples/workshop/original.json examples/workshop/candidate.json
python3 -m unittest discover -s tests
```

The [sample scorecards](examples/workshop/comparison.json) illustrate how a gain in one usability criterion can coincide with a decline in craft. The helper checks the arithmetic and coverage. The [evaluation protocol](plugins/boomer-zoomer/skills/refine-ux/references/evaluation.md) explains how the coordinator verifies evidence and decides which version to keep.
