# FACTCHECK: Real Servers, Honest Tests

Source of truth: the rl-autoscaler repository @ c1b4565 ("Calibrated servers, rebuilt data with a validation group,
Huawei 2025", 2026-12-06, clean tree). First checked on the uncommitted working tree (source PENDING, on top of
67df2c1); re-run at c1b4565 with all 122 input SHA-256 unchanged and every value identical. `evidence/make_evidence.py`
recomputes every number below and asserts it against the brief; it stops on any difference. Keys are paths in
`evidence/evidence.json`. Validation results only: no test set is opened or scored (no `*.test.json`, no
`results/test-log.tsv` exists; the script checks this without opening anything). Checked 2026-12-06.

| Claim (beat) | Verdict | Evidence key / derivation |
|---|---|---|
| The fellow is Laksh D.; the voice is an AI voice; the project is his, built with help from Claude Code (B00) | ✓ | narration is Kokoro af_bella; beat sheet `metadata.fellow` asserted "Laksh D." |
| PPO (Proximal Policy Optimization, a reinforcement learning algorithm) picks the target of HPA (Horizontal Pod Autoscaler) each minute, 40% to 90%; servers = load / (600 x target) (B02) | ✓ | train.py Headroom targets; policies.ThresholdPolicy; env `capacity_per_server` 600 |
| HPA is the only baseline: one fixed target for every app, compared at the same cost (B02, B07) | ✓ | README Approach; frontier.rule_late_at, linear between targets 0.4 to 0.9 (the shared block of evaluate-val.json) |
| Each episode draws a boot delay, trained 0, 1, 2, 4, 6 minutes; 3 and 5 kept for tests; scored at 0 to 6 (B03) | ✓ | `boots` (train.TRAIN_BOOT_DELAYS, TEST_BOOT_DELAYS); 40 resets draw exactly the training set |
| The agent sees the boot delay (B03) | ✓ | the observation's last value is boot delay / 10 (one value longer than before) |
| Pods start in 0.8 s at the median, 99% within 15 s, 2.07 million cold starts, Huawei 2025 (B03) | ✓ | `coldstarts` recomputed from 31 Region 2 files: n 2,072,823, median 0.827 s, p99 15.02 s, 98.99% within 15 s (rounds to 99%); matches the README |
| Virtual machines start in 56 s to 124 s on average (Hao et al., IEEE CLOUD 2021) (B03) | ✓ | `vm_s`, README (AWS 56 s, GCP 124 s); the reason the delay is swept to 6 minutes |
| Request cost: this minute's run time over the function's median on training days, capped 0.2x to 5x; HPA scales on work = requests x cost (B03) | ✓ | `cost.cap`; training-day medians equal 1; env check: 1,000 requests at cost 1.5 give HPA a load of 1,500 |
| The day shown: function pri-147, training day 24 (B03 chart) | ✓ | `cost.shown`, `cost.day`, `cost.series`: the function whose 5-95 spread is closest to the pooled spread, its median day by spread; middle 90% of training minutes 0.72x to 1.43x |
| Earlier test sets: the agent beat HPA at equal cost on unseen days at every boot delay, even 3 and 5 (B04) | ✓ | `calibrated` medians of the 15 normal-history runs: Azure unseen days -21% to -9%, Huawei unseen days -10% to -9%, at least 12 of 15 runs better at every boot |
| On bursty Azure held-out apps, HPA led at 5 and 6 minutes (B04) | ✓ | `calibrated.azure/test_apps` +2.0% and +3.8%, 4 of 15 runs better; at 4 minutes +0.35% with 7 of 15 (about even); bursty: README (4 of the 5 Azure held-out apps 2 to 4 times burstier) |
| These were the earlier test sets, before the rebuild (B04 narration "earlier test sets") | ✓ | runs of kind "calibrated" in results/ppo-calibrated, against calibrated.json's HPA curves |
| Apps are now picked on training days only; an old Huawei check looked at unseen days (B05) | ✓ | every data/*.json `selection` starts "measured on the training days only"; README phrase asserted |
| At least 100 requests a minute, so counting noise does not dominate; before 500 a minute, judged on every day (B05) | ✓ | every app's training-day mean is at least 100; README phrase asserted; 67df2c1 Azure file "mean >= 500", 19 apps |
| Azure 2019: 67 apps (35 training, 12 validation, 20 held out); Huawei 2023: 49 functions (26, 8, 15); Huawei 2025: 41 functions (22, 7, 12) (B05) | ✓ | `datasets` |
| Every design choice is made on validation apps; the test sets are scored once, at the end, and every look is logged (B06) | ✓ | README Approach phrase asserted; evaluate.py and modal_train.py write test-log.tsv; no test-log.tsv exists yet |
| Azure and Huawei drawn equally often in training (B06) | ✓ | train.real_traffic draws a domain group uniformly; `DOMAINS` azure, huawei |
| Ranges: apps resampled 1,000 times, interquartile mean (IQM) of 9 runs, 95% range (B07) | ✓ | `samples`; ev.iqm is the mean of the middle half; percentiles 2.5 and 97.5 in ev.compare; README cites Agarwal et al., NeurIPS 2021 |
| Validation, against HPA with one shared target: 10 to 13% fewer late requests on Huawei 2023 (B00, B07, B09) | ✓ | `val.Huawei 2023` IQM -12.7, -12.4, -9.8 at boots 0/3/6; every range below zero; 9, 9, 8 of 9 runs better |
| On Azure and Huawei 2025, not yet: even, or slightly behind (B00, B01, B07, B09) | ✓ | `val.Azure` -0.3, +2.4, +2.6 (ranges touch or cross zero; 6, 0, 1 of 9 better); `val.Huawei 2025` +3.5, +5.1, +3.8 (4 of 9 at each); at boot 3 the range [1.5, 24.8] is entirely above zero, so HPA is ahead there. Not called a tie (coordinator correction) |
| The agent clearly beats HPA on one dataset of three (B01) | ✓ | the two rows above |
| Next: find out why the agent does not beat HPA everywhere yet and fix that, then run the locked test once (B08, B09) | ✓ | plan, not a result; kept general by the coordinator; no specific fix named |
| No week numbers, no em dashes, no surname, no 1995 or 1998 data | ✓ | make_evidence.py section 7 bans these strings in the beat sheet and scenes.py |

Notes:
- The 9:16 cut uses shorter props, not asserted by make_evidence.py, each a shorter wording of a checked line: B00
  command "calibrate the simulator from measured data, rebuild the tests, score the agent against HPA on validation
  apps only"; B00 output "Huawei 2023: 10 to 13% fewer late", "Azure, Huawei 2025: not yet", "Servers: measured
  delays"; B01 ends "on 1 of 3 datasets."
