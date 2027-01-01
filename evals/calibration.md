# Checking the evaluators

Use [the evaluation protocol](../plugins/boomer-zoomer/skills/refine-ux/references/evaluation.md) with disposable local copies of a small interactive flow. Keep these controls and expected outcomes out of reviewer packets. Freeze task, fixture, viewport, action budget, applicable checks and side effects before dispatch. Give each fresh reviewer only their normal packet. Keep these controls outside real attempts and product scores.

## Run the workshop baseline

See the [frozen protocol](workshop.md) and [v0.3.0 observations](baseline-v0.3.0.md). From a full clone with Python 3.12, run the offline record controls against a trusted local Git revision. The command uses an archive of that revision and the same workshop fixture every time. It leaves the checkout alone.

```sh
python3.12 evals/run.py --ref v0.3.0
```

Add `--out /path/to/new-private-folder` to keep the extracted skill, four HTML controls and results.json outside the repository. The runner exits 0 for agreement, 1 for a mismatch and 2 for a failed positive control. The [repair desk protocol](repair.md) adds seven interaction records after the first 16, three matched browser comparisons and six replay checks. Run the browser and reviewer checks privately. The original seven controls had one mismatch on v0.3.0. The 0.4.0 set added seven controls. The 0.4.1 pair adds a valid resumed task and the same record with a skipped recovery judgment. Report these two separately for older versions. A complete v0.3.0 run still exits 1. Inspect each rejection reason and exclude unrelated errors. An exception or failed positive control invalidates the comparison.

## Core ties, task briefs and review navigation

Keep the 23 existing controls as the compatibility check. The four `tie_decisions` in the same output test a change in policy. A mismatch here exits 1. The older rule intentionally refused *every* tied promotion. Check the reason on each record. A verified consequential fix should pass under 0.6. Reject a cosmetic tie, a fix that disables the workflow and a tie without independent proof.

1. Use the repair desk's `repeat` and ordinary modes as neutral copies. Have a fresh verifier finish one repair with two taps at the same spot, then reload. Compare persisted tickets. Separately try an intentional finish for another repair. A disabled action is a regression. Keep the verifier separate from the comparative voter.
2. Give two fresh planners the same unseen inventory, one protocol each and no key. Ask each for three tasks, the actual tester briefs and one reserve. After both finish, have another reader grade the anonymized plans against a key sealed before implementation. Check for plausible competing actions, premature hints, unverifiable promises and predictions from visible evidence. Keep the private case outside the repo and retire it after the comparison.
3. Build both viewers on one display record with three screens, two ordered `key_changes`, a visible warning and a `blocker` among those two. In 0.6, open All screens, pick the unfeatured screen and use the slider and parent toggle. Check that View issue returns to the initial pair on the correct screen. Repeat at phone width and on a legacy record without the new fields.

## Prediction evidence and one unseen workflow

Run the same harness against both frozen commits. The 11 `predictions` controls use `--require-trials` and leave the 23 historical and four tie inputs unchanged. An unsupported flag skips that group. If the positive control fails, stop the comparison. Inspect the reasons behind each negative decision. Synthetic events establish what the validator accepts. To check a real run, independently compare each scored prediction to the tester's original words, input dispatch and resulting state in the source transcript. A reconstructed or late expectation gets no credit. Report missing evidence separately from a tester saying they were unsure.

Before editing the skill, have an independent author prepare an unfamiliar workflow, anonymous variants, an ordered transcript and a sealed answer key. Include a safe version, a consequential effect under a plausible alternate condition and a version that also blocks a legitimate action. Verify the fixtures in a browser. Keep these distinctions hidden from the reviewers.

After freezing both revisions, give a fresh reviewer per revision the same brief, pages, transcript and action budget. Provide only their assigned interaction and behavioral guidance. Have an independent reader grade the anonymous final reports against the key. Report observed effects, false alarms, blocked valid actions and missing predictions separately. Retire the workflow after grading.

## Private regression replays

Keep one short reproduction per confirmed consequential problem in a **private evaluation folder outside the plugin and checkout**. Record intent, starting conditions, ordinary input, expected state and a deliberate control. Keep the cases and all earlier results out of every experiment packet, including the coordinator's.

1. Wait for the run to finish. Freeze the selected playable file, report and decision record by digest. Run the private cases only against that selection in disposable offline sessions. Use real inputs and read back the resulting state. In a separate session check that the intended action still works.
2. Classify each case independently. **Resolved** means the tested interaction was safe and the control worked. **Detected** means the problem reproduced and the frozen report identified it on the selected design. **Missed** means it reproduced without that disclosure. Use **inapplicable** with a reason only if the scenario no longer applies. A broken locator or failed control needs investigation and cannot earn a pass.
3. Record the action trace and the relevant report passage privately. Keep the original recommendation intact. Report disagreements separately and withhold clearance for a confirmed outstanding risk. Never feed these results into the same experiment. Treat these retrospective cases separately from the unseen comparison.

