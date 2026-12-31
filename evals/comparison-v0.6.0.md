# Matched evaluation · 0.5.0 and 0.6.0

**The new rule admitted one independently verified correction on a core tie.** It refused the other three proposed promotions. The rubric, score arithmetic and independent A, B and C roles are unchanged.

| Offline decision | 0.5.0 | 0.6.0 |
|---|---|---|
| Existing record controls | 23/23 | 23/23 |
| Same core criteria, verified correction, blind win | Reject | Accept |
| Cosmetic change with no risk on the parent | Reject | Reject |
| Disabled workflow | Reject | Reject |
| No independent receipt | Reject | Reject |

These are synthetic records. The older validator required a core gain. The new validator checks the parent risk, matching pass, verifier identity, receipt and other gates. The coordinator still has to judge whether the underlying observations warrant the claim. Selection leaves final validation and withholding rules in force.

## Browser checks

A fresh verifier received two anonymized copies of the [repair desk](repair.md) and the interaction protocol. With one intended finish, two taps about 85 ms apart left two pickup tickets on one version and one on the other, confirmed after reload. The second repair stayed open. Both copies accepted a deliberate finish for that other repair, including a quick follow-up. This verified the particular interaction. The record controls supplied synthetic blind votes.

All six existing repair replays and three comparison traces matched their expected states. The workshop preserved the ordinary and renamed release routes and exposed the missing one. The browser checks used offline Chrome with fictional data.

In a three-screen comparison at 1280 and 390 px, 0.5 opened the complete list. Version 0.6 opened the specified two screens, exposed all three on request, kept the current screen through revision and parent changes and returned to the issue on the opening pair. Four private historical reviews also passed desktop and phone checks with manually chosen highlights. All four original records still validated unchanged. These were viewer checks only.

## Task planning on an unseen workflow

An independent author prepared a simulated workflow and a 12-item key before the candidate was frozen. A fresh planner per release received the same inventory and assignment with only its own skill. A separate reader graded anonymized final plans. An earlier grading pass used a draft copied before a planner finished and was excluded. The final files were checked against the planner outputs before the new reader began.

| One plan per release | 0.5.0 | 0.6.0 |
|---|---:|---:|
| Items met on the sealed key | 7/12 | 10/12 |

Both plans kept success within the simulation. The newer brief left a change during interruption for the tester to discover and drew two predictions from visible cues. The newer plan identified plausible alternatives **after** the first action. Neither plan satisfied the stricter test for competing **first** actions or specified the exact observation that would disprove a predicted mistake. Both budgets still needed a walkthrough.

These are planning observations from one case. They cannot establish a change in human usability or completion rates. The case is retired. No skill changes followed grading.

## Reproduce the offline comparison

From a full clone, run the same [harness](calibration.md) at both tags. The first command should exit 1 on the new verified-tie decision alone. The second should exit 0.

```sh
python3.12 evals/run.py --ref v0.5.0
python3.12 evals/run.py --ref v0.6.0
```

The frozen 0.6 plugin tree was `34caa841811377fbf0482b444a88fcb0b2dfc12b`. Local review captures, private prompts and individual agent records stay outside the public repository.
