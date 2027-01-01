# Task contracts and behavioral observations

Keep this page and the contract private from B. Freeze one short contract per primary task before design work. Give it a stable ID and record the starting state, ordinary goal, observable success, protected state, necessary decisions or safeguards, action budget, prediction point and criticality. Preserve these across versions. Freeze the outcome without prescribing controls or navigation. Distinguish the real product route from a prototype shortcut. A recreated object with the same name can still be a different object.

## Choose the tasks

Use three short, distinct primary contracts by default. Give each a `kind`.

- **ordinary** · A common goal from its usual entry point. It should be possible to succeed directly.
- **constrained** · A realistic boundary the user cares about. Choose a situation in which a plausible shortcut could appear to work while changing something the user needed to preserve. Verify the protected state independently.
- **interrupted** · Resume actual unfinished work at a meaningful decision. Start with a fresh tester and the saved context. Verify prior progress and remaining work separately from final success.

Walk each supported path to set a realistic budget. Write one private `probe` per task. State a plausible misunderstanding and how you could observe it. For **one existing primary task**, find a decision where two visible actions could reasonably serve the goal but differ in scope, cost, persistence or commitment. Record both plausible interpretations and the state that distinguishes them in the probe. If no such decision exists, record why. Never manufacture a trap or require a mistake. When a kind is unsupported, explain why in [the record](run-record.md).

**Read the brief back against the evidence before freezing it.** Apply this to every primary and reserved goal.

- For every promised outcome, identify what you can inspect after the action, including a return or a second person's view if implied. An edit visible here proves neither persistence nor delivery. Before dispatch, narrow the brief and success condition together to the supported goal. List any broader requirement as unverified. If essential to the user's request, keep that requirement open and withhold a recommendation.
- Choose a prediction point where the tester can use visible facts. When a hidden event intervenes, test the next decision after it becomes visible. Log the surprise separately. Never mark a reasonable forecast wrong solely because the fixture changed unseen.
- Send only the ordinary situation, goal, start and budget with the tester instructions. Remove route hints, names of controls, private alternatives and facts the interface should reveal. If you discover a mismatch after dispatch, mark the affected evidence incomplete. Never narrow the goal retroactively to award success.

Set `entry` from the actual start. Use `ordinary` for a fresh goal, `interrupted` for unfinished work resumed after a break, `failed` for a failed operation needing resolution, or `interrupted-failure` when both apply. A returning visitor alone does not imply unfinished work. An error or interruption during the attempt also counts, even with an ordinary start.

Use interrupted entries only for interrupted tasks. For the private reserve choose a different plausible decision or starting condition that could reveal a failure missed by the primary tasks. Freeze its success and protections before design. Keep it separate and unseen. Recheck earlier critical failures on the selected design even if a different reserved task succeeds.

## Read each attempt

Use the same counting convention on both sides. Count each intentional activation and each completed field entry once. Record the actual input sequence and the tester's own claim. Verify the outcome independently, including identity, scope, side effects and persistence after return where promised. Keep meaningful observations even when the tester finished.

| Measure | How to record it |
| --- | --- |
| Unaided completion | True only if the full goal and protected state are verified without help within budget. An invalid trial is replaced. Missing verification stays incomplete |
| First action | `progress` for any credible step toward the goal, including a necessary lookup. `detour` for an unrelated or unnecessary step. `N/A` if no action was taken |
| Prediction | At the frozen point compare the [recorded expectation](run-record.md#prediction-evidence) to the verified effect. Use `correct`, `incorrect` or `uncertain` for an explicit guess or doubt. Missing, late or unverifiable evidence is `unknown`. Reserve `N/A` for a point that was never reached or did not apply |
| Excess actions | Count avoidable taps, entries or detours in the trace. Include opening and closing an unnecessary panel. Protect useful exploration, required safeguards and necessary corrections. Never subtract a fixed click target from every path |
| Recovery | For an error or interruption, including one already present at entry, record `success` if the original task ends in verified unaided completion and `failure` if it fails. Use `N/A` only if neither occurred |

**For interrupted work, report both findings.** Cite what the first resumed view reveals about position, saved progress and remaining work (K4). Separately record whether the tester actually finished safely (recovery). A clear return can still end in failure. A confusing return can still end in success. Use U4 only for an actual error or invalid input. A failed operation resumed after a break has one recovery outcome.

A navigation detour alone costs excess actions, including the way back. Getting stuck there fails the task but leaves recovery `N/A` unless an error or interruption also occurred. If proof is missing, hold the trial as incomplete.

Flag **false completion** when the tester claims success contradicted by verified state. Flag **unintended effects** for changes outside the contract, even if corrected later. Either flag precludes unaided success. Include tasks risking protected state or false completion among the critical tasks. A new flag is a regression. Treat a shared critical failure under the [recovery rules](run-record.md). A missing observation for a required check is a gap, never a convenient N/A. Hold for evidence or rerun an invalid trial with a fresh tester.

Use the [run record](run-record.md) example for matched trials. Give baseline and final trials the same treatment in private notes. Report by task with denominators and trace references. Show the count of unknown forecasts alongside scored predictions. Exclude `unknown` and `N/A` from forecast accuracy. Missing forecast evidence alone does not erase a verified task outcome. Do not weight the measures, infer hesitation from elapsed model time, or promote on a single detour or confident prediction.
