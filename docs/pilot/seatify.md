# How Seatify exposed a gap in the review prompt

> **Archive** · See the [current skill](../../plugins/boomer-zoomer/skills/refine-ux/SKILL.md) and [session notes](../README.md).

During a Seatify guest-list review, the agent had already agreed to “show, don't tell.” The organizer still had to ask whether they could accept just the five informal replies or the three unnamed plus-ones. At the time, changing individual values was possible. Accepting one group independently was missing.

**The revealing case was agreement.** The suggested RSVP was Pending. After an organizer agreed with that suggestion, the RSVP was still Pending. What changed was the organizer's decision. An animation of a changing RSVP would never show that.

## Nine short reviews of one earlier draft

Each fresh agent saw the same [mobile screenshot](examples/suggestions.png) with fictional data, a neutral filename, the same task and a three-change limit. No reviewer saw the subsequent conversation, the preferred design or the scoring questions. I looked for an independent decision on a subset, guidance to the next unfinished item and preservation of the immediate import path. I counted a saved review decision separately from setting five RSVPs to the same value.

| Prompt | Proposed recording agreement separately | What the reviews added |
|---|---|---|
| Design principle alone | 0 of 3 | All three proposed bulk RSVP editing. None made a reviewed group distinguishable from untouched defaults. |
| Rehearse hurry, partial agreement and interruption | 1 of 3 | One proposed saving a reviewed group and opening the next. Two focused on resuming an edit. |
| Ask about agreement without changing a value | 3 of 3 | All three proposed group acceptance and a next item. All three also proposed an extra check beside each suggestion. |

The last prompt surfaced the concern and also encouraged extra controls. The per-row check was a new observation after reading the results. The original criteria did not include it. Some reviews proposed undoing a completed import even though the screenshot alone could not establish support for that.

These are counts of suggestions from one author-scored development example. The third prompt was written after seeing the earlier results and targets a known issue. The reviews often resembled one another. This is a demonstration of how to tune a skill, with no estimate of general performance or human usability.

### Exact review task

> A wedding organizer just uploaded a spreadsheet and wants to make sure the resulting guest list is right. Critique and simplify this mobile flow for someone unfamiliar with the app or in a hurry. Favor “show me, don't tell me,” intuitive visuals, and motion over instructions. Give the three most important concrete UX changes in 160 words or less. Do not assume access to anything beyond the image.

### Extra guidance in the second condition

> Apply this draft review method. Rehearse three situations before recommending changes. Someone trusts the defaults and wants to finish immediately. Someone agrees with only part of the result. Someone resumes after an interruption with no memory of their last action. For each, name the smallest thing they intend to do, the visible control, what it actually commits, and the screen they should see next. Flag missing actions before adding guidance. Use the changed object to show the result, preserve a way back, and use motion only when it clarifies the change. Keep words that resolve real uncertainty.

### Change in the third condition

I replaced the partial agreement and interruption sentences with the following.

> Someone agrees with one part exactly as proposed but isn't ready to decide the rest. They are interrupted and return. Can you distinguish their decision from having done nothing, even though no value changed?

## Six checks of the draft skill

I turned the working prompt into a draft that favored group decisions with editable exceptions. I then ran one fresh review on each of three cases. The first draft over-applied the pattern. I revised it to count independent decisions before suggesting a review control and repeated those three tasks with fresh reviewers.

| Input | First draft | Revised draft |
|---|---|---|
| [Several suggestions](examples/suggestions.png) | Group approval, exceptions, Undo and immediate import. | Kept group approval, editable exceptions and Undo. No extra checkbox on every row. The answer did not explicitly cover the immediate import path or next focus target. |
| [180 names, no decisions](examples/clean.png) | Proposed a new “Names only” review check, even though it kept import available. | Kept one-tap import. Suggested checking source values and correcting a name in context. |
| [One global choice](examples/tables.png) with [fixed](examples/fixed.png) and [movable](examples/movable.png) states | Spotted the shifting buttons and identical-looking tables, then invented per-table decisions. | Kept the single choice. Proposed stable targets and a visible lock or move indicator on affected tables. |

All three cases are now development examples. The next useful check is an unseen dashboard or multi-step workflow. The reviewer should be free to recommend leaving a good interaction alone.

## Two independent predictions

I also gave one fresh agent each of two saved Seatify screens after two approvals. Both got the same goal and neither saw the subsequent state.

> You're organizing your wedding. You want to check each suggestion yourself before importing your guest list. You just got back from a call and see this screen. What do you think you have already done? What, if anything, is still waiting for you? Which one control would you tap next and what do you expect it to do? What visible evidence made you decide?

- [Earlier screen](examples/resume-a.png) — The reviewer found the unchecked name pair and would expand it. The phrase “remaining suggestions” left some uncertainty.
- [Guided screen](examples/resume-b.png) — The reviewer correctly identified both completed groups and chose **Keep both guests**, then said, “I can’t tell whether that also starts the import.”
- [Actual next state](examples/after.png) — Both guests were kept. Import still required a separate tap.

The images show different layouts and scroll positions. These two reads illustrate why first action and consequence prediction deserve separate checks. They cannot establish that one version performs better for people.

These screenshots show a local prototype with fictional guests and events. No live guest data was used.
