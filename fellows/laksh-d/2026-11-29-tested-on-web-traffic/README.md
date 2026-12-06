# Tested on Web Traffic

- **Week:** 23–29 Nov 2026 · **Group:** RL Environment
- **Project:** Predictive Autoscaling with Reinforcement Learning
- **Project Managers:** Dhruv P. and Dev S.
- **Slides:** [slides.html](../2026-11-26-weekly-presentation/slides.html)
- **Code:** [lakshdhamija/rl-autoscaler](https://github.com/lakshdhamija/rl-autoscaler), commit [9ce5367](https://github.com/lakshdhamija/rl-autoscaler/commit/9ce5367)
- **Frictional log:** [FRICTIONAL.md](FRICTIONAL.md)
- **This week's explainer:** [When Test Data Looks Different](../2026-11-29-when-test-data-looks-different/README.md)
- **Beat sheets:** [landscape](beat_sheet.json) · [vertical](vertical/beat_sheet.json)

## This week's contribution

Question: does the agent that beats the Kubernetes Horizontal Pod Autoscaler (HPA) on serverless traffic also beat it on traffic of another kind, which it never saw?

Built: two public web-server logs from 1995 as test-only traffic, counted per minute: NASA Kennedy Space Center (62 days, with two gaps in its log, one from a hurricane shutdown) and ClarkNet (14 days). A trace needs at least 16 requests per minute, so the Saskatchewan log does not qualify; BurstGPT's LLM requests are too irregular for now. The 30 trained agents and HPA run on them with no retraining. I also presented the project to the RL group.

Result, each run against HPA at the same cost:

| Test set (days) | Trained on normal history | Trained with misleading history |
|---|---|---|
| NASA (48) | 2 of 15 runs better | 1 of 15 |
| NASA, the week after the log gaps (7) | 0 of 15 | 1 of 15 |
| ClarkNet (7) | 4 of 15 | 4 of 15 |

Trained only on serverless traffic, the agent mostly loses to HPA on web traffic, which is 3 to 6 times burstier (partly counting noise at low request rates). The same weakness as on the bursty Azure held-out apps.

Next: calibrate the simulated servers from Huawei's real instance and CPU data; train on varied, balanced traffic with bursty apps; retrain once; test on whole traffic types left out of training.

## Human and AI work

- **Laksh D.:** set the goal of beating HPA on traffic the agent never saw, chose the plan for the week, asked how a new kind of app would be handled, and reviewed the code, the results and this video.
- **Claude Code:** wrote the data and test scripts under Laksh's direction; wrote the narration, the beat sheets and `scenes.py`; rendered both versions and ran the toolkit checks.
- **Voice:** Kokoro `af_bella`, an AI voice. The video says so in its first beat.

## Reproduce

- **Toolkit:** brutalist.art commit `3a6d3979` (Fellow Tier `ai-explainer` with the `hai` persona).
- **Source:** `lakshdhamija/rl-autoscaler` at `9ce5367`. Data: NASA and ClarkNet WWW logs, Internet Traffic Archive (ita.ee.lbl.gov), freely redistributable.
- **Numbers on screen:** `evidence/make_evidence.py` computes every number from the repository (`results/new-domains.json`, `data/*.json`) and writes `evidence/evidence.json`. Recorded run: [`evidence/pytest_stdout.txt`](evidence/pytest_stdout.txt).
- **Checks:** [FACTCHECK.md](FACTCHECK.md), [SOURCES.md](SOURCES.md).

## Watch and review

| Version | Resolution | Length | SHA-256 |
|---|---|---|---|
| Landscape | 3840×2160 | 2:10 | `9c9965e7e8f0691582777fa580262ec7b7cae34a294bffb95326f6089dea9ed2` |
| Vertical | 2160×3840 | 2:10 | `d15b6c1f8dea5619f947696ac776204cd69fd6d065e42b3ec33c4e8f1ac3fe11` |

- **Files:** `WebTraffic_LakshDhamija.mp4` (landscape) and `WebTraffic_LakshDhamija-vertical.mp4` in `Week4-Nov-23/` of the [project Drive folder](https://drive.google.com/drive/folders/1IqLdBcMUEMXJP-JBYhMP7OVyV81zTXX3?usp=drive_link).
- **PM review:** pending.
