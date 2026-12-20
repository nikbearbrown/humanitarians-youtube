# What Fine-Tuning Is

- **Week:** 14–20 Dec 2026 · **Group:** RL Environment
- **Project:** Predictive Autoscaling with Reinforcement Learning
- **Project Managers:** Dhruv P. and Dev S.
- **Code:** [lakshdhamija/rl-autoscaler](https://github.com/lakshdhamija/rl-autoscaler), commit [1cc0a23](https://github.com/lakshdhamija/rl-autoscaler/commit/1cc0a23)
- **Frictional log:** [FRICTIONAL.md](FRICTIONAL.md)
- **This week's project update:** [A Copy for Each App](../2026-12-20-a-copy-for-each-app/README.md)
- **Beat sheets:** [landscape](beat_sheet.json) · [vertical](vertical/beat_sheet.json)

## Topic

What fine-tuning is, and how to test it fairly. Fine-tuning copies a model trained on many examples and keeps training the copy briefly on one small, specific set of data, with the same settings. The copy can learn patterns only its case has: here, a Huawei Cloud 2023 app whose busiest hour comes at the same time each day. Three rules keep the test fair: score the copy on data it never trained on (train on days 2 to 7, score from day 8), give the baseline the same chance (HPA at 76 targets on the same app and days, compared at the same cost), and run a check (train the original for the same extra steps on general data). In this project, 405 fine-tuned copies have 11 to 16% fewer late requests than HPA on Huawei 2023, while the check moves only 4 to 7%. On Azure and Huawei 2025 the copies get closer to HPA but stay behind.

## Human and AI work

- **Laksh D.:** reviewed the topic, the results and this video.
- **Claude Code:** wrote the evidence script, the narration, the beat sheets and `scenes.py`; rendered both versions and ran the toolkit checks.
- **Voice:** Kokoro `af_bella`, an AI voice. The video says so in its first beat.

## Reproduce

- **Toolkit:** brutalist.art commit `3a6d3979` (Fellow Tier `ai-explainer` with the `hai` persona).
- **Source:** `lakshdhamija/rl-autoscaler` at `1cc0a23`. Data: Azure Functions Trace 2019 (CC-BY 4.0) and Huawei Cloud traces 2023 and 2025 (CC BY 4.0).
- **Numbers on screen:** `evidence/make_evidence.py` re-runs HPA at 76 targets on the validation apps, recomputes the scores of the original, check and fine-tuned runs from the repository's `results/`, reads the example app's traffic, and writes `evidence/evidence.json`. Recorded run: [`evidence/pytest_stdout.txt`](evidence/pytest_stdout.txt).
- **Checks:** [FACTCHECK.md](FACTCHECK.md), [SOURCES.md](SOURCES.md).

## Watch and review

| Version | Resolution | Length | SHA-256 |
|---|---|---|---|
| Landscape | 3840×2160 | 2:19 | `32af394244e07a1f9308da4fdb6ad27de47162512d7f716854d059ad74f122fb` |
| Vertical | 2160×3840 | 2:19 | `f12e8ab95a8b3bbe2f886511ecdda0663a0816d0f70822b16dcdf25d0ba0c54d` |

- **Files:** `FineTuning_LakshD.mp4` (landscape) and `FineTuning_LakshD-vertical.mp4` in `Week7-Dec-14/` of the [project Drive folder](https://drive.google.com/drive/folders/1IqLdBcMUEMXJP-JBYhMP7OVyV81zTXX3?usp=drive_link).
- **PM review:** pending.
