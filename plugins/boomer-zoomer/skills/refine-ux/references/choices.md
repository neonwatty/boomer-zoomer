# One blind design round

Aim for one consequential choice from the owner. The owner decides which direction to pursue. Evidence tells them what works, what might fail and what remains untested. A favorite can need repair.

## 1. Set the common brief

Apply the [shared constraints](../SKILL.md). Freeze the incumbent and keep the untouched original available across rounds. Record the actual parent, product inventory, target decision, data, brand, viewport sizes, required workflows and forbidden side effects. Include the user's stated strengths to preserve. Keep project history and past experiments out of the design packets.

Privately freeze a realistic [task](trials.md), a correction or return, verifiable outcomes, action budget and a different final check. Include a meaningful constraint when available. Fix [rubric](rubric.md) applicability and [evidence requirements](evidence.md) before seeing entries. Use the same data, time budget and access for each designer.

## 2. Create distinct options

Use one fresh designer per direction with separate working copies and no inherited history. Run in batches if needed. Send the same objective, inventory, identity, current baseline, [seven principles](../SKILL.md) and device constraints. Keep the scorecards, test answers, other designers’ work and expected winner private. Give each designer one different organizing question. For example, what needs attention now, what is changing on the object, or which decision comes next? Adapt these to the work. Avoid prescribing a component.

Ask each for one self-contained, playable HTML design, plus separate notes on the organizing idea, preserved functionality, checks and limitations. Change the spatial hierarchy, grouping or interaction path in a way the user can see at a glance. Pair controls with the evidence and consequences of using them. Preserve the product’s visual identity.

Compare matched opening and decision states. For each option, name where attention goes first and how the person acts. If two have the same answer and differ only in surface styling, ask for one distinct replacement or report fewer options. Never pad the set. Freeze the final submissions before testing. Record identities, parent, time and evidence privately.

## 3. Check function, then collect independent opinions

