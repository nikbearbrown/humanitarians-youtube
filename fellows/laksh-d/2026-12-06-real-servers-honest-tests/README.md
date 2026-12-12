# Real Servers, Honest Tests

- **Week:** 30 Nov – 6 Dec 2026 · **Group:** RL Environment
- **Project:** Predictive Autoscaling with Reinforcement Learning
- **Project Managers:** Dhruv P. and Dev S.
- **Slides:** [slides.html](../2026-12-03-weekly-presentation/slides.html)
- **Code:** [lakshdhamija/rl-autoscaler](https://github.com/lakshdhamija/rl-autoscaler), commit [c1b4565](https://github.com/lakshdhamija/rl-autoscaler/commit/c1b4565)
- **Frictional log:** [FRICTIONAL.md](FRICTIONAL.md)
- **This week's explainer:** [Look at the Test Set Only Once](../2026-12-06-test-set-once/README.md)
- **Beat sheets:** [landscape](beat_sheet.json) · [vertical](vertical/beat_sheet.json)

## This week's contribution

Question: does the agent still beat the Kubernetes Horizontal Pod Autoscaler (HPA) when the simulated servers behave like measured ones and the tests cannot leak?

Built:

- **Measured servers:** each episode draws a boot delay of 0 to 6 minutes, which the agent sees; 3 and 5 minutes are kept for testing. The range comes from Huawei's 2025 cold-start traces (pods start in 0.8 s at the median, 99% within 15 s) and virtual machine start-up of 56 s to 124 s (Hao et al., IEEE CLOUD 2021). Requests carry their measured cost from Huawei's per-minute run times, so HPA scales on work, like CPU.
- **Honest tests:** apps are picked on training days only, each with at least 100 requests per minute; every design choice is made on a validation group; the test sets are scored once, at the end, and every look is logged; results come with 95% ranges from resampling the apps 1,000 times.
- **Newer data:** Huawei Cloud 2025 (41 functions, 31 days), next to Azure 2019 (67 apps) and Huawei 2023 (49 functions).

Result:

- On the earlier test sets, the agent beat HPA at the same cost on unseen days at every boot delay, including 3 and 5 minutes it never trained on. On the bursty Azure held-out apps, HPA led at 5 and 6 minutes.
- On the rebuilt validation sets, against HPA with one target for every app, change in late requests at the same cost (9 runs):

| Validation set | Boot 0 min | Boot 3 min | Boot 6 min |
|---|---|---|---|
| Huawei 2023 | -12.7% | -12.4% | -9.8% |
| Azure | -0.3% | +2.4% | +2.6% |
| Huawei 2025 | +3.5% | +5.1% | +3.8% |

The agent clearly beats HPA on Huawei 2023, where every range is below zero. On Azure and Huawei 2025 it does not yet: even, or slightly behind.

Next: find out why the agent does not beat HPA everywhere yet and fix that, then run the locked test once.

## Human and AI work

- **Laksh D.:** chose the plan for the week, asked to replace old traffic data with recent data, and reviewed the code, the results and this video.
- **Claude Code:** wrote the data, simulator and evaluation code under Laksh's direction; wrote the narration, the beat sheets and `scenes.py`; rendered both versions and ran the toolkit checks.
- **Voice:** Kokoro `af_bella`, an AI voice. The video says so in its first beat.

## Reproduce

- **Toolkit:** brutalist.art commit `3a6d3979` (Fellow Tier `ai-explainer` with the `hai` persona).
- **Source:** `lakshdhamija/rl-autoscaler` at `c1b4565`. Data: Azure Functions Trace 2019 (CC-BY 4.0) and Huawei Cloud traces 2023 and 2025 (CC BY 4.0).
- **Numbers on screen:** `evidence/make_evidence.py` computes every number from the repository (`results/calibrated.json`, `results/evaluate-val.json`, `data/*.json`) and writes `evidence/evidence.json`. Recorded run: [`evidence/pytest_stdout.txt`](evidence/pytest_stdout.txt).
- **Checks:** [FACTCHECK.md](FACTCHECK.md), [SOURCES.md](SOURCES.md).

## Watch and review

| Version | Resolution | Length | SHA-256 |
|---|---|---|---|
| Landscape | 3840×2160 | 2:05 | `132d3ebf7d8741f2d3a636974f8b43999cea6b77436734fa84f5e38a1c115508` |
| Vertical | 2160×3840 | 2:05 | `51ced066d913845ce7435a90d96c303b30003f1d4f63c67da434e71abc37330a` |

- **Files:** `HonestTests_LakshD.mp4` (landscape) and `HonestTests_LakshD-vertical.mp4` in `Week5-Nov-30/` of the [project Drive folder](https://drive.google.com/drive/folders/1IqLdBcMUEMXJP-JBYhMP7OVyV81zTXX3?usp=drive_link).
- **PM review:** pending.
