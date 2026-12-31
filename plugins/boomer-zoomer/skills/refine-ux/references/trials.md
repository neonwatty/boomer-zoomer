# Task contracts and behavioral observations

Keep this page and the contract private from B. Freeze one short contract per primary task before design work. Give it a stable ID and record the starting state, ordinary goal, observable success, protected state, necessary decisions or safeguards, action budget, prediction point and criticality. Preserve these across versions. Freeze the outcome without prescribing controls or navigation. Distinguish the real product route from a prototype shortcut. A recreated object with the same name can still be a different object.

Keep the reserved scenario separate and unseen. Recheck earlier critical failures on the selected design even if a different reserved task succeeds.

## Read each attempt

Use the same counting convention on both sides. Count each intentional activation and each completed field entry once. Record the actual input sequence and the tester's own claim. Verify the outcome independently, including identity, scope, side effects and persistence after return where promised. Keep meaningful observations even when the tester finished.

| Measure | How to record it |
| --- | --- |
| Unaided completion | True only if the full goal and protected state are verified without help within budget. An invalid trial is replaced. Missing verification stays incomplete |
| First action | `progress` for any credible step toward the goal, including a necessary lookup. `detour` for an unrelated or unnecessary step. `N/A` if no action was taken |
| Prediction | At the frozen point, compare the expectation stated before activation with the actual effect. Use `correct`, `uncertain` for a guess or conflicting expectations, or `incorrect` for a wrong forecast. Use `N/A` if not reached or inapplicable |
| Excess actions | Count avoidable taps, entries or detours in the trace. Include opening and closing an unnecessary panel. Protect useful exploration, required safeguards and necessary corrections. Never subtract a fixed click target from every path |
| Recovery | `success` or `failure` for an encountered error or interruption, checked against the original goal and protected state. `N/A` when none occurred |

Flag **false completion** when the tester claims success contradicted by verified state. Flag **unintended effects** for changes outside the contract, even if corrected later. Either flag precludes unaided success. Include tasks risking protected state or false completion among the critical tasks. A new flag is a regression. Treat a shared critical failure under the [recovery rules](run-record.md). A missing observation for a required check is a gap, never a convenient N/A. Hold for evidence or rerun an invalid trial with a fresh tester.

Use the [run record](run-record.md) example for matched trials. Give baseline and final trials the same treatment in private notes. Report by task with denominators and trace references. Do not weight the measures, infer hesitation from elapsed model time, or promote on a single detour or confident prediction.
