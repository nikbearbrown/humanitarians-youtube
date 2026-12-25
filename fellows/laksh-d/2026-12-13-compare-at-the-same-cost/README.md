# Compare at the Same Cost

- **Week:** 7–13 Dec 2026 · **Group:** RL Environment
- **Project:** Predictive Autoscaling with Reinforcement Learning
- **Project Managers:** Dhruv P. and Dev S.
- **Code:** [lakshdhamija/rl-autoscaler](https://github.com/lakshdhamija/rl-autoscaler), commit [aea2690](https://github.com/lakshdhamija/rl-autoscaler/commit/aea2690)
- **Frictional log:** [FRICTIONAL.md](FRICTIONAL.md)
- **This week's project update:** [What We Tried, and What We Found](../2026-12-13-what-we-tried/README.md)
- **Beat sheets:** [landscape](beat_sheet.json) · [vertical](vertical/beat_sheet.json)

## Topic

How to compare two autoscalers fairly. Every autoscaler trades cost against late requests: more servers buy fewer late requests. So a new policy is only better if it has fewer late requests at the same cost. Run the baseline (HPA) at many targets to draw its curve, read its late requests at the new policy's cost, and score each app alone. Two shortcuts make the new policy look better than it is: a few baseline points joined by straight lines (the real curve bends below them) and adding all apps together (a few large apps decide). This project used both shortcuts before; with the fair comparison, the agent's gain on Huawei 2023 is 2 to 9%, not 10 to 13%.

## Human and AI work

- **Laksh D.:** reviewed the topic, the results and this video.
- **Claude Code:** wrote the evidence script, the narration, the beat sheets and `scenes.py`; rendered both versions and ran the toolkit checks.
- **Voice:** Kokoro `af_bella`, an AI voice. The video says so in its first beat.

## Reproduce

- **Toolkit:** brutalist.art commit `3a6d3979` (Fellow Tier `ai-explainer` with the `hai` persona).
- **Source:** `lakshdhamija/rl-autoscaler` at `aea2690`. Data: Azure Functions Trace 2019 (CC-BY 4.0) and Huawei Cloud traces 2023 and 2025 (CC BY 4.0).
- **Numbers on screen:** `evidence/make_evidence.py` computes every number from the repository (HPA at 76 targets on the example app, the 15 runs in `results/ppo-rebuild-all`, the scores in `results/evaluate-val-*.json`) and writes `evidence/evidence.json`. Recorded run: [`evidence/pytest_stdout.txt`](evidence/pytest_stdout.txt).
- **Checks:** [FACTCHECK.md](FACTCHECK.md), [SOURCES.md](SOURCES.md).

## Watch and review

| Version | Resolution | Length | SHA-256 |
|---|---|---|---|
| Landscape | 3840×2160 | 2:21 | `bb13aad80733bb6e50e68c60821b9572c86498898ea0d413a82fafa4038f3ba3` |
| Vertical | 2160×3840 | 2:21 | `a4020b452de4f7d6bbcc3856c55c4d431fc137035dd2c0b62be95c5d2799715b` |

- **Files:** `SameCost_LakshD.mp4` (landscape) and `SameCost_LakshD-vertical.mp4` in `Week6-Dec-7/` of the [project Drive folder](https://drive.google.com/drive/folders/1IqLdBcMUEMXJP-JBYhMP7OVyV81zTXX3?usp=drive_link).
- **PM review:** pending.
