# FACTCHECK: Tested on Web Traffic

Source of truth: lakshdhamija/rl-autoscaler @ 9ce5367 ("Test the agents on web-server traffic they never saw",
2026-11-29): `results/new-domains.json`, `results/stress-hpa.json`, `results/ppo-hpa/*.json` (30 runs), the processed
NASA and ClarkNet traces and their metadata, `scripts/prepare_new_domains.py`, `scripts/new_domains.py`, and the raw
Saskatchewan and BurstGPT logs in `data/raw`. `evidence/make_evidence.py` recomputes every number below and asserts it
against the brief; it stops on any difference and on uncommitted repo changes. Keys are paths in `evidence/evidence.json`.
Checked 2026-11-29.

| Claim (beat) | Verdict | Evidence key / derivation |
|---|---|---|
| The only baseline is HPA (Kubernetes Horizontal Pod Autoscaler) at fixed targets 40-90% (B02, B05, B06) | ✓ | `targets`; `curves` = HPA at each target (new_domains.py) |
| PPO (Proximal Policy Optimization, a reinforcement learning (RL) algorithm) picks HPA's target every minute; servers = requests / (600 x target) (B02) | ✓ | train.HEADROOM_TARGETS; policies.ThresholdPolicy; `cluster.capacity` 600 |
| Previously, on serverless test traffic, 53 of 60 runs beat HPA at the same cost (B02, B09) | ✓ | `serverless.per_panel` 15/15/15/8 (normal history), recomputed from stress-hpa.json scenario "normal" with frontier.rule_late_at |
| The same 30 agents, no retraining, on web traffic never used in training (B00, B03) | ✓ | new-domains.json runs = the 30 results/ppo-hpa stems; data/*.json `train_apps` [] |
| NASA Kennedy Space Center web server, 1995: 62 days, 38.8 requests a minute (B03) | ✓ | `logs.nasa` (days, mean of the raw per-minute counts) |
| Two gaps in NASA's log: 28 Jul 13:33-31 Jul 23:59 and 1 Aug 14:53-3 Aug 04:35 (empty minutes); the second a hurricane shutdown (B03 narration "two gaps") | ✓ | `nasa_gaps` (every run of 6+ empty hours in the trace); hurricane per the repo's data notes |
| ClarkNet, an internet provider in Baltimore, 1995: 14 days, 165 requests a minute (B03) | ✓ | `logs.clarknet` (165.1) |
| Days 1-7 are history; NASA days 28-34 skipped; days 35-41 have real misleading history; 48, 7 and 7 days tested (B03, B05, B06) | ✓ | `logs.*.history_days`, `gap_days`, `after_gap_days`, `served_days`, `days` |
| Saskatchewan log averages 7.8 requests a minute, below the 16-a-minute rule (B04) | ✓ | `rejected.usask_mean` (raw log, prepare_new_domains.clf_minutes, same span rule) ; `rejected.min_mean` |
| Below 16 a minute, counting noise alone passes 25% (B04) | ✓ | 1/sqrt(16) = 25% (`rejected.noise_at_min_pct`); prepare_new_domains docstring |
| BurstGPT AI requests: almost empty first week, 3 weeks with no requests (B04) | ✓ | `rejected.burstgpt` (ChatGPT API log, days 1-121: 279 requests in days 1-7, asserted, vs 39,756 a day on average; no requests on days 93-113) |
| BurstGPT: days from 0 to over 100,000 requests (B04; portrait "0 to 100,000+ requests a day") | ✓ | `rejected.burstgpt.min_day_requests` 0, `max_day_requests` 241,854 (ChatGPT API log, BurstGPT_1.csv + BurstGPT_2.csv, daily = Timestamp // 86400); asserted min 0 and max over 100,000. Replaces "days 500 times apart" (repo docstring), which no single ratio supports when some days have no requests |
| NASA: 2 of 15 runs better than HPA at equal cost (normal history), 1 of 15 (misleading history) (B00, B06, B09) | ✓ | `score.nasa` (better, lo -7/+97 and -10/+126) |
| NASA, week after the gaps: 0 of 15 and 1 of 15 (B06) | ✓ | `score.nasa-after-gaps` (+4/+139, -14/+208) |
| ClarkNet: 4 of 15 and 4 of 15 (B00, B06, B09) | ✓ | `score.clarknet` (-5/+146, -20/+119) |
| Most dots sit above HPA's line (B05) | ✓ | 78 of the 90 run results (30 runs x 3 panels) are worse than HPA at equal cost; `score.*.better` sums to 12 |
| Burstiness: NASA 0.311, ClarkNet 0.221; training apps median 0.048 (Huawei), 0.065 (Azure); 3 to 6 times burstier (B00, B07, B09) | ✓ | `burstiness.web`, `burstiness.train_median` (24 Huawei and 14 Azure training apps, served days), `burstiness.ratios` 3.40-6.48 |
| Partly counting noise: low request rates scaled up to 50 servers (B07) | ✓ | data.scale (busiest 1% of history minutes at 14,700 requests, about 35 of 50 servers); `cluster.max_servers` 50; Poisson floor 2/sqrt(pi x mean) per served day = 0.185 (NASA) and 0.088 (ClarkNet), above zero and below the measured values (`burstiness.noise_floor`) |
| HPA needs no training; the agent learned on smoother traffic (B07) | ✓ | HPA is a fixed rule (policies.ThresholdPolicy); training medians above are 3-6 times lower |
| RL trained only on serverless does not yet carry over to web traffic (B01, B08) | ✓ | the score card above; README "Traffic it never saw" |
| Next: varied training traffic, balanced, with bursty apps and a validation group; simulated servers calibrated from Huawei's per-minute instance and CPU data; one whole dataset kept out as the test (B08) | ✓ | README Plan (next step); plan, not a result |
| AI disclosure (B00) | ✓ | narration is Kokoro af_bella; the project is Laksh's, built with help from Claude Code |