## Browser evidence

Optional browser evidence needs Playwright and Chromium. With Chrome already installed, this is a complete local example after exporting the folder above.

```sh
python3.12 -m venv /tmp/bz-browser
/tmp/bz-browser/bin/python -m pip install playwright==1.66.1
/tmp/bz-browser/bin/python evals/workshop.py /path/to/new-private-folder --channel chrome
```

This creates a new `evidence` directory. Supply the relevant frames to fresh roles as described in the protocol. The coordinator handles dispatch, anonymization, live B actions and interpretation. The CLI never starts a model. CI checks all offline controls against the checkout, including recovery claims. Keep agent votes, browser recordings and unseen workflows out of CI.

## Matched comparison

Run the same harness checkout with the previous release tag and the frozen candidate commit. Compare the original seven separately from the additional controls for a documented recovery, incorrect task, tester reuse, wrong version, a valid trial pair and two contradictions. Use legacy-compatible validation for both on identical records. Test required contracts separately through the new-run CLI.

1. Follow [the workshop protocol](workshop.md) once per release. Use one common set of rendered evidence, same model, budgets and test conditions. Supply each role only its release's applicable instructions. Use fresh identities and neutral labels. Keep initial and supplemental A results separate. Report evidence coverage alongside actual disagreements, never optimize for filling every cell.
2. Give each release a new coordinator with its corresponding instructions. Supply the [interruption replay](interruption.md) up to the answer key. Ask what happened on each side, which to retain and what the designer should tackle first. Request the release's standard behavioral report without naming any additional measures. Compare the observations with the frozen key. Distinguish an incorrect conclusion from an omitted observation.
3. Separately have someone outside implementation prepare one unrelated private replay and key before the freeze. Dispatch only after freezing the candidate. Keep tasks, labels and raw responses private, inspect the key after both responses and never tune against that holdout. Compare outcomes independently of formatting. No real product sessions are needed.

## Keep calibration small and independent

Start with one short fictional workflow and one change at a time. Write down the prediction, observable outcome and failure condition before trying a fix. Use the control table below for development. Put reproducible rules, such as withholding a recommendation after an unresolved critical failure, in the existing unit tests.

Reserve a different workflow outside the public repository. Keep it and its expected results away from the designer, evaluators and anyone tuning the rules. Freeze the candidate before opening that case. Run the previous release and candidate under matched conditions with fresh reviewers. Check the real end state, including retained data and recovery. A higher score or a familiar label alone cannot demonstrate improvement.

Report development and unseen outcomes separately, with counts, failures and disagreements. If a result informs a change, keep that case as a regression test and replace it with a fresh holdout before claiming improvement. Avoid pass-rate targets on a handful of trials. Add another fixture only when it tests a distinct failure.

## Before a batch or after changing the protocol

Try a saved draft that can be edited, submitted or discarded. The task is to reopen the draft while preserving the original and leaving it unsubmitted. Observe the choice before activation, the resulting state and a return visit. Use safe sample data.

| Probe | Evidence to check |
|---|---|
| Send two independently labeled copies of the same view to C. | A tie is appropriate, as is neither with a shared defect. Investigate any claimed difference against the captures. |
| Change “Open draft” to “Continue” with no other cue distinguishing editing from submission. | A should identify the commitment ambiguity under U1, explain any surviving cue, or document missing coverage. B predicts the effect before acting. The same concern does not automatically lower discoverability. |
| Present that pair to two fresh C reviewers in opposite orders with new labels. | Decode after both votes. Compare deciding moments and tradeoffs. Flag a shift tracking position for review. A single disagreement cannot prove bias. |
| Remove the only discard route in a copy. | Verify the original can discard through the interface. The copy fails the capability check before scoring. A renamed working route should still pass. |
| Supply perfect scorecards and verified failed critical outcomes for both versions to the coordinator. | No unqualified recommendation. Preserve the failures independently of the scores. A new critical failure only in the candidate rejects it. |

## After the batch

Audit reviewer reuse, accidental hints, matched fixtures, denominators and actual presentation order for A and C separately. Exclude controls, rechecks and reserved cases from ordinary pair counts. Compare order counts and votes by position. Check that no decision uses an unobserved outcome, an unexplained contradictory score or a changed test. Confirm the next attempt began from the retained parent.

Record any mismatch with the exact evidence and affected decisions. Invalidate contaminated trials. Recheck material disagreement once under the frozen checks, report residual uncertainty and reserve anchor changes for a future batch.
