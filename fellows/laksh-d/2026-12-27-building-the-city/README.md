# Building a City for an AI Taxi Driver

- **Week:** 21–27 Dec 2026
- **Individual project:** AI Taxi Driver · **Group project:** RL environments and Iacon Autonomics
- **Project Managers:** Dhruv P. and Dev S.
- **Code:** [lakshdhamija/rl-taxi-driver](https://github.com/lakshdhamija/rl-taxi-driver), commit [6f0cbc1](https://github.com/lakshdhamija/rl-taxi-driver/commit/6f0cbc1)
- **Videos:** [Drive folder](https://drive.google.com/drive/folders/1FVdW2hbeMggLqfC_UVzv4kcKvk4oDWec?usp=drive_link)
- **Frictional log:** [FRICTIONAL.md](FRICTIONAL.md)
- **This week's project update:** [Can an AI Drive a Taxi Better?](../2026-12-27-can-an-ai-drive-a-taxi/README.md)
- **Beat sheets:** [landscape](beat_sheet.json) · [vertical](vertical/beat_sheet.json)

## Topic

How New York City will be rebuilt from real 2013 taxi trips, so an AI taxi driver can practise in it. Each usable recorded trip will become a passenger at the same place and time, with the same fare. The agent will see its zone, the time and how long its shift has left; it will stay or move to a neighbouring zone; and it will earn the fare and recorded tip minus the driving cost.

A small made-up example shows two ways this can go wrong. Paid one point per ride, the best choice is the park; paid the fare minus the driving cost, it is the station. And if the city makes airport rides too easy to find, the airport looks best although it really loses money. So the city will be checked first: a simulated driver copies real drivers' choices, and its earnings must match what they really earned.

This is the plan. The city is not built yet, and no agent was trained for this video.

## Human and AI work

- **Laksh D.:** set the topic, asking for a video about this project instead of a general lesson.
- **Claude Code:** wrote the evidence script, the narration, the beat sheets and `scenes.py`; rendered both versions and ran the toolkit checks.
- **Voice:** Kokoro `af_bella`, an AI voice. The video says so in its first beat.

## Reproduce

- **Toolkit:** brutalist.art commit `3a6d3979` (Fellow Tier `ai-explainer` with the `hai` persona).
- **Numbers on screen:** made up, and labelled so. `evidence/make_evidence.py` computes each one and checks the plan's wording against the code repository's README.
- **Checks:** [FACTCHECK.md](FACTCHECK.md), [SOURCES.md](SOURCES.md).

## Watch and review

| Version | Resolution | Length | SHA-256 |
|---|---|---|---|
| Landscape | 3840×2160 | 2:18 | `215fd7d6ff3b07a9c07a697319c2166c6da765b8326dd6136c490dd7d89f6a67` |
| Vertical | 2160×3840 | 2:18 | `cefc50ed1a63badacb361bb180d1b9a85d7df6d990b5ba86654f03685d5e6c05` |

- **Files:** `BuildingTheCity_LakshD.mp4` and `BuildingTheCity_LakshD-vertical.mp4` in `Week8-Dec-21/` of the [project Drive folder](https://drive.google.com/drive/folders/1IqLdBcMUEMXJP-JBYhMP7OVyV81zTXX3?usp=drive_link).
- **PM review:** pending.
