# Laksh D.

**Agreement end date (per Fellows roster):** February 28, 2027

**Role:** Software Engineer  
**GitHub:** [@lakshdhamija](https://github.com/lakshdhamija)  
**Individual project:** [AI Taxi Driver](https://github.com/lakshdhamija/rl-taxi-driver), from 21 Dec 2026. Before that: [Predictive Autoscaling with Reinforcement Learning](https://github.com/lakshdhamija/rl-autoscaler)  
**Group project:** [RL environments and Iacon Autonomics](../project-managers/README.md#program-roster)  
**Project managers:** [Dhruv P. and Dev S.](../project-managers/README.md#program-roster)

- **Agreement period:** 28 Oct to 30 Nov 2026; renewed for 1 Dec 2026 to 28 Feb 2027
- **Drive:** [project videos folder](https://drive.google.com/drive/folders/1IqLdBcMUEMXJP-JBYhMP7OVyV81zTXX3?usp=drive_link)
- **Hours:** [HOURS.md](HOURS.md)

## Research question: AI Taxi Driver

Can a reinforcement learning (RL) agent that decides where to wait earn more per hour than real New York City taxi drivers, on days it never trained on? The plan is in the [project README](https://github.com/lakshdhamija/rl-taxi-driver#readme).

## Research question: Predictive Autoscaling

Can a reinforcement learning (RL) policy scale servers up before traffic spikes arrive, and miss fewer latency targets than threshold autoscaling at equal or lower cost?

Threshold autoscalers, such as the Kubernetes Horizontal Pod Autoscaler, react to load after it arrives. New servers take time to boot, so the extra capacity comes online after a spike has already caused latency misses. This project builds a simulated backend service with a server boot delay, driven by real traffic from the Azure Functions Trace 2019, trains a PPO policy on it, and compares the policy against threshold, fixed-capacity and simple forecast baselines on traffic patterns it was not trained on.

## Project work

| Week | Work | Result | Evidence | Log |
|---|---|---|---|---|
| 2–8 Nov | Environment, real Azure traffic, baselines | "Same time yesterday" cut late requests from 5.47% (Kubernetes rule) to 1.17% on 5 held-out apps | [Week 1 update](2026-11-08-week1-project-update/README.md) · [code](https://github.com/lakshdhamija/rl-autoscaler/commit/8b126bd) | [Frictional](2026-11-08-week1-project-update/FRICTIONAL.md) |
| 9–15 Nov | PPO agents, plain and residual, 30 runs on Modal | No agent beats "same time yesterday" at equal cost; the best ties it. The data has a weekly shape, so next comes multi-week data | [Week 2 update](2026-11-15-can-ppo-beat-yesterday/README.md) · [code](https://github.com/lakshdhamija/rl-autoscaler/commit/35e922d) | [Frictional](2026-11-15-can-ppo-beat-yesterday/FRICTIONAL.md) |
| 16–22 Nov | Multi-week Huawei traces; HPA as the only baseline; PPO that sets HPA's target; misleading-history training and test | At equal cost, PPO beats HPA in every run on 3 of 4 test sets (up to 57% fewer late requests), 8 of 15 on the bursty Azure held-out apps; with misleading history it still wins 76% of 360 cases when trained for it | [Week 3 update](2026-11-22-when-to-keep-spare-servers/README.md) · [code](https://github.com/lakshdhamija/rl-autoscaler/commit/a886c1b) | [Frictional](2026-11-22-when-to-keep-spare-servers/FRICTIONAL.md) |
| 23–29 Nov | Presentation to the RL group; web-server logs (NASA, ClarkNet, 1995) as traffic the agents never saw | Trained on serverless only, the agents mostly lose to HPA on web traffic (NASA 2 of 15 runs better, ClarkNet 4 of 15), which is 3 to 6 times burstier | [Week 4 update](2026-11-29-tested-on-web-traffic/README.md) · [slides](2026-11-26-weekly-presentation/slides.html) · [code](https://github.com/lakshdhamija/rl-autoscaler/commit/9ce5367) | [Frictional](2026-11-29-tested-on-web-traffic/FRICTIONAL.md) |
| 30 Nov – 6 Dec | Presentation to the RL group; servers from measured boot delays and request costs; tests that cannot leak (training-day selection, validation group, locked test); Huawei Cloud 2025 | On validation, the agent beats HPA on Huawei 2023 (10 to 13% fewer late requests at the same cost); not yet on Azure or Huawei 2025 | [Week 5 update](2026-12-06-real-servers-honest-tests/README.md) · [slides](2026-12-03-weekly-presentation/slides.html) · [code](https://github.com/lakshdhamija/rl-autoscaler/commit/c1b4565) | [Frictional](2026-12-06-real-servers-honest-tests/FRICTIONAL.md) |
| 7–13 Dec | Presentation to the RL group; stricter scoring (each app against HPA at 76 targets, at the same cost); 13 versions of the agent: PPO, DQN, RecurrentPPO, tuned settings, training data and extra inputs, 189 runs | No version beats HPA on Azure or Huawei 2025. On Huawei 2023, plain PPO has 2 to 9% fewer late requests at the same cost; the earlier 10 to 13% came from a looser scoring. The agent wins only where traffic repeats each day | [Week 6 update](2026-12-13-what-we-tried/README.md) · [slides](2026-12-10-weekly-presentation/slides.html) · [code](https://github.com/lakshdhamija/rl-autoscaler/commit/aea2690) | [Frictional](2026-12-13-what-we-tried/FRICTIONAL.md) |
| 14–20 Dec | Presentation to the RL group; a copy of each agent fine-tuned for each validation app on that app's earlier days (405 copies), and a check that trains the agents longer instead | Fine-tuned copies beat HPA on Huawei 2023 at every boot delay (11 to 16% fewer late requests at the same cost); Azure comes within 1 to 4% of HPA and Huawei 2025 within 3 to 14%, both still behind. The check barely moves, so the gain comes from each app's own data | [Week 7 update](2026-12-20-a-copy-for-each-app/README.md) · [slides](2026-12-17-weekly-presentation/slides.html) · [code](https://github.com/lakshdhamija/rl-autoscaler/commit/1cc0a23) | [Frictional](2026-12-20-a-copy-for-each-app/FRICTIONAL.md) |
| 21–27 Dec | Presentation to the RL group; new project, AI Taxi Driver: data sources, project plan, first look at the 2013 trips | 173 million trips in 2013. 19:00 has about 6 times the trips of 5:00, and the busiest pickup spots move from Midtown and uptown on a weekday morning to downtown on Saturday night. No simulator or agent yet | [Week 8 update](2026-12-27-can-an-ai-drive-a-taxi/README.md) · [slides](2026-12-24-weekly-presentation/slides.html) · [code](https://github.com/lakshdhamija/rl-taxi-driver/commit/6f0cbc1) | [Frictional](2026-12-27-can-an-ai-drive-a-taxi/FRICTIONAL.md) |

## Topic explainers

Narration voice: Kokoro `af_bella`, kept for the whole series.

| Week | Topic | Evidence | Log |
|---|---|---|---|
| 2–8 Nov | What real cloud traffic looks like | [Explainer](2026-11-08-what-real-cloud-traffic-looks-like/README.md) | [Frictional](2026-11-08-what-real-cloud-traffic-looks-like/FRICTIONAL.md) |
| 9–15 Nov | What PPO is, in plain words | [Explainer](2026-11-15-what-is-ppo/README.md) | [Frictional](2026-11-15-what-is-ppo/FRICTIONAL.md) |
| 16–22 Nov | When history misleads | [Explainer](2026-11-22-when-history-misleads/README.md) | [Frictional](2026-11-22-when-history-misleads/FRICTIONAL.md) |
| 23–29 Nov | When test data looks different | [Explainer](2026-11-29-when-test-data-looks-different/README.md) | [Frictional](2026-11-29-when-test-data-looks-different/FRICTIONAL.md) |
| 30 Nov – 6 Dec | Look at the test set only once | [Explainer](2026-12-06-test-set-once/README.md) | [Frictional](2026-12-06-test-set-once/FRICTIONAL.md) |
| 7–13 Dec | Compare at the same cost | [Explainer](2026-12-13-compare-at-the-same-cost/README.md) | [Frictional](2026-12-13-compare-at-the-same-cost/FRICTIONAL.md) |
| 14–20 Dec | What fine-tuning is | [Explainer](2026-12-20-what-fine-tuning-is/README.md) | [Frictional](2026-12-20-what-fine-tuning-is/FRICTIONAL.md) |
| 21–27 Dec | Building a city for an AI taxi driver | [Explainer](2026-12-27-building-the-city/README.md) | [Frictional](2026-12-27-building-the-city/FRICTIONAL.md) |

## Next steps

- Week of 2 Nov: environment, baselines, real traffic, fitted synthetic traffic, tests (done).
- Week of 9 Nov: PPO with Stable-Baselines3 on Modal, plain and residual (done).
- Week of 16 Nov: Huawei multi-week traces; HPA as the only baseline; PPO that sets HPA's target; misleading-history training and test (done).
- Week of 23 Nov: web-server logs as traffic the agents never saw (done).
- Week of 30 Nov: servers from measured boot delays and request costs; apps picked on training days only, a validation group and locked test sets; Huawei Cloud 2025 (done).
- Week of 7 Dec: stricter scoring; 13 versions of the agent compared (done).
- Week of 14 Dec: fine-tune a copy of the agent for each app on its earlier days, with a longer-training check (done).
- Week of 21 Dec: AI Taxi Driver, data sources, plan and a first look at the trips (done).
- Week of 28 Dec: one month of the 2013 trips in detail.
- Still to do for the autoscaler: report and `SKILL.md`.

## Hours

- [Weekly hours](HOURS.md)

## Renewal requests

- [25 Nov 2026: renewal for 1 Dec 2026 to 28 Feb 2027](renewal-requests/2026-11-25-renewal-request.md)
