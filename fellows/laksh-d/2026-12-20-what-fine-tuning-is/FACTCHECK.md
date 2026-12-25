# FACTCHECK: What Fine-Tuning Is

Source of truth: rl-autoscaler @ 1cc0a23 (1cc0a23ebe1ae55e0768faa07b16d47aa001d934, main, clean checkout, 2026-12-17,
"Fine-tune a copy of each agent for each validation app, with a longer-training check"), parent aea2690. The work was
first read as an uncommitted working tree on top of aea2690 (recorded then as PENDING); the commit holds the same
content, and the evidence was re-run on it. `evidence/make_evidence.py` asserts HEAD, the clean tree and the parent;
reads `scripts/modal_train.py` (STEPS, FINETUNE_STEPS, FIRST_SCORED_DAY and the lines that build each copy and each
check run) and `train.finetune`; imports `scripts/evaluate.py` (TARGETS, hpa_eval, change, point, iqm, rule_late_at,
load_runs); runs HPA at all 76 targets on the three validation sets at boot delays 0, 3 and 6 minutes (684 runs,
training days only); and recomputes every main score of the original agents, the check runs and the fine-tuned copies,
stopping on any difference from the stored results or from the values the narration was written for.
`evidence/evidence.json` keeps the SHA-256 of all 65 input files; keys below refer to it. The repo's `git status
--porcelain --ignored` is the same before and after the run (asserted). `pytest -q` at 1cc0a23: 31 passed
(`evidence/pytest_stdout.txt`). Validation data only: no test set was opened or scored (asserted: no `*.test.json`,
no `results/test-log.tsv`). Checked 2026-12-17.

Status: checked 2026-12-17 by Claude Code (delegated by Laksh D.); every row is PASS, CORRECTED or EXEMPT.

| # | Beat | Claim (as spoken / shown) | Verdict | Source / derivation |
|---|---|---|---|---|
| 1 | B00 | The voice is an AI voice; the project is Laksh D.'s own work, built with help from Claude Code | PASS | Kokoro af_bella; `metadata.ai_disclosure` |
| 2 | B00 | Composer: "scoring 405 fine-tuned copies"; output lines: keep training a copy on one app's data; score on later days, against HPA; check: the original, trained longer | PASS | `copies` 405; rows 6, 9, 11, 12 below |
| 3 | B01 | A general model can be good almost everywhere and the best nowhere; fine-tuning makes a copy for one case | EXEMPT | General framing for the cold open, not a claim about this project's agent (which trails HPA on Azure and Huawei 2025, row 18). The second half is row 4 |
| 4 | B02 | Fine-tuning: copy a model trained on many examples, keep training the copy briefly on one small, specific set of data | PASS | General: Howard and Ruder 2018 (fine-tune a model trained on a large general corpus on the target task's data), see SOURCES.md. Here: `steps` 3,000,000 on `train_apps` 61 apps (Azure and Huawei 2023); the copy gets `finetune_steps` 300,000 more (a tenth) on one app's days 2 to 7 (modal_train.py `finetune_one`, asserted lines) |
| 5 | B02 | Same model, same settings; only the data changes | PASS | `train.finetune`: "Same PPO settings as the shared run", the agent's own late penalty and seed (`meta["penalty"], meta["seed"]`), `model.learn` on the loaded model (asserted strings) |
| 6 | B02 | On screen: general model 3,000,000 steps, 61 training apps; the copy +300,000 steps, one app, days 2 to 7 | PASS | `steps`, `train_apps`, `finetune_steps`, `finetune_days` = [2, 7] |
| 7 | B02 | A new hire who knows the job, learning one team's routines | EXEMPT | Stated as an analogy on screen ("an analogy:") and in speech ("Like ..."); no factual claim |
| 8 | B03 | The model here is a reinforcement learning (RL) agent that scales an app's servers | PASS | `src/rl_autoscaler/env.py`: "Each minute the agent adds or removes servers" |
| 9 | B03 | This app bursts at the same time each day: busiest hour 8:00 or 9:00 on 24 of 26 days; ten days shown | CORRECTED | `example_app`: pri-60, a Huawei Cloud 2023 validation app (huawei2023_private); `peak_hours` of its 26 training days, `peak_same` 24 (day 14 peaks at 21:00, day 16 at 10:00); all 10 days shown peak at 8:00 or 9:00 (asserted). Hours are the trace clock (minute 0 = day 1, 00:00); the time zone is unknown, so the narration says "each day", not "each morning" as the brief had it. Chart: hourly mean of requests per minute |
| 10 | B03 | Its copy can learn that pattern | PASS | All 15 fine-tuned copies of pri-60 beat HPA there at boot delay 3 min (`reading.copies_below_curve` 15); README: "the gain comes from the app's own past, not from training longer" (asserted). Worded "can learn", not "learned" |
| 11 | B04 | Rule one: train on days two to seven, score on days eight onward | PASS | `finetune_days` [2, 7] for every validation app (data.episodes "val" names; day 1 is the one history day that the forecast-1d agent reads, `history_days` 1); scoring uses 7 history days, so every policy and HPA are scored from day 8 (`FIRST_SCORED_DAY` 8; `scored_days`: Huawei 2023 public 8 to 19, private 8 to 26, Azure 8 to 10, Huawei 2025 8 to 24). On screen: "train: days 2 to 7", "score: from day 8" |
| 12 | B04 | Otherwise it may only have memorized | PASS | General statement of why held-out scoring is used; worded "may" |
| 13 | B05 | The Kubernetes Horizontal Pod Autoscaler (HPA) runs at seventy-six targets, 20% to 95%, on the same app and days | PASS | `targets` [76, 20, 95] (`evaluate.TARGETS`); every policy's app has the same days and the same requests as HPA's run (asserted per app, `np.allclose`) |
| 14 | B05 | Compare late requests at the same cost; late = not served in the minute it arrives | PASS | `evaluate.change` reads HPA's late requests at the policy's own cost (`rule_late_at`); `env.py`: "requests not served in the minute they arrive count as late" |
| 15 | B05 | On screen: on the example app at boot delay 3 min, the copy runs 20.5 servers with 0.79% late; HPA at the same cost 1.62% | PASS | `reading`: the fine-tuned copy with the median score of the 15 on pri-60 (penalty 0.3, seed 2), `copy` [20.478, 0.7898], `hpa_late_at` 1.6216, `change` -51.29%. x axis = average billed servers over a scored day (cost per day / 1440; booting servers are billed too) |
| 16 | B06 | Rule three: train the original the same extra steps on general data; if that improves too, the gain came from training longer | PASS | modal_train.py `more_one`: the same agents, `FINETUNE_STEPS` 300,000 more, on `TRAIN_ON["all"]` (Azure and Huawei 2023 training apps), asserted lines; README: "The check row trains the same agents 300,000 more steps on the training apps instead of one app." (asserted) |
| 17 | B07 | 405 copies, 15 agents times 27 apps | PASS | `copies` 405 = `agents` 15 x `val_apps` (Azure 12 + Huawei 2023 8 + Huawei 2025 7 = 27); 405 copies on file (asserted); README "(405 copies)" (asserted) |
| 18 | B07 | Huawei 2023: the copies have 11 to 16% fewer late requests than HPA at the same cost (shown -16.3 / -15.2 / -11.0 at boot delay 0 / 3 / 6 min) | PASS | `scores.finetuned["Huawei 2023"]` [-16.32, -15.16, -11.03], the main score in results/evaluate-val-ppo-forecast-1d+ppo-forecast-1d-more+ppo-forecast-1d-finetuned.json recomputed (IQM over 15 runs of the median over apps); 14, 15, 14 of 15 runs below 0 (`better`); words (11, 16) asserted |
| 19 | B07 | The check barely moved: four to seven percent (shown -6.8 / -6.9 / -3.6; original agents -8.7 / -5.6 / -3.5) | PASS | `scores.check["Huawei 2023"]` [-6.80, -6.90, -3.62], `scores.original["Huawei 2023"]` [-8.69, -5.59, -3.53]; the check moves less than 2 points from the original at every boot delay, the copies more than 7 (asserted); words (4, 7) asserted; README "The check row barely moves" (asserted) |
| 20 | B08 | On Azure and Huawei 2025 the copies got closer to HPA but stayed behind (Azure +0.9 / +2.9 / +3.6, original +2.9 / +9.1 / +10.1; Huawei 2025 +13.9 / +10.1 / +3.1, original +21.3 / +29.2 / +13.7) | PASS | `scores.finetuned` Azure [0.87, 2.91, 3.58], Huawei 2025 [13.94, 10.05, 3.06]; `scores.original` Azure [2.92, 9.08, 10.09], Huawei 2025 [21.29, 29.21, 13.66]; 0 < copy < original at every boot delay (asserted); README "brings Azure and Huawei 2025 closer to HPA, still above it" (asserted) |
| 21 | B08 | Fine-tuning cannot add information the data does not have | PASS | General principle (the copy trains only on its app's own earlier days); README: "Azure traffic often does not repeat from one day to the next" (asserted) |
| 22 | B09 | Recap card lines | PASS | Restate rows 4, 5, 11, 13, 16 |
| 23 | B10 | Your-turn prompt | EXEMPT | A prompt for the viewer, no claim |
| 24 | B11 | What Fine-Tuning Is. At Humanitarians AI. | EXEMPT | Title and channel |

Numbers spoken: "four hundred and five", "fifteen", "twenty-seven", "eleven to sixteen", "four to seven",
"seventy-six targets", "days two to seven", "days eight onward", "twenty twenty-three", "twenty twenty-five". Every one
maps to a row above; the evidence script's EXPECT table holds the rounded values and the words (11 to 16, 4 to 7), and
asserts the phrases in the beat sheet.
