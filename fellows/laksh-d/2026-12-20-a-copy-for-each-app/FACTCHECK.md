# FACTCHECK: A Copy for Each App

Source of truth: the rl-autoscaler repository @ 1cc0a23 ("Fine-tune a copy of each agent for each validation app, with
a longer-training check", main, clean tree, on top of aea2690). First checked on the uncommitted working tree (source
PENDING, on top of aea2690); re-run at 1cc0a23 with every input SHA-256 compared and every value identical.
`evidence/make_evidence.py` recomputes every number below and asserts it against the brief; it stops on any
difference. Keys are paths in `evidence/evidence.json`. Validation results only: no test set is opened or scored (no
`*.test.json` and no `results/test-log.tsv` exist; the script checks this without opening anything). Checked 2026-12-17.

Scores are evaluate.py's main score: each app against HPA alone at 76 targets at the agent's own cost, the median over
apps, then the interquartile mean of 15 runs (5 late penalties x 3 seeds). Boot delays 0 / 3 / 6 minutes. Negative
means fewer late requests than HPA (better).

| Claim (beat) | Verdict | Evidence key / derivation |
|---|---|---|
| The fellow is Laksh D.; the voice is an AI voice; the project is his, built with help from Claude Code (B00) | ✓ | narration is Kokoro af_bella; beat sheet `metadata.fellow` asserted "Laksh D." |
| B00 output: 405 copies, 15 agents x 27 apps; Huawei 2023 11 to 16% fewer late requests; Azure and Huawei 2025 closer, still behind HPA | ✓ | `copies`, `agents`, `apps`; `scores.finetuned` (rows below); props phrases asserted in section 0 |
| A copy tuned on each app's own earlier days beats HPA (Horizontal Pod Autoscaler) on Huawei 2023 by 11 to 16% at the same cost (B01) | ✓ | `scores.finetuned.Huawei 2023.iqm` -16.32 / -15.16 / -11.03 (rounds to 16, 15, 11); README "Fine-tuning meets the criteria on Huawei 2023 at every boot delay" asserted; `passes` true at all three boot delays |
| Previously a PPO (Proximal Policy Optimization) agent picked HPA's target every minute (B02) | ✓ | `headroom` 40 to 90%; README "PPO (Stable-Baselines3) picks HPA's target utilization (40% to 90%) every minute" asserted |
| 13 versions all stopped at about the same level; they beat HPA only on Huawei 2023 (B02) | ✓ | `versions` 13, `runs_total` 189 (README phrase asserted); `ahead_cells` Huawei 2023 33 of 39, Azure 0 of 39, Huawei 2025 0 of 39; `best_huawei2023` -9.61; `grid` cross-checked against the previous reel's evidence.json (`previous_evidence` "matches") |
| "where traffic repeats each day" (B02, B08) | ✓ interpretation | README "The agent beats HPA only where traffic repeats each day." asserted. The README does not measure repetition per data set; combined with the result that the agent beats HPA only on Huawei 2023, the narration attaches the phrase to Huawei 2023. This is an inference from two README statements, not a measurement |
| An operator tunes the autoscaler for each service (B03) | ✓ | train.finetune docstring "as an operator would before running it on that app" and evaluate.py "as an operator would tune it" asserted (whitespace normalised) |
| 27 validation apps never seen in training: 12 Azure, 8 Huawei 2023, 7 Huawei 2025 (B03) | ✓ | `val_apps`, `apps` 27, read from the per-app results of the fine-tuned runs and data/*.json validation splits |
| 15 agents (5 late penalties x 3 seeds), one copy of each per app: 405 copies (B03) | ✓ | `penalties` 5, `seeds` 3, `agents` 15; `copies` 405 = 15 x 27, counted from the per-app entries in results/ppo-forecast-1d-finetuned/ (15 files); README "(405 copies)" asserted |
| Each copy trains 300,000 more steps on its app's days 2 to 7 (B04) | ✓ | `steps` 300000 (modal_train.FINETUNE_STEPS and every run file's `finetune_steps`); `finetune_days` [2, 7], `finetune_days_per_app` 6 (modal_train trains on episodes with day < FIRST_SCORED_DAY; history needs day 1) |
| Then scored on days 8 onward, the same days every earlier result used (B04) | ✓ | `first_scored_day` 8 (FIRST_SCORED_DAY; scoring uses history_days=7); `scored_days_per_app`; the script checks that each app's scored requests and days are identical for plain PPO and the fine-tuned copies |
| Against HPA at 76 targets, at the same cost (B04) | ✓ | `targets` [76, 20, 95] (ev.TARGETS, steps of 1%); evaluate.compare source asserted |
| The "forecast, 1 day" agent reads only yesterday; plain PPO reads seven days back; Azure has only days 1 to 10, so plain PPO has no earlier days to fine-tune on (B05) | ✓ | VARIANTS["forecast-1d"].history_days 1, plain history_days 7; `azure_days` [1, 10]; `plain_days_before_8` 0; modal_train asserts the variant reads only yesterday; README "This agent reads only yesterday; plain PPO reads last week..." asserted |
| Fine-tuned vs before, Huawei 2023: -8.7 / -5.6 / -3.5% to -16.3 / -15.2 / -11.0% (B06 chart) | ✓ | `scores.before.Huawei 2023.iqm`, `scores.finetuned.Huawei 2023.iqm`; stored in results/evaluate-val-ppo-forecast-1d+ppo-forecast-1d-more+ppo-forecast-1d-finetuned.json main iqm_pct; all 45 runs recomputed (HPA re-run at 76 targets with evaluate.py's own functions) and equal to the stored iqm and per_run to 0.005; README table rows asserted |
| "Up from four to nine percent" (B06) | ✓ | before -8.69 / -5.59 / -3.53 round to 9, 6, 4 |
| 14, 15, 14 of 15 runs ahead of HPA on Huawei 2023 (B06) | ✓ | `scores.finetuned.Huawei 2023.better` [14, 15, 14]; README phrase asserted |
| Azure +2.9 / +9.1 / +10.1% to +0.9 / +2.9 / +3.6%; Huawei 2025 +21.3 / +29.2 / +13.7% to +13.9 / +10.1 / +3.1%: closer to HPA, still behind (B06) | ✓ | `scores.before` and `scores.finetuned` for Azure and Huawei 2025; asserted 0 < fine-tuned < before at every boot delay; README "brings Azure and Huawei 2025 closer to HPA, still above it" asserted |
| Runs ahead (B06 landscape column): Azure 4 / 3 / 3, Huawei 2025 3 / 2 / 5 of 15 | ✓ | `scores.finetuned.Azure.better`, `scores.finetuned.Huawei 2025.better` |
| The check: the same 15 agents trained 300,000 more steps on the training apps barely move: Huawei 2023 -6.8 / -6.9 / -3.6; Azure +2.8 / +6.9 / +6.8; Huawei 2025 +29.0 / +28.0 / +9.5 (B07) | ✓ | `scores.check.*`; every check run has `more_steps` 300000 and the same base; README "The check row trains the same agents 300,000 more steps on the training apps instead of one app." and "The check row barely moves..." asserted. On Huawei 2023 the check gains at most 1.3 points over before (worse at boot 0); fine-tuning gains more than 7 at every boot delay. On Azure and Huawei 2025 the check moves both ways (Azure up to 3.3 points better, Huawei 2025 7.7 worse at boot 0, 4.2 better at boot 6); fine-tuned is below the check in every cell |
| So the gain comes from each app's own past, not from training longer (B07, B10) | ✓ | README sentence asserted; fine-tuned < check in all 9 cells |
| Lesson: each app's own data helps; it clearly wins where traffic repeats each day; elsewhere it closes part of the gap but does not pass HPA (B08) | ✓ | rows above; "where traffic repeats each day" as noted in the interpretation row |
| Next: write up what this project found, in a report and a skill file (B09) | ✓ | plan, not a result; README "Then: final tests, report, `SKILL.md`." asserted ("final tests" left out of the narration, per the brief); no next project is named (section 0 regex) |
| Recap card lines (B10) | ✓ | restate the rows above; every line asserted as a phrase in section 0 |
| Tests pass (not shown) | ✓ | `pytest` "31 passed" (evidence/pytest_stdout.txt) |
| No week numbers, no "week", no em dashes, no names other than Laksh D., no next project | ✓ | make_evidence.py section 0 bans em dashes in the beat sheet, scenes.py and these documents, and "week", "last week", banned names and a next project in the narration, props and scenes.py (SOURCES.md cites the data and method authors) |

Notes:
- The B06 and B07 numbers are the stored interquartile means; each was recomputed from the 15 runs' per-app scores in
  this run and equals the stored value to 0.005.
- The 9:16 cut uses shorter props, not asserted by make_evidence.py, each a shorter wording of a checked line (see
  BUILD-LOG.md).
