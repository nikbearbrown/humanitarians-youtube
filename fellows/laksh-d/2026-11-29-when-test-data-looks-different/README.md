# When Test Data Looks Different

- **Week:** 23–29 Nov 2026 · **Group:** RL Environment
- **Project:** Predictive Autoscaling with Reinforcement Learning
- **Project Managers:** Dhruv P. and Dev S.
- **Code:** [lakshdhamija/rl-autoscaler](https://github.com/lakshdhamija/rl-autoscaler), commit [9ce5367](https://github.com/lakshdhamija/rl-autoscaler/commit/9ce5367)
- **Frictional log:** [FRICTIONAL.md](FRICTIONAL.md)
- **This week's project update:** [Tested on Web Traffic](../2026-11-29-tested-on-web-traffic/README.md)
- **Beat sheets:** [landscape](beat_sheet.json) · [vertical](vertical/beat_sheet.json)

## Topic

Distribution shift: a learned model meets data unlike its training data. Our agent beat HPA in 53 of 60 runs on serverless traffic like its training data, and in 2 to 4 of 15 runs on web traffic that is 3 to 6 times burstier. HPA has no training, so it has nothing to shift away from. The explainer covers how to test for this honestly (leave a whole domain out), how to spot it (compare a simple statistic such as burstiness), and what helps (varied training data).

## Human and AI work

- **Laksh D.:** asked what happens when a new kind of app arrives, chose the topic and reviewed the results.
- **Claude Code:** wrote the evidence script, the narration and the scenes and rendered both versions.
- **Voice:** Kokoro `af_bella`, an AI voice. The video says so in its first beat.

## Reproduce

- **Toolkit:** brutalist.art commit `3a6d3979` (Fellow Tier `ai-explainer` with the `hai` persona).
- **Source:** `lakshdhamija/rl-autoscaler` at `9ce5367` (`scripts/new_domains.py`, `results/new-domains.json`).
- **Numbers on screen:** `evidence/make_evidence.py` computes every number from the repository and writes `evidence/evidence.json`.
- **Checks:** [FACTCHECK.md](FACTCHECK.md), [SOURCES.md](SOURCES.md).

## Watch and review

| Version | Resolution | Length | SHA-256 |
|---|---|---|---|
| Landscape | 3840×2160 | 2:16 | `1c137683d84eb4800e553831a948d9acf1e35cebb914929b61d1725aaa9c3ab5` |
| Vertical | 2160×3840 | 2:16 | `d9c8a4c3f6244c6b1aeff85d9c8f057172e275338af6820e4708dcc915e3f1b6` |

- **Files:** `DistributionShift_LakshDhamija.mp4` (landscape) and `DistributionShift_LakshDhamija-vertical.mp4` in `Week4-Nov-23/` of the [project Drive folder](https://drive.google.com/drive/folders/1IqLdBcMUEMXJP-JBYhMP7OVyV81zTXX3?usp=drive_link).
- **PM review:** pending.
