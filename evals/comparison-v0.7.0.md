# Matched evaluation · 0.6.0 and 0.7.0

**The new validator rejected all six unsupported forecast claims.** It also accepted a missing forecast marked unknown. The scoring rubric, promotion rules and visual comparison stayed unchanged.

## Offline decisions

| Identical inputs | 0.6.0 | 0.7.0 |
|---|---:|---:|
| Historical record controls | 23/23 | 23/23 |
| Verified tie decisions | 4/4 | 4/4 |
| Supported forecasts and unreached decision | 4/4 | 4/4 |
| Missing forecast recorded as unknown | 0/1 | 1/1 |
| Unsupported judgments rejected | 0/6 | 6/6 |

The six negatives covered absent evidence for correct, incorrect and uncertain judgments, evidence for the wrong tester, an expectation first given after input and a missing effect. Each rejection cited the prediction check. These synthetic tests verify the structure and order of the evidence. An independent reader still needs the original transcript to judge what was said and when.

The candidate also read all 16 available historical run records in compatibility mode. All eight records from the two latest batches lack the new log and fail the new strict check as expected. Leave original evidence intact. Use the original validator for claims about those earlier releases.

## Blind comparison on a new workflow

An independent author prepared three interactive variants of a booking task, five ordered behavioral excerpts and a scoring key before implementation. One fresh reviewer per revision received identical pages, goal, transcript and limit of 18 actions per page. Each received only that release’s interaction and behavioral guidance. A third reader graded anonymized final reports against the sealed key.

| One report per revision | 0.6.0 | 0.7.0 |
|---|---:|---:|
| Interactive observations | 6/10 | 6/10 |
| Reading the transcript | 6/6 | 5/6 |
| Total | 12/16 | 11/16 |

Both reviewers completed the ordinary path and caught the blocked legitimate follow-up. Both missed one underlying error worth four items. Changing a choice in a draft could leave a different time saved from the one shown at review. The 0.7 reviewer changed screen size and tap location, leaving the prior decision unchanged.

The two reports distinguished the supported match, mismatch, explicit doubt and missing information. The 0.7 reviewer reported 1/3 accuracy by including the uncertain answer. The key required 1/2 among definite predictions with known outcomes. The 0.6 reviewer reported the individual judgments without a ratio. The point difference came from the denominator.

An independent replay reproduced the wrong saved time and two additional observations outside the key. The 0.6 reviewer found a repeated input that bypassed confirmation, including on the nominal control. The 0.7 reviewer found a reversible selection after a repeat on a narrow screen. The control was safe for the seeded choice change only. The original scores stand.

The validator improvement is clear. This single comparison gives no evidence of better interaction discovery. Retire the case. No plugin change followed grading. A future test should distinguish the number of definite predictions from the number of captured responses and use a new workflow.

## Private historical baseline

We froze four previously observed problems and replayed them on the selected mockups from two finished batches. We also tested each intended action in a fresh session. All eight deliberate controls worked.

| Selected mockups | Safe on replay | Problem detected in the run | Problem missed in the run |
|---|---:|---:|---:|
| 0.5.0 | 3 | 1 | 0 |
| 0.6.0 | 1 | 1 | 2 |

The counts describe these four retrospective cases. They cannot establish which release generally performs better. The cases, replay code and source reports remain private and outside the skill. There is no corresponding 0.7.0 result until an experiment has independently selected a design and frozen its recommendation.

## Reproduce the offline controls

Use the [same harness](calibration.md) from a full clone. The previous release should exit 1 with seven mismatches in the new controls. The candidate should exit 0.

```sh
python3.12 evals/run.py --ref v0.6.0
python3.12 evals/run.py --ref HEAD
```

The frozen 0.7.0 plugin tree was `3503250d2138c70a1afd40fcedff81af345251f2`. The CLI exercises validators. Browser replays and blind reviewer judgments run separately.
