# Can an AI Drive a Taxi Better?

- **Week:** 21–27 Dec 2026
- **Individual project:** AI Taxi Driver · **Group project:** RL environments and Iacon Autonomics
- **Project Managers:** Dhruv P. and Dev S.
- **Slides:** [slides.html](../2026-12-24-weekly-presentation/slides.html)
- **Hours:** [HOURS.md](../HOURS.md)
- **Code:** [lakshdhamija/rl-taxi-driver](https://github.com/lakshdhamija/rl-taxi-driver), commit [6f0cbc1](https://github.com/lakshdhamija/rl-taxi-driver/commit/6f0cbc1)
- **Videos:** [Drive folder](https://drive.google.com/drive/folders/1FVdW2hbeMggLqfC_UVzv4kcKvk4oDWec?usp=drive_link)
- **Frictional log:** [FRICTIONAL.md](FRICTIONAL.md)
- **This week's explainer:** [Building a City for an AI Taxi Driver](../2026-12-27-building-the-city/README.md)

## This week's contribution

Question: can a reinforcement learning (RL) agent that decides where to wait earn more per hour than real taxi drivers in New York City?

Done:

- **Meeting:** presented the project and its plan to the RL group on 24 December.
- **Data:** the 2013 yellow taxi trips, in two copies. The public-records release has a coded driver ID, so real shifts can be rebuilt. NYC Open Data has no driver ID, but it answers questions without a download.
- **Plan:** what the agent sees, chooses and earns; the split (January to October for training, November and December opened once); the check the simulator must pass before any agent result.
- **First look:** a script that asks NYC Open Data for totals only.

| Finding | Value |
|---|---|
| Trips in 2013 | 173,179,759 |
| Average fare before tips, January to October | $12.31 |
| Busiest hour, average day | 19:00, 29,997 trips |
| Quietest hour, average day | 5:00, 4,757 trips |
| January trips with no usable pickup location | 275,583 (1.9%) |

The pickups also move: over Midtown and uptown on a Wednesday morning, Midtown in the evening, with the busiest spots downtown on a Saturday night.

Every number comes from [first_look.json](https://github.com/lakshdhamija/rl-taxi-driver/blob/6f0cbc1/data/first_look.json), written by [first_look.py](https://github.com/lakshdhamija/rl-taxi-driver/blob/6f0cbc1/scripts/first_look.py). The driver IDs are described by the release's page; the release itself is not opened yet.

- **Not done yet:** no simulator and no agent.
- **Blockers:** none.
- **Next:** one month of the 2013 trips in detail.

## Human and AI work

- **Laksh D.:** chose the project and its direction, and reviews the plan, the slides and the video.
- **Claude Code:** searched for the data, drafted the plan, wrote the script, and made the slides and the video under Laksh's direction.
- **Voice:** Kokoro `af_bella`, an AI voice. The video says so in its first beat.

## Reproduce

- **Toolkit:** brutalist.art commit `3a6d3979` (Fellow Tier `ai-explainer` with the `hai` persona).
- **Numbers on screen:** `evidence/make_evidence.py` checks each one against `data/first_look.json` in the code repository.
- **Checks:** [FACTCHECK.md](FACTCHECK.md), [SOURCES.md](SOURCES.md). **Beat sheets:** [landscape](beat_sheet.json) · [vertical](vertical/beat_sheet.json)

## Watch and review

| Version | Resolution | Length | SHA-256 |
|---|---|---|---|
| Landscape | 3840×2160 | 2:19 | `dff45e81cd11c41d050c69d5b37b1dd646012cf59ad9b893b1b77c8ef2bb3467` |
| Vertical | 2160×3840 | 2:19 | `b55aa91092a074d5c5a2c476eb33a8602931f874366a49fed7660940dcced107` |

- **Files:** `TaxiDriver_LakshD.mp4` and `TaxiDriver_LakshD-vertical.mp4` in `Week8-Dec-21/` of the [project Drive folder](https://drive.google.com/drive/folders/1IqLdBcMUEMXJP-JBYhMP7OVyV81zTXX3?usp=drive_link).
- **PM review:** pending.
