# Weekly hours: Laksh D.

Reconstructed after each week from dated work records (commits, documents, messages), not logged live.

| Week | Project work | Eng. hrs | Topic explainer | Reporting hrs | Total |
|---|---|---|---|---|---|
| 28 Oct – 1 Nov | Onboarding and project research | 12.0 | | 1.5 | 13.5 |
| 2–8 Nov | [Project week 1: environment, real traffic, baselines](2026-11-08-week1-project-update/README.md) | 21.5 | [What real cloud traffic looks like](2026-11-08-what-real-cloud-traffic-looks-like/README.md) | 3.0 | 24.5 |
| 9–15 Nov | [Project week 2: PPO agents, weekly pattern](2026-11-15-can-ppo-beat-yesterday/README.md) | 16.5 | [What PPO is, in plain words](2026-11-15-what-is-ppo/README.md) | 3.5 | 20.0 |
| 16–22 Nov | [Project week 3: multi-week traffic, RL against HPA](2026-11-22-when-to-keep-spare-servers/README.md) | 16.0 | [When history misleads](2026-11-22-when-history-misleads/README.md) | 4.0 | 20.0 |
| 23–29 Nov | [Project week 4: web traffic the agents never saw](2026-11-29-tested-on-web-traffic/README.md) | 16.0 | [When test data looks different](2026-11-29-when-test-data-looks-different/README.md) | 4.0 | 20.0 |
| 30 Nov – 6 Dec | [Project week 5: calibrated servers, honest tests](2026-12-06-real-servers-honest-tests/README.md) | 16.0 | [Look at the test set only once](2026-12-06-test-set-once/README.md) | 4.0 | 20.0 |
| 7–13 Dec | [Project week 6: what we tried, and what we found](2026-12-13-what-we-tried/README.md) | 16.0 | [Compare at the same cost](2026-12-13-compare-at-the-same-cost/README.md) | 4.0 | 20.0 |
| 14–20 Dec | [Project week 7: a copy for each app](2026-12-20-a-copy-for-each-app/README.md) | 16.0 | [What fine-tuning is](2026-12-20-what-fine-tuning-is/README.md) | 4.0 | 20.0 |
| 21–27 Dec | [Project week 8: AI Taxi Driver, data and plan](2026-12-27-can-an-ai-drive-a-taxi/README.md) | 16.0 | [Building a city for an AI taxi driver](2026-12-27-building-the-city/README.md) | 4.0 | 20.0 |
| **To date** | | **146.0** | | **32.0** | **178.0** |

**Eng. hrs** is engineering, research and onboarding for the predictive autoscaling project, and from 21 Dec for the AI Taxi Driver project. **Reporting hrs** is the weekly progress video, explainer production and documentation.

Evidence for each week's work (reports, videos, Frictional logs) is in [README.md](README.md).

## Weekly breakdown

### 28 Oct – 1 Nov (onboarding)

| Activity | Hours | Record / artifact |
|---|---|---|
| Onboarding: agreement and HR paperwork | 3.5 | |
| Coordination with the project managers on project direction | 0.5 | |
| Independent research: RL environments, Gymnasium, autoscaling approaches, candidate project ideas | 8.0 | |
| Learning the video pipeline (HR walkthrough, Brutalist workflow docs) | 1.5 | |
| **Total** | **13.5** | |

### 2–8 Nov (project week 1)

