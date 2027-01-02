# A Copy for Each App

- **Week:** 14–20 Dec 2026 · **Group:** RL Environment
- **Project:** Predictive Autoscaling with Reinforcement Learning
- **Project Managers:** Dhruv P. and Dev S.
- **Slides:** [slides.html](../2026-12-17-weekly-presentation/slides.html)
- **Code:** [lakshdhamija/rl-autoscaler](https://github.com/lakshdhamija/rl-autoscaler), commit [1cc0a23](https://github.com/lakshdhamija/rl-autoscaler/commit/1cc0a23)
- **Frictional log:** [FRICTIONAL.md](FRICTIONAL.md)
- **This week's explainer:** [What Fine-Tuning Is](../2026-12-20-what-fine-tuning-is/README.md)
- **Beat sheets:** [landscape](beat_sheet.json) · [vertical](vertical/beat_sheet.json)

## This week's contribution

Question: does a copy of the agent, fine-tuned on one app's own earlier days, beat the Kubernetes Horizontal Pod Autoscaler (HPA) on that app at the same cost?

Built:

- **One fine-tuned copy per app:** the 15 "forecast, 1 day" agents (5 late penalties × 3 seeds), one copy for each of the 27 validation apps (12 Azure, 8 Huawei 2023, 7 Huawei 2025): 405 copies. Each copy trains 300,000 more steps on its app's days 2 to 7. It is scored on days 8 onward, the same days as every earlier result, against HPA at 76 targets at the same cost.
- **Why this agent:** it reads only yesterday. Plain PPO reads seven days back, and Azure has only days 1 to 10, so plain PPO has no days left to fine-tune on.
- **A check:** the same 15 agents trained 300,000 more steps on the training apps instead of one app.

Result on the validation apps. Fine-tuned copies, change in late requests against HPA at the same cost:

| Validation set | Boot 0 min | Boot 3 min | Boot 6 min |
|---|---|---|---|
| Huawei 2023 | -16.3% | -15.2% | -11.0% |
| Azure | +0.9% | +2.9% | +3.6% |
| Huawei 2025 | +13.9% | +10.1% | +3.1% |

Before fine-tuning the same agents scored -8.7 / -5.6 / -3.5% on Huawei 2023, +2.9 / +9.1 / +10.1% on Azure and +21.3 / +29.2 / +13.7% on Huawei 2025. On Huawei 2023, 14, 15 and 14 of the 15 runs beat HPA. Azure and Huawei 2025 come closer to HPA but stay behind. The check is behind the fine-tuned copies in all nine cells, so the gain comes from each app's own data, not from training longer. Details are in the [code README](https://github.com/lakshdhamija/rl-autoscaler#one-fine-tuned-copy-per-app-week-of-14-dec).

Next: write up what this project found, in a report and `SKILL.md`.

## Human and AI work

- **Laksh D.:** chose to fine-tune a copy per app, reviewed the code, the results and this video, and presented the results to the RL group.
- **Claude Code:** wrote the fine-tuning and the check under Laksh's direction and ran them on Modal; wrote the narration, the beat sheets and `scenes.py`; rendered both versions and ran the toolkit checks.
- **Voice:** Kokoro `af_bella`, an AI voice. The video says so in its first beat.

## Reproduce

- **Toolkit:** brutalist.art commit `3a6d3979` (Fellow Tier `ai-explainer` with the `hai` persona).
- **Source:** `lakshdhamija/rl-autoscaler` at `1cc0a23`. Data: Azure Functions Trace 2019 (CC-BY 4.0) and Huawei Cloud traces 2023 and 2025 (CC BY 4.0).
- **Numbers on screen:** `evidence/make_evidence.py` re-runs HPA on the validation apps, recomputes the score of all 45 runs shown (15 before, 15 check, 15 fine-tuned) from the repository's `results/`, and writes `evidence/evidence.json`. Recorded run: [`evidence/pytest_stdout.txt`](evidence/pytest_stdout.txt).
- **Checks:** [FACTCHECK.md](FACTCHECK.md), [SOURCES.md](SOURCES.md).

## Watch and review

| Version | Resolution | Length | SHA-256 |
|---|---|---|---|
| Landscape | 3840×2160 | 2:26 | `5572b6c3259aa1beb39d1c669f01621dc9b9b057e42b9ba81b13597a3579f35b` |
| Vertical | 2160×3840 | 2:26 | `80e7d3285f66aba5e71dcd483b3cfffad8d29013c5cf844660e4b0473cfd8b4b` |

- **Files:** `CopyPerApp_LakshD.mp4` (landscape) and `CopyPerApp_LakshD-vertical.mp4` in `Week7-Dec-14/` of the [project Drive folder](https://drive.google.com/drive/folders/1IqLdBcMUEMXJP-JBYhMP7OVyV81zTXX3?usp=drive_link).
- **PM review:** pending.
