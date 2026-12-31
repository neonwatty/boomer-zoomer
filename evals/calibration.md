# Checking the evaluators

Use [the evaluation protocol](../plugins/boomer-zoomer/skills/refine-ux/references/evaluation.md) with disposable local copies of a small interactive flow. Keep these controls and expected outcomes out of reviewer packets. Freeze task, fixture, viewport, action budget, applicable checks and side effects before dispatch. Give each fresh reviewer only their normal packet. Keep these controls outside real attempts and product scores.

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
