# FACTCHECK: What We Tried, and What We Found

Source of truth: the rl-autoscaler repository @ aea2690 ("Score every agent version against HPA at the same cost, per
app; remove unused code and data", 2026-12-13, main, clean tree, on top of c1b4565). First checked on the uncommitted
working tree (source PENDING, on top of c1b4565); re-run at aea2690 with every input SHA-256 compared and every value
identical. `evidence/make_evidence.py` recomputes every number below and asserts it against the brief; it stops on any
difference. Keys are paths in `evidence/evidence.json`. Validation results only: no test set is opened or scored (no
`*.test.json` and no `results/test-log.tsv` exist; the script checks this without opening anything). Checked 2026-12-13.

| Claim (beat) | Verdict | Evidence key / derivation |
|---|---|---|
| The fellow is Laksh D.; the voice is an AI voice; the project is his, built with help from Claude Code (B00) | ✓ | narration is Kokoro af_bella; beat sheet `metadata.fellow` asserted "Laksh D." |
| Each minute a PPO (Proximal Policy Optimization) agent picks the target of HPA (Horizontal Pod Autoscaler), 40% to 90%, and HPA sets the servers (B02) | ✓ | `headroom` (train.HEADROOM_TARGETS 0.4 to 0.9, six values); README phrases "picks HPA's target utilization (40% to 90%) every minute" and "HPA turns that into a server count" asserted |
| Real traffic: Azure Functions 2019 (67 apps), Huawei Cloud 2023 (49 functions), Huawei Cloud 2025 (41 functions) (B02) | ✓ | `datasets` from data/*.json meta: Azure 35/12/20, Huawei 2023 26/8/15 (public and private files), Huawei 2025 22/7/12 (train/val/test) |
| HPA is the only baseline (B02 and every result) | ✓ | every score is evaluate.py's change against HPA's own curve; no other policy is shown |
| Fairer test: each app is compared with HPA alone, HPA run at 76 targets (20% to 95%), at the agent's own cost (B03) | ✓ | `targets` [76, 20, 95] (ev.TARGETS, steps of 1%); evaluate.compare source asserted (per app `change(point(r[i]), [point(c[i]) ...])`); README phrase asserted |
| One agent's score is the median over apps; the result is the mean of the middle half (interquartile mean) of 15 agents, 5 late penalties x 3 seeds (B03) | ✓ | `np.nanmedian(row[p])` in compare; ev.iqm([0..6, 100]) = 3.5 (mean of the middle half); `penalties` 5, `seeds` 3, `agents` 15 per folder |
| The worked example in the chart: one Huawei 2023 validation app, boot delay 0, one agent: -7.2% at that app, -8.2% over its 8 apps (B03) | ✓ | `example`: app pri-165, agent of late penalty 0.01, seed 2 (the middle agent of 15 by score), its app nearest its score; change -7.25, agent score -8.24; the 76-point HPA curve and the agent point are the repo's own `point()` values |
| The earlier test used HPA at only 6 targets and added all apps together (B04) | ✓ | `git show c1b4565:scripts/frontier.py` TARGETS 0.4 to 0.9 (six); c1b4565 evaluate.py pools apps (`point(w @ r)`); README "used HPA at 6 targets and pooled the apps, which flattered the agent" asserted |
| Previously: 10 to 13% fewer late requests on Huawei 2023; now 2 to 9% (B04) | ✓ | `old_huawei2023` -12.7, -12.4, -9.8 (the earlier project update's README table, 9 agents, and its evidence.json); now plain PPO -8.61, -5.80, -1.87 at boots 0/3/6 |
| The drop comes from the scoring, not from fewer agents (internal check, not shown) | ✓ | `nine_agents_now`: the same 9 agents (penalties 0.03, 0.1, 0.3) under the fairer test score -8.96, -7.49, -1.52, all weaker than -12.7, -12.4, -9.8 |
| 13 versions, 189 agents: 15 each, RecurrentPPO 9 (B05) | ✓ | `order` (13 folders, exactly the run folders in results/); `runs_total` 189 (run files, excluding *.more.json and *.test.json); README phrase asserted |
| What was tried: learning method (plain PPO, DQN or Deep Q-Network, RecurrentPPO), settings search (Optuna), training data (Azure only, Huawei 2023 only, adding Huawei 2025), extra inputs (feedback, forecast 7 days and 1 day, rise, rise + match) (B05) | ✓ | `versions.*.label/group`; every version's README "Everything tried" row matches its stored scores to 1 decimal |
| Plain PPO trains on Azure and Huawei 2023, never Huawei 2025 (B05 note) | ✓ | every plain run has kind "rebuild-all"; modal_train.py TRAIN_ON "all" = ("azure", "huawei") asserted |
| Plain PPO on validation apps, change in late requests vs HPA at the same cost, boots 0/3/6: Huawei 2023 -8.6/-5.8/-1.9%; Azure +5.0/+7.2/+6.6%; Huawei 2025 +26.6/+23.3/+15.9% (B06) | ✓ | `versions.ppo-rebuild-all.iqm` from results/evaluate-val-ppo-rebuild-all+ppo-rebuild-azure+ppo-rebuild-huawei.json, main iqm_pct; recomputed from the 15 agents' per-app scores (HPA re-run at 76 targets with evaluate.py's own functions) |
| "Up to nine percent fewer late requests" on Huawei 2023 (B06) | ✓ | -8.61 at boot 0 rounds to 9 |
| 14 of 15 plain PPO agents ahead of HPA on Huawei 2023 at boot delays 0 and 3 minutes; 10 at 6 (B06) | ✓ | `versions.ppo-rebuild-all.better.Huawei 2023` [14, 14, 10]; recomputed as the count of agent scores below zero |
| Each dot in the B06 chart is one agent's score (B06) | ✓ | `plain_agents`, recomputed; matches the earlier scratch computation (`scratch_graphdata` "matches") |
| Every version stops at about the same level: none beats HPA on Azure or Huawei 2025; none passes about ten percent on Huawei 2023 (B07) | ✓ | all 78 Azure and Huawei 2025 scores of the 13 versions are above zero (`ahead_cells` 0 and 0 of 39); best Huawei 2023 score of any version -9.61 (Huawei 2023 only, boot 0) rounds to ten; 33 of 39 Huawei 2023 cells below zero |
| Lesson: where traffic repeats each day, yesterday is a real signal and the agent wins; where it does not, the agent has nothing HPA lacks (B08) | ✓ | interpretation, as stated in the README: "The agent beats HPA only where traffic repeats each day."; "many bursts repeat at the same time each day"; "Azure traffic often does not repeat from one day to the next" (all asserted). The video does not say which data sets repeat |
| Next: fine-tune a copy of the agent for each app on its earlier days, against HPA tuned for each app on the same days (B09) | ✓ | plan, not a result; README plan phrase asserted |
| Recap card lines (B10) and cold-open output lines (B00) | ✓ | restate the rows above; "13 versions, 189 agents", "2 to 9% fewer late requests", "HPA at 76 targets" asserted in the props |
| No week numbers, no em dashes, no names other than Laksh D. | ✓ | make_evidence.py section 6 bans em dashes in the beat sheet, scenes.py and these documents, and week numbers, "last week" and other names in the beat sheet and scenes.py (SOURCES.md cites the data and method authors) |

Notes:
- The B06 bars and numbers are the stored interquartile means; the per-agent dots were recomputed in this run and their
  interquartile mean equals the stored value to 0.005 at every data set and boot delay.
- The 9:16 cut uses shorter props, not asserted by make_evidence.py, each a shorter wording of a checked line (see
  BUILD-LOG.md item 7).
