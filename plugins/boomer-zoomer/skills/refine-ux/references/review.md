# In-session review

This annotated review follows [scored iterations](iterations.md). Use the separate [blind comparison](choices.md) before an owner picks a design.

The coordinator builds this after blind judging. Keep the viewer, rationale and scores out of reviewer evidence. Show one playable mockup directly for a single version. If a review is requested mid-run, show available evidence and mark it incomplete.

## Collect as you go

- Preserve 0, every playable attempt including rejects, actual parents, selected version and decision. Record verification rounds without inventing designs. For a rejected or held attempt that cannot be opened, explicitly use `"playable": false` and a safe `reason`. Keep it in the report. The viewer will flag the gap. Keep direct playable links in the report.
- Give each changed screen or decision state a stable ID across versions. Include an error, interrupted state or settled result if it changed. Use the same safe data, viewport, scroll position, zoom and moment. Match equivalent user intent when a step moved. Document a removed or unmatched view explicitly. Never silently reset to another screen.
- Capture the entire relevant region with legible surroundings. Use a tight matching crop when a desktop screen would be unreadable. Record paired silent clips at the same start and end landmarks for focus, motion or timing claims. Include settled stills and check reduced motion. A still cannot verify timing.
- For each playable revision annotate differences against 0 **and its actual parent**. Verify each annotation against that exact pair. Keep each explanation short. Order notes from top to bottom in the new design. Give one observable before, after and why. Add a material tradeoff. For a new or removed element, outline the prior alternative or use only the side that exists. Omit speculative benefits. Use an empty array for confirmed unchanged screens. Missing evidence and no change are different.
- Compare opens on 0 versus the selected design, or the last available alternative if 0 prevailed. The slider beneath the captures changes the revision. Screen selection stays fixed. Link pins to comments stacked vertically in the right margin. Preserve that margin on small displays by switching Before / After. Include the actual scored pair, Core UX, Visual design & fluidity, unaided completion, blind choice and decision. Keep final validation separate. Make unresolved risks visible in the warning.

## Choose key changes

After judging, set `key_changes` to one to three distinct screen IDs, in reading order. Lead with the most consequential observed change. Include an unresolved issue or material tradeoff before minor polish. Use the opening pair’s matched captures and pinned notes. Leave all remaining screens in `screens`. **All screens** restores the complete list. If every screen is featured, there is no extra switch. Historical records without `key_changes` keep the full list.

When withholding a recommendation, include the strongest visible issue in `key_changes` and set `blocker` to its ID. The warning’s **View issue** button returns directly to that screen on the opening pair. Explain what happened in the final reason or warning. A shared, unchanged issue can have an explicit empty annotation array. If the reason cannot be shown in matched captures, omit `blocker` and cite the evidence in the report. Never invent a visual difference. Omit the shortlist if there is no supported comparison.

## Display fields in run.json

Extend the [private decision record](run-record.md). Paths are relative to its directory. Put only display-safe text in these fields. The builder does not expose the reviewer ledger, but stills, clips, text and embedded mockups may contain sensitive data. Keep outputs private.

```json
{
  "title": "Workshop holds", "selected": 1,
  "screens": [{"id": "hold", "title": "Hold places"}], "key_changes": ["hold"],
  "versions": [
    {"id": 0, "parent": null, "status": "original", "summary": "Quantity instructions",
     "views": {"hold": {"image": "before.png", "alt": "Two places held"}}},
    {"id": 1, "parent": 0, "status": "accepted", "summary": "Preview the total",
     "views": {"hold": {"image": "revision.png", "alt": "With one more, three held"}},
     "comparisons": {"0": {"hold": [
       {"title": "New total", "left": [9,19,82,12], "right": [9,35,55,4],
        "before": "The paragraph explains how to add places.",
        "after": "The field previews three held.",
        "why": "Check the total before committing."}
     ]}},
     "scores": {"core":[97.92,100], "visual":[8,7], "max":8,
                "task":["1/1","1/1"], "choice":"candidate"}}
  ]
}
```

- This example works for historical display beside the two workshop images. A new scored run also needs its decision fields. Include a top-level `warning` for exceptions. The builder surfaces a withheld recommendation and its final reason automatically.
- Use `views[screenId]` with a local `image` (PNG/JPEG/WebP), `video` (MP4/WebM), or both. Keep the image and clip framing identical. Omit a missing screen instead of substituting unrelated content.
- `comparisons[beforeId][screenId]` is an ordered array. The before ID is a string such as `"0"` or `"1"`. Place rectangles in percentages of each side’s original capture as `[left, top, width, height]`. Add optional `tradeoff` to a note. Scores always refer to the actual parent, even when comparing against 0.
- For Explore, prepare one standalone safe HTML file per playable version and set its `live` path. Use a separate simulation with in-memory state if the host blocks forms, storage or network access. Keep originals intact. Never embed real accounts or submission endpoints. A sandboxed iframe retains independent edits for each version while the viewer is open. If unavailable, give direct playable links and disclose differences. Never claim a screenshot is interactive.

## Build and verify

From the skill folder, with Python 3 and fresh output paths

```sh
python3 scripts/validate-run.py /path/to/run.json
python3 scripts/build-review.py /path/to/run.json /path/to/review.html --live
python3 scripts/build-review.py /path/to/run.json /path/to/inline.html --fragment
```

Use `--live` only for trusted offline simulations. Omit it for captures alone. The second build emits an inline fragment. Use the host's visualization capability where available, follow its output rules, choose wide mode and test in its sandbox. Prefer an inline comparison plus a full local Explore link when nested frames or payload size are constrained. For a historical viewer without a full record, skip decision validation and label limitations. Never treat a successful build as proof of an evaluation.

Check the initial shortlist and the warning link where present. Switch to All screens, select a less prominent screen and verify it stays selected across slider stops. Check both endpoints and keyboard navigation. Pick a secondary screen, scrub through a rejected branch, compare its successor with its true parent, toggle annotations and select a note and a pin. Verify the right margin, clip replay where applicable, small-screen switch, stationary slider and scores. In Explore, exercise a safe action, switch versions and return. Check both state isolation and persistence. Report broken evidence or unsupported controls. Supply the local viewer, individual playable links and attempt summary even when inline rendering fails.
