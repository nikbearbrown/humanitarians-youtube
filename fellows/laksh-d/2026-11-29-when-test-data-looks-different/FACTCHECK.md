# FACTCHECK: When Test Data Looks Different

Source of truth: lakshdhamija/rl-autoscaler @ 9ce5367 (clean checkout; "Test the agents on web-server traffic they never
saw", 2026-11-29), its `results/stress-hpa.json`, `results/new-domains.json`, `results/ppo-hpa/*.json`, the processed
traces in `data/`, and `evidence/make_evidence.py`, which recomputes every number below and stops on any difference from
the values the narration was written for. Keys refer to `evidence/evidence.json`. Checked 2026-11-29.
`pytest -q`: 13 passed (`evidence/pytest_stdout.txt`).

| Claim (beat) | Verdict | Evidence key / derivation |
|---|---|---|
| Narration is an AI voice; the project is Laksh's, built with help from Claude Code (B00) | ✓ | Kokoro af_bella; metadata.ai_disclosure |
| Composer: each agent run on 55 web-server days (B00) | ✓ | `web.nasa.days` 48 + `web.clarknet.days` 7 (`new_domains.py` test sets) |
| Composer results: serverless test data 53 of 60 runs beat HPA; NASA 2 of 15; ClarkNet 4 of 15 (B00, B02, B04) | ✓ | `serverless.better` / `runs`; `web.nasa.normal.better`; `web.clarknet.normal.better` (agents trained on normal history) |
| A learned model is only as good as its training data; a different test distribution can drop results; this is distribution shift (B01) | ✓ general | standard machine-learning definition; the reel's own example is B02 to B04 |
| HPA runs enough servers that each works near a target load (B02) | ✓ | `policies.py` ThresholdPolicy: desired = ceil(load / (capacity x target)), as Kubernetes documents it |
| The agent is reinforcement learning (RL), trained with Proximal Policy Optimization (PPO), and sets HPA's target every minute, 40% to 90% (B02) | ✓ | `train.py` Headroom + HEADROOM_TARGETS; `observation.targets_pct` |
| Server row: servers HPA runs for 6,000 requests a minute at each target (B02) | ✓ illustrative | load 6,000 is an illustration; servers = ceil(6000 / (600 x target)), `observation.capacity_per_server` = 600 |
| Trained on serverless traffic (B02) | ✓ | `train.py` ALL_DATA = Azure Functions 2019 + Huawei Cloud 2023 |
| 53 of 60: 4 serverless test sets x 15 runs, each against HPA at the same cost (B02) | ✓ | `results/stress-hpa.json` scenario "normal", the 15 models with bad_days 0, `frontier.rule_late_at` (linear between HPA targets); every run's cost is inside HPA's range (asserted); one square per run in `serverless.bits` |
| Tested with no retraining on 1995 web-server logs it never saw (B03) | ✓ | `new_domains.py` loads the trained models in `results/ppo-hpa`; `data/nasa1995_http.json`, `clarknet1995_http.json`: "test only (never trained on)" |
| Burstiness = mean minute-to-minute change over mean load (B03) | ✓ | `np.abs(np.diff(x)).mean() / x.mean()` on the concatenated served days (the day each episode acts on) |
| NASA 0.311, ClarkNet 0.221 (B03, B05) | ✓ | `burstiness.nasa` (48 served days, days 28-34 skipped as in `new_domains.py`), `burstiness.clarknet` (7 days) |
| Typical training apps about 0.05 to 0.07; bars "Huawei training, median 0.048", "Azure training, median 0.065" (B03, B05) | ✓ with note | `burstiness.huawei_median` (24 training functions, public + private), `azure_median` (14 apps), each app's served training days concatenated. 0.048 and 0.065 round to 0.05 and 0.07. "Typical" and "median" matter: a few training apps are burstier (2 Azure apps and 3 Huawei functions score above ClarkNet; ranges `azure_range`, `huawei_range`) |
| Chart: 90 minutes of a training app and of NASA, each over its own mean (B03) | ✓ example | `snippets.train` = Azure training app 73c0b04d day 8 (the app nearest the Azure median; app 0.067, this window 0.049); `snippets.nasa` = NASA day 11 (Tuesday 11 July 1995, a test day), window 0.287; minutes 600 to 690 |
| The same 15 trained runs as columns in every row (B04) | ✓ | runs ordered by (penalty, seed) in `serverless.bits` and `web.*.normal.bits` |
| NASA: 2 of 15 runs beat HPA; ClarkNet: 4 of 15; the agent mostly loses (B04) | ✓ with note | `web.nasa.normal` (`vs_pct`: -7.2%, -4.7% the two wins), `web.clarknet.normal` (-0.4%, -0.6%, -5.3%, -2.0%: two of the four wins are under 1%) |
| HPA has no training, so nothing to shift away from; it reads the current load (B05) | ✓ | ThresholdPolicy has no learned parameters and reads the last minute of load (`policies.py`) |
| The agent's data: traffic that changes slowly from minute to minute (B05) | ✓ | training medians 0.048 and 0.065 against the web logs' 0.221 and 0.311 |
| Part of the web burstiness is counting noise (B06) | ✓ | `prepare_new_domains.py` docstring and README: low request rates, scaled to the cluster, turn counting noise into bursts |
| The logs average 38.8 (NASA) and 165.1 (ClarkNet) requests a minute; narrated as "thirty-nine and one hundred sixty-five" (B06) | ✓ | `snippets.noise.nasa_mean`, `clarknet_mean`: mean of the logged counts, as in `data/*.json` "content" (NASA's mean includes the hurricane gap days) |
| In the cluster, one NASA request counts as 102.8 ("about a hundred") (B06) | ✓ | `snippets.noise.nasa_factor` = P99_TARGET 14,700 / 99th percentile of days 1-7 (143), `data.scale` (asserted equal to the served trace / logged counts) |
| Chart: 90 logged NASA minutes; axis relabelled 5.1k and 10.3k (B06) | ✓ | `snippets.noise.raw` (day 11, minutes 600 to 690); 50 x 102.8 = 5,140, 100 x 102.8 = 10,280 |
| A harsh test, but the shift is real (B06) | ✓ with note | `checks.noise_floor_estimate` (evidence.json only, not drawn): Poisson counting noise alone would give about 0.179 (NASA) and 0.086 (ClarkNet); the measured 0.311 and 0.221 are well above, and the training medians sit below both |
| What helps: test on a whole domain left out of training; measure a simple statistic before trusting new data; train on varied data, randomizing what can change (B07) | ✓ general | recommendations, not results; README Plan lists varied training traffic and one whole dataset left out as next steps |
| Randomized history alone, as previously: NASA 1 of 15, ClarkNet 4 of 15 (B07) | ✓ | `web.nasa.misleading.better`, `web.clarknet.misleading.better` (the 15 agents trained with misleading history, bad_days 0.3, from the earlier reel) |
| Verdict line "Web logs, 3 to 6 times burstier: 2 and 4 of 15" (B08) | ✓ | `burstiness.times` = [3.4, 6.4]: ClarkNet / Azure median to NASA / Huawei median; README says "3 to 6 times" |
| Other verdict lines (B08) | ✓ | the keys above |

No week numbers, no anecdotes, no em dashes in narration or on-screen text (checked by `grep` over beat_sheet.json and
scenes.py). "Previously" refers to the earlier misleading-history reel, never to a week.