| Activity | Hours | Record / artifact |
|---|---|---|
| Onboarding: PM sync, team-work repo rules, Drive and Discord setup, HR paperwork | 5.0 | team-work project folder |
| Research and proposal: existing RL environments, AIOpsLab, other fellows' projects; proposal approved | 5.5 | team-work project README |
| Simulator: Gymnasium environment, baselines, 13 tests | 4.0 | [rl-autoscaler commit 8b126bd](https://github.com/lakshdhamija/rl-autoscaler/commit/8b126bd) |
| Real Azure traffic: analysis, fitted traffic generator, "same time yesterday" baseline | 4.5 | [rl-autoscaler README](https://github.com/lakshdhamija/rl-autoscaler#results-so-far) |
| Weekly RL meeting and demo | 2.5 | |
| Brutalist toolkit setup | 1.5 | |
| Progress video and topic explainer | 1.5 | week folders |
| **Total** | **24.5** | |

### 9–15 Nov (project week 2)

| Activity | Hours | Record / artifact |
|---|---|---|
| PPO training code: plain and residual PPO, 4 new tests | 4.5 | [rl-autoscaler commit 35e922d](https://github.com/lakshdhamija/rl-autoscaler/commit/35e922d) |
| Modal setup and two training batches (60 runs), cost against late requests chart | 3.5 | [rl-autoscaler README](https://github.com/lakshdhamija/rl-autoscaler#ppo-week-of-9-nov) |
| Results analysis, weekly pattern check, research on multi-week traces | 3.5 | rl-autoscaler README Plan |
| Learning PPO; reviewing the results (reward, late penalty, wait times of late requests) | 2.5 | [What PPO is](2026-11-15-what-is-ppo/README.md) |
| Weekly RL meeting, demo prep, PM communication | 2.5 | |
| Progress video and topic explainer | 3.5 | week folders |
| **Total** | **20.0** | |

### 16–22 Nov (project week 3)

| Activity | Hours | Record / artifact |
|---|---|---|
| Multi-week data: Huawei Cloud traces, selection and steadiness filter | 3.0 | `scripts/prepare_huawei.py` |
| Environment with 7 history days; rules seeing last week and an agent built on them (30 Modal runs), tried and set aside (not production autoscalers); tests | 2.5 | [rl-autoscaler commit a886c1b](https://github.com/lakshdhamija/rl-autoscaler/commit/a886c1b) |
| PPO that sets HPA's target, misleading-history training, Modal batch (30 runs), tests | 4.0 | `src/rl_autoscaler/train.py`, `scripts/modal_train.py` |
| Results against HPA at equal cost; misleading-history test; per-app analysis | 3.5 | [rl-autoscaler README](https://github.com/lakshdhamija/rl-autoscaler#rl-sets-hpas-target-week-of-16-nov), `scripts/stress.py` |
| Research: traffic datasets beyond serverless; limits of the simulator | 1.5 | rl-autoscaler README Plan |
| PM communication; reviewing results and planning next steps | 1.5 | |
| Progress video and topic explainer | 4.0 | week folders |
| **Total** | **20.0** | |

### 23–29 Nov (project week 4)

| Activity | Hours | Record / artifact |
|---|---|---|
| Presentation for the RL group: talk content, slide deck, Q&A prep (why PPO, the network) | 4.0 | |
| New test traffic: NASA, ClarkNet, Saskatchewan and BurstGPT logs into per-minute traces; noise rule | 4.0 | `scripts/prepare_new_domains.py` |
| Testing the 30 agents on web traffic; burstiness analysis | 3.5 | [rl-autoscaler README](https://github.com/lakshdhamija/rl-autoscaler#traffic-it-never-saw-week-of-23-nov), `scripts/new_domains.py` |
| README and results write-up | 1.5 | [rl-autoscaler commit 9ce5367](https://github.com/lakshdhamija/rl-autoscaler/commit/9ce5367) |
| Research and planning: what makes a fair generalization test; next steps | 2.0 | rl-autoscaler README Plan |
| PM communication | 1.0 | |
| Progress video and topic explainer | 4.0 | week folders |
| **Total** | **20.0** | |

### 30 Nov – 6 Dec (project week 5)

| Activity | Hours | Record / artifact |
|---|---|---|
| Calibrated servers: request cost from Huawei run times, boot delays of 0 to 6 minutes from cold-start data, retraining on Modal | 5.0 | [rl-autoscaler commit c1b4565](https://github.com/lakshdhamija/rl-autoscaler/commit/c1b4565) |
| Rebuilt data: apps picked on training days only, a validation group, Huawei Cloud 2025 dataset | 4.0 | `scripts/prepare_huawei2025.py` |
| Evaluation with confidence ranges, and a locked test that is logged | 2.0 | `scripts/evaluate.py` |
| Experiments to improve the agent, and a check of where it does not win | 3.5 | `results/` |
| Weekly RL meeting and preparation | 1.5 | [slides](2026-12-03-weekly-presentation/slides.html) |
| Progress video and topic explainer, weekly report | 4.0 | week folders |
| **Total** | **20.0** | |

### 7–13 Dec (project week 6)

| Activity | Hours | Record / artifact |
|---|---|---|
| Stricter scoring: each app against HPA at 76 targets at the same cost, ranges from resampling apps and runs, pass criteria | 3.0 | `scripts/evaluate.py` |
| Forecast, rise and match inputs from yesterday's traffic; 60 training runs on Modal | 4.0 | [rl-autoscaler commit aea2690](https://github.com/lakshdhamija/rl-autoscaler/commit/aea2690) |
| Scoring all 13 versions of the agent and finding why they stop at the same level | 3.5 | `results/evaluate-val-*.json` |
| Removing unused code and data | 1.0 | [rl-autoscaler commit aea2690](https://github.com/lakshdhamija/rl-autoscaler/commit/aea2690) |
| Research: fine-tuning for each app, and possible next environments | 2.0 | |
| Weekly RL meeting and preparation | 2.5 | [slides](2026-12-10-weekly-presentation/slides.html) |
| Progress video and topic explainer, weekly report | 4.0 | week folders |
| **Total** | **20.0** | |

### 14–20 Dec (project week 7)

| Activity | Hours | Record / artifact |
|---|---|---|
| Fine-tuning a copy of each agent for each validation app, and the longer-training check, on Modal | 5.0 | [rl-autoscaler commit 1cc0a23](https://github.com/lakshdhamija/rl-autoscaler/commit/1cc0a23) |
| Scoring the copies against HPA for each app; results in the code README | 2.0 | `results/evaluate-val-ppo-forecast-1d+ppo-forecast-1d-more+ppo-forecast-1d-finetuned.json` |
| Research: next environment (data sources, earlier work, agent environments) | 6.5 | |
| Weekly RL meeting and preparation | 2.5 | [slides](2026-12-17-weekly-presentation/slides.html) |
| Progress video and topic explainer, weekly report | 4.0 | week folders |
| **Total** | **20.0** | |

### 21–27 Dec (project week 8)

| Activity | Hours | Record / artifact |
|---|---|---|
| Choosing the project; research on taxi data sources | 5.5 | |
| Project plan: environment, scoring, tests, weekly schedule | 4.0 | [plan](https://github.com/lakshdhamija/rl-taxi-driver#readme) |
| First look at the 2013 trips: script and checks | 4.0 | [rl-taxi-driver commit 6f0cbc1](https://github.com/lakshdhamija/rl-taxi-driver/commit/6f0cbc1) |
| Weekly RL meeting and preparation | 2.5 | [slides](2026-12-24-weekly-presentation/slides.html) |
| Progress video and topic explainer, weekly report | 4.0 | week folders |
| **Total** | **20.0** | |
