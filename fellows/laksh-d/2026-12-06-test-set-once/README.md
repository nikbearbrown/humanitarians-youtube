# Look at the Test Set Only Once

- **Week:** 30 Nov – 6 Dec 2026 · **Group:** RL Environment
- **Project:** Predictive Autoscaling with Reinforcement Learning
- **Project Managers:** Dhruv P. and Dev S.
- **Code:** [lakshdhamija/rl-autoscaler](https://github.com/lakshdhamija/rl-autoscaler), commit [c1b4565](https://github.com/lakshdhamija/rl-autoscaler/commit/c1b4565)
- **Frictional log:** [FRICTIONAL.md](FRICTIONAL.md)
- **This week's project update:** [Real Servers, Honest Tests](../2026-12-06-real-servers-honest-tests/README.md)
- **Beat sheets:** [landscape](beat_sheet.json) · [vertical](vertical/beat_sheet.json)

## Topic

Data leakage: the test set must not shape any choice. Training data fits the model, validation data makes every choice, and the test set is scored once, at the end. This project had a leak: the rule that picked the apps read every day, the unseen test days included, and a steadiness check dropped one Huawei function only for a spike on those days. Both selection scripts now judge each app on the training days only, every design choice is made on validation groups, and the test sets stay locked until one logged final run. With few apps, results come with a range: on Huawei validation it is below zero, on Azure it crosses zero, so no conclusion there yet.

## Human and AI work

- **Laksh D.:** reviewed the topic, the results and this video.
- **Claude Code:** wrote the evidence script, the narration, the beat sheets and `scenes.py`; rendered both versions and ran the toolkit checks.
- **Voice:** Kokoro `af_bella`, an AI voice. The video says so in its first beat.

## Reproduce

- **Toolkit:** brutalist.art commit `3a6d3979` (Fellow Tier `ai-explainer` with the `hai` persona).
- **Source:** `lakshdhamija/rl-autoscaler` at `c1b4565`; the selection code before the fix is at `67df2c1`.
- **Numbers on screen:** `evidence/make_evidence.py` computes every number from the repository and writes `evidence/evidence.json`. Recorded run: [`evidence/pytest_stdout.txt`](evidence/pytest_stdout.txt).
- **Checks:** [FACTCHECK.md](FACTCHECK.md), [SOURCES.md](SOURCES.md).

## Watch and review

| Version | Resolution | Length | SHA-256 |
|---|---|---|---|
| Landscape | 3840×2160 | 1:59 | `1dfd5a26947034b614bd13bdb4c7b6dea875e37b6a367f2d8eb811fd77e9ab62` |
| Vertical | 2160×3840 | 1:59 | `5fe8e09946e1ac201691e4870b114c60d82e1c8364550d9c4ef864bc4f62bf40` |

- **Files:** `TestSetOnce_LakshD.mp4` (landscape) and `TestSetOnce_LakshD-vertical.mp4` in `Week5-Nov-30/` of the [project Drive folder](https://drive.google.com/drive/folders/1IqLdBcMUEMXJP-JBYhMP7OVyV81zTXX3?usp=drive_link).
- **PM review:** pending.
