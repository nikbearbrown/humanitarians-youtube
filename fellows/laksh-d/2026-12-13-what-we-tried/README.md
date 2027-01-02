# What We Tried, and What We Found

- **Week:** 7–13 Dec 2026 · **Group:** RL Environment
- **Project:** Predictive Autoscaling with Reinforcement Learning
- **Project Managers:** Dhruv P. and Dev S.
- **Slides:** [slides.html](../2026-12-10-weekly-presentation/slides.html)
- **Code:** [lakshdhamija/rl-autoscaler](https://github.com/lakshdhamija/rl-autoscaler), commit [aea2690](https://github.com/lakshdhamija/rl-autoscaler/commit/aea2690)
- **Frictional log:** [FRICTIONAL.md](FRICTIONAL.md)
- **This week's explainer:** [Compare at the Same Cost](../2026-12-13-compare-at-the-same-cost/README.md)
- **Beat sheets:** [landscape](beat_sheet.json) · [vertical](vertical/beat_sheet.json)

## This week's contribution

Question: can any version of the agent beat the Kubernetes Horizontal Pod Autoscaler (HPA) on all three datasets, when each app is scored against HPA at the same cost?

Built:

- **Stricter scoring:** each app is compared with HPA run at 76 targets (20% to 95%), at the agent's own cost. One run's score is the median over the apps, and a version's score is the mean of the middle half of its 15 runs (5 late penalties × 3 seeds). The earlier scoring used 6 HPA targets and added all apps together, which made the agent look better than it is.
- **13 versions of the agent, 189 runs:** three learning methods (PPO, DQN, RecurrentPPO), PPO settings tuned with Optuna, four groups of training data, and four extra inputs (feedback from the last hour, a forecast from yesterday, the rise that forecast predicts, and how closely today matches yesterday).

Result on the validation apps, which the agent never trained on. Plain PPO, change in late requests against HPA at the same cost:

| Validation set | Boot 0 min | Boot 3 min | Boot 6 min |
|---|---|---|---|
| Huawei 2023 | -8.6% | -5.8% | -1.9% |
| Azure | +5.0% | +7.2% | +6.6% |
| Huawei 2025 | +26.6% | +23.3% | +15.9% |

No version beats HPA on Azure or Huawei 2025, and DQN and the tuned settings do worse than plain PPO. The agent wins only where traffic repeats each day. All 13 versions are in the [code README](https://github.com/lakshdhamija/rl-autoscaler#everything-tried-week-of-7-dec).

Next: fine-tune a copy of the agent for each app on that app's earlier days, against HPA tuned for each app on the same days.

## Human and AI work

- **Laksh D.:** chose what to try, reviewed the code, the results and this video, and presented the results to the RL group.
- **Claude Code:** wrote the scoring, the new inputs and the training scripts under Laksh's direction; wrote the narration, the beat sheets and `scenes.py`; rendered both versions and ran the toolkit checks.
- **Voice:** Kokoro `af_bella`, an AI voice. The video says so in its first beat.

## Reproduce

- **Toolkit:** brutalist.art commit `3a6d3979` (Fellow Tier `ai-explainer` with the `hai` persona).
- **Source:** `lakshdhamija/rl-autoscaler` at `aea2690`. Data: Azure Functions Trace 2019 (CC-BY 4.0) and Huawei Cloud traces 2023 and 2025 (CC BY 4.0).
- **Numbers on screen:** `evidence/make_evidence.py` computes every number from the repository (the 189 runs in `results/`, the scores in `results/evaluate-val-*.json`) and writes `evidence/evidence.json`. Recorded run: [`evidence/pytest_stdout.txt`](evidence/pytest_stdout.txt).
- **Checks:** [FACTCHECK.md](FACTCHECK.md), [SOURCES.md](SOURCES.md).

## Watch and review

| Version | Resolution | Length | SHA-256 |
|---|---|---|---|
| Landscape | 3840×2160 | 2:24 | `f0fd331f955fac18f87fd74c38bd25e4c05eedf446b37a4fbb4a4fd773281998` |
| Vertical | 2160×3840 | 2:24 | `b92e0f6860b5fbc728cd046f8a871acec4fdc6f09738700679343731620ec873` |

- **Files:** `WhatWeTried_LakshD.mp4` (landscape) and `WhatWeTried_LakshD-vertical.mp4` in `Week6-Dec-7/` of the [project Drive folder](https://drive.google.com/drive/folders/1IqLdBcMUEMXJP-JBYhMP7OVyV81zTXX3?usp=drive_link).
- **PM review:** pending.