- Replay the inventory and [interaction checks](interactions.md) on every entry, including the incumbent. Check final state and scope, exceptions, correction, return, smaller screens, keyboard, reduced motion, and secondary actions that can move under a pointer or focus. A locator failure needs a replay by intent. One targeted correction is reasonable. Freeze and retest the replacement. Never quietly change an entry once shown.
- Follow [role isolation](evaluation.md#dispatch-and-isolation). Use fresh agents without inherited history, separate neutral copies, independent randomized orders and no prior votes. Keep a private record of labels, agents, outcomes, critical failures, evidence and any exposure. Replace contaminated reviews or mark them missing.
- **Behavior.** Give one fresh [participant](behavioral.md) per eligible file the same goal using rendered UI only. Capture first impression, prediction before action, actions, actual effect, assistance and uncertainty. Then give the follow-up without resetting. Verify state independently. A correct guess does not prove an effect.
- **Scoring.** One fresh rubric reviewer can score the anonymous set one entry at a time. Freeze each 28-key card and observations before showing the next. Use [score.py](../scripts/score.py). Mark insufficient evidence with `?`. Keep core UX /100 and visual design and fluidity /applicable 8 separate. Missing scores stay unknown. Skip scoring if explicitly requested.
- **Preference.** A different fresh reviewer tries the same goal and correction in the eligible options. Ask which they would keep, a tie or none, the deciding interaction and the most important tradeoff. Seal their response before asking the owner. Give them no scores. Recheck any apparent loss before including the entry.
- The paired promotion thresholds used for [scored iterations](iterations.md) do not determine this choice. Report role or evidence gaps. Never replace a missing agent judgment with a coordinator vote.

## 4. Show a blind review

For trusted offline simulations, put a private manifest beside the inputs. The first entry is the incumbent. Example with a single alternative, using paths relative to the manifest folder.

```json
{
  "task": "You have two places on hold. Make it three without booking.",
  "screens": [{"label":"Hold · phone","width":390,"height":844,"storage":{"clay":"2"}}],
  "reviewer": {"picks":["preview"],"why":"The new total is visible before holding."},
  "entries": [
    {"id":"current","views":["original.html"],"status":"pass","evidence":"before.md","card":"original.json"},
    {"id":"preview","views":["candidate.html"],"status":"pass","evidence":"after.md","card":"candidate.json"}
  ]
}
```

Add one entry per design. Include a matching standalone HTML file per screen in the same order. Prepare named starting states at the key decisions and required sizes. Reuse a file at multiple sizes when appropriate. Strip author and iteration clues in the files, titles, visible UI and task. Each sandbox keeps its own live progress. For simulations using Web Storage methods, supply optional per-screen `storage` with fictional localStorage strings, identical across options. Reset restores the initial fixture. This in-memory preview cannot verify persistence across reloads. Never include account data, credentials or tokens. For data or forms that cannot run offline, use matched captures and disclose which interactions cannot be verified.

Use `pass` for verified capabilities, `risk` for a known inherited concern, `fail` for a regression and `missing` for incomplete critical verification. Every entry needs a nonempty local evidence file. Include the reviewer findings and link the underlying checks. Include the sealed independent vote as `reviewer` using eligible IDs. An empty pick list means neither. Omit the field when no valid review was obtained. Cards are optional. The builder hides failed and missing entries and rejects exact duplicates. Do not erase failures from the private record. If only one option survives, show it directly with the limitation. If none survive, explain what is blocked. Never ask anyone to perform a real action to evaluate a design.

Run from the skill folder with a **new** output directory. Each review supports 2–10 eligible entries. Split a larger set into clearly named batches with the same incumbent and keep their keys separate.

```sh
python3 scripts/build-choices.py /path/round/options.json /path/round/ballot
```

Open only `ballot/review.html` in the conversation. Include the printed ballot ID beside its link so a plain chat answer can be traced to this presentation. Smoke-test the actual files and slider at the requested sizes. Let the owner select a screen, compare numbered options, use Keep and enter notes in My review. A chat reply works too. Ask which they prefer and why, and whether they would accept it or need a change. Allow a tie, a runner-up or none. Keep scores, author identities, the agent's pick and the private `key.json` out of the first review. If the owner requests scores first, honor it and label the choice informed.

## 5. Record, reveal and evolve

Wait for an actual choice. A working preview, silence or an agent vote cannot stand in for the owner. Use the ballot ID from the copied review. For a plain chat reply, use the ID attached to the single review the user is answering. If multiple reviews could match, clarify which one. Never substitute the current folder’s ID for a missing or conflicting reference. Use the same paths without reshuffling. Supply their exact wording as feedback. Multiple winning numbers mean a tie. Pass only the first choice for a ranked preference, preserving the ranking in the feedback. Use `--pick none` for an explicit rejection.

```sh
python3 scripts/build-choices.py /path/round/options.json /path/round/ballot --ballot 9f31b4d860 --pick 02 --why "The total changed beside my selection."
```

Replace the example ID with the one from the presented review. The command checks the ballot ID, frozen inputs, order and viewer and writes `selection.json` once. Its `comparison` array puts owner and reviewer choices next to the verification status and separate scores in the original display order. A null reviewer or score indicates missing evidence. Keep subsequent preferences and acceptance separate. If files changed, recover the frozen files or ask for a new review. Do not reinterpret old numbers.

Reveal a short table by number with the owner's choice, independent pick, core UX, visual score, task result and consequential risks. Include one concrete agreement or disagreement and the evidence that could resolve it. Prefer an observable effect to a numerical argument. Never average taste into the rubric, silently override a preference or claim a safe release from a score.

Recheck the chosen version on the reserved case against the round’s baseline with a fresh participant. Withhold a recommendation for unresolved critical gaps or harm, even on a favorite. If refinement is requested, protect what the owner liked, fix a demonstrated issue in a copy and replay adjacent paths. Show the user any material change. Start another choice round only when requested, preserving the previous pick as incumbent. A tie needs a discriminating comparison or explicit direction. With no pick, retain the incumbent. Stop when the owner is satisfied and required checks are clear.

## 6. Continue from the selected artifact

For a single choice, use `selection.json` → `continuation.views` in screen order. Paths are relative to the prior manifest. Copy the selected views byte for byte into the next round and verify their SHA-256 values. Keep that copy untouched and give each designer a separate working copy. Preserve the owner’s reasons and the original behavior, product and brand constraints. A tie or none has no automatic continuation.

For another blind comparison, copy the prior selection file into the new round. Add `"from_selection":"previous.json"` to its manifest, using the local filename. Put the selected copies first in `entries`. The builder checks the baseline against the recorded choice even when filenames change. For a [scored follow-up](iterations.md), start iteration 0 from the selected playable copy. Keep the earlier product original and selection record separately. If the original files have drifted, recover the frozen copies before continuing.

For a handoff, identify the exact artifact, user rationale, existing product behavior, known hazards and checks still needed. Distinguish finishing a mockup from integrating it into an app. Send only with explicit authorization.
