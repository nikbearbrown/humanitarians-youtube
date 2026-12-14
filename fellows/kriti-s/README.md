# Kriti S. — Humanitarians AI Fellow

**Agreement end date (per Fellows roster):** January 31, 2027

- **Role:** AI Engineer
- **Current Project:** Carry The Couch
- **Group:** RL Environment
- **GitHub:** [@KritiShahi](https://github.com/KritiShahi)
- **Current GitHub Repository:** [Carry The Couch](https://github.com/Nenyax-AI/team-work/tree/main/projects/learning-environments/carry-the-couch)
- **Agreement period:** 1 Nov 2026 — 31 Jan 2027
- **Drive:** [project videos folder](https://drive.google.com/drive/folders/1NPsodfczXDGIY3LLE0LGyDOh8aWc0-Em?usp=drive_link)

## Research question

### Agentic Memory (weeks 1–5)

Which memory architectures (cognitive, episodic, causal) make the frozen Pi coding agent solve more real software defects, and can that gain be measured cleanly?

Over five weeks the work moved from reverse-engineering Pi's execution loop and setting up an auditable environment, through a SQLite WAL memory store and the discovery of the semantic embedding similarity trap, to pre-execution interception hooks with in-flight
backtracking. It ended with a clean E1–E7 ablation over 200 held-out software defects from the public Nebius SWE-rebench dataset, after removing test-patch leakage from the evaluation.

### Carry The Couch (weeks 6–12)

> **Can a team of homogeneous agents—sharing identical neural network weights, relying strictly on local perception, and lacking agent IDs or predefined roles—learn to cooperatively transport a heavy, couch-shaped load through tight obstacles and corridors, and does a shared policy trained with small teams ($N = 2\text{--}4$) generalize zero-shot to large swarms ($N = 8\text{--}12$) across procedural layouts without retraining?**

## Project work

| Week | Project Name | Project Repository Link | Work | Result | Evidence | Log |
|---|---|---|---|---|---|---|
| [21–27 Sep](./2026-09-27-week1-project-update/README.md) | Agentic Memory | [KritiShahi/Agentic_Memory](https://github.com/KritiShahi/Agentic_Memory) | Groundwork and experimental design | Six memory types studied, Pi's architectural seams mapped, 5-step experimental plan with baselines, pinned version and token budgets | [video](https://drive.google.com/file/d/1mQ6zEhl8dr_QLyXH6MfGbJpPkcwBrtQS/view?usp=drive_link) · [report](./2026-09-27-week1-project-update/README.md) | [log](./2026-09-27-week1-project-update/FRICTIONAL.md) |
| [28 Sep – 4 Oct](./2026-10-04-week2-project-update/README.md) | Agentic Memory | [KritiShahi/Agentic_Memory](https://github.com/KritiShahi/Agentic_Memory) | Pinned baseline and persistent logging | Pi pinned to one version; runner logs moved to permanent directories; six memory designs scoped (three episodic, three causal) | [video](https://drive.google.com/file/d/1SgdIIJpmpgKTf5gCDyWiZwosWo2TYzNb/view?usp=drive_link) · [report](./2026-10-04-week2-project-update/README.md) | [log](./2026-10-04-week2-project-update/FRICTIONAL.md) |
| [5–11 Oct](./2026-10-11-week3-project-update/README.md) | Agentic Memory | [KritiShahi/Agentic_Memory](https://github.com/KritiShahi/Agentic_Memory) | SQLite WAL store and SWE-rebench evaluation | On 40 SWE-rebench trajectories: 50.0% Pass@1 with contrastive episodic memory vs. 16.7% Flat RAG and 0.0% without memory | [video](https://drive.google.com/file/d/1HLzwv4mWH19d5tsqY6rGdPTPAQD-VhnE/view?usp=drive_link) · [report](./2026-10-11-week3-project-update/README.md) | [log](./2026-10-11-week3-project-update/FRICTIONAL.md) |
| [12–18 Oct](./2026-10-18-week4-project-update/README.md) | Agentic Memory | [KritiShahi/Agentic_Memory](https://github.com/KritiShahi/Agentic_Memory) | Subsystem hooks and in-flight backtracking | Hooks and online harvesting built; 3-arm benchmark on 200 held-out defects: Pass@1 30.0% vs. 33.0% for Flat RAG (p = 0.48) | [video](https://drive.google.com/file/d/1BySmRrefx7ZTTlI1L5-ANm53kYXNf29t/view?usp=drive_link) · [report](./2026-10-18-week4-project-update/README.md) | [log](./2026-10-18-week4-project-update/FRICTIONAL.md) |
| [19–25 Oct](./2026-10-25-week5-project-update/README.md) | Agentic Memory | [KritiShahi/Agentic_Memory](https://github.com/KritiShahi/Agentic_Memory) | Clean E1–E7 ablation and leakage audit | 100% Pass@1 anomaly traced to test-patch leakage; clean run: 6.5% (E1) → 63.0% (E7) on 200 defects, McNemar p = 1.57 × 10⁻¹¹ | [video](https://drive.google.com/file/d/1JIj6hXEDv8WmXZKlges4AIuMUXBfKcXT/view?usp=drive_link) · [report](./2026-10-25-week5-project-update/README.md) | [log](./2026-10-25-week5-project-update/FRICTIONAL.md) |
| [26–31 Oct](./2026-10-31-week-6-project-update/README.md) | Carry The Couch | [carry-the-couch](https://github.com/Nenyax-AI/team-work/tree/main/projects/learning-environments/carry-the-couch) | Carry the Couch Milestone 1 & physics verification | Custom VMAS 2D planar physics, 8D local perception, DeepSets pooling, private whisper symmetry-breaking, 8/8 environment tests pass (26/26 overall, including Test 6 coupled differential thrust/rotation), 6-category action diagnostics | [video](https://drive.google.com/file/d/12M1Yt1ivdba0GYSGlkWkJXk74UzJkaD3/view?usp=drive_link) · [report](./2026-10-31-week-6-project-update/README.md) | [log](./2026-10-31-week-6-project-update/FRICTIONAL.md) |
| [2–8 Nov](./2026-11-08-week-7-project-update/README.md) | Carry The Couch | [carry-the-couch](https://github.com/Nenyax-AI/team-work/tree/main/projects/learning-environments/carry-the-couch) | Carry the Couch Milestone 2: layout ladder, baselines and MAPPO pipeline | Five-level layout ladder (L1–L5), heuristic and scripted baselines, MAPPO stack with a Deep Sets actor and team critic (46 tests pass); first full run (8.7 h, 70M agent-steps) missed every curriculum phase: 0–4% on L1, 0% on L2–L5 | [video](https://drive.google.com/file/d/11EoVuqe2Ex7c64GuoiO-Ytl6Bg3y4JBr/view?usp=sharing) · [report](./2026-11-08-week-7-project-update/README.md) | [log](./2026-11-08-week-7-project-update/FRICTIONAL.md) |
| [9–15 Nov](./2026-11-15-week-8-project-update/README.md) | Carry The Couch | [carry-the-couch](https://github.com/Nenyax-AI/team-work/tree/main/projects/learning-environments/carry-the-couch) | Rebuilding MAPPO over runs v1–v12 | v12 reaches L1 79.6% / 50.0% and L2 63.1% / 20.1% (training / official), matching the global-state scripted planner on L1 (49.6% official); trained with 2 agents, it still works with up to 12 | [video](https://drive.google.com/file/d/1-5aRGzOjscuj7Q4YpFtoHTtEjrXViceF/view?usp=sharing) · [report](./2026-11-15-week-8-project-update/README.md) | [log](./2026-11-15-week-8-project-update/FRICTIONAL.md) |
| [16–22 Nov](./2026-11-22-week-9-project-update/README.md) | Carry The Couch | [carry-the-couch](https://github.com/Nenyax-AI/team-work/tree/main/projects/learning-environments/carry-the-couch) | L1 target, frozen-weights baseline and lidar (v15) | v13 reaches L1 99.4% / 94.8% (93.6% official on hidden seeds); L3 layout bug found and fixed; v15 with lidar solves L3 (89%) but loses L1 steering (11%). L2/L4/L5 scores this week were later found invalid (passable walls, week 10) | [video](https://drive.google.com/file/d/153DFBa0opg4A3iyYtCrch4RI_MiWkfxR/view?usp=drive_link) · [report](./2026-11-22-week-9-project-update/README.md) | [log](./2026-11-22-week-9-project-update/FRICTIONAL.md) |
| [23–29 Nov](./2026-11-29-week-10-project-update/README.md) | Carry The Couch | [carry-the-couch](https://github.com/Nenyax-AI/team-work/tree/main/projects/learning-environments/carry-the-couch) | Solid walls, route-based reward, v16 and zero-shot team-size transfer | Passable walls found and fixed; v16 (2 agents) reaches 95 / 27 / 98 / 87 / 100% on L1–L5 (official); zero-shot to N = 3–12 on a 20 kg couch, beating every baseline in every cell, but falls sharply when the couch scales at 10 kg per agent; 91 tests pass | [video](https://drive.google.com/file/d/1mhAlARONA7GgYLJL500P9k9vvX605t14/view?usp=sharing) · [report](./2026-11-29-week-10-project-update/README.md) | [log](./2026-11-29-week-10-project-update/FRICTIONAL.md) |
| [30 Nov – 6 Dec](./2026-12-06-week-11-project-update/README.md) | Carry The Couch | [carry-the-couch](https://github.com/Nenyax-AI/team-work/tree/main/projects/learning-environments/carry-the-couch) | Milestone 3 close-out (interactive 3D demo, role analysis) and the first step of a production simulation service | v16 robots are interchangeable pushers, switching roles about 8 times every 10 s and no more consistent than shuffled teams (40 cells); production design set as Ray on Kubernetes through KubeRay; simulation core loads checked weights-only v16, with 13 new tests, and runs every layout at real time or faster with 12 robots (L5 at 1.03×) | [demo](https://claude.ai/artifact/PYC69PffRjWjdZw2bjXEDp) · [video](https://drive.google.com/file/d/1cBuhpmX-IIyffm2fD-l1JUCxsy_nmGjz/view?usp=sharing) · [report](./2026-12-06-week-11-project-update/README.md) | [log](./2026-12-06-week-11-project-update/FRICTIONAL.md) |
| [7–13 Dec](./2026-12-13-week-12-project-update/README.md) | Carry The Couch | [carry-the-couch](https://github.com/Nenyax-AI/team-work/tree/main/projects/learning-environments/carry-the-couch) | Phase 1 of the production simulation service: job queue, Ray execution, live 3D web page and containers | The whole service starts with one command (six containers); killed jobs are picked up again as attempt 2; two queue bugs found and fixed; in the final check, six of six jobs succeeded while one played live; 383 of 393 episodes (97%) reached the goal across 34 saved runs | [video](https://drive.google.com/file/d/1K3fkHUw0ml6-WFLaodeHTRakeDqKo9tP/view?usp=sharing) · [report](./2026-12-13-week-12-project-update/README.md) | [log](./2026-12-13-week-12-project-update/FRICTIONAL.md) |



## Topic explainers

Research, beat sheets, narration scripts and Remotion scenes are mine; the voice is synthetic (Kokoro `am_onyx`).

| Week | Topic | Evidence | Log |
|---|---|---|---|
| [21–27 Sep](./2026-09-27-pi-agent-architecture/README.md) | Pi agent architecture | [video](https://drive.google.com/file/d/12p9n-g-WytTNod9JqK-EiRpuE2CRawxR/view?usp=drive_link) | [log](./2026-09-27-pi-agent-architecture/FRICTIONAL.md) |
| [28 Sep – 4 Oct](./2026-10-04-pi-agent-causal-memory/README.md) | Causal memory and prevention layers | [video](https://drive.google.com/file/d/1cgrPLyHPYWT5n3w6fxOis5dKi2yYOx8j/view?usp=drive_link) | [log](./2026-10-04-pi-agent-causal-memory/FRICTIONAL.md) |
| [5–11 Oct](./2026-10-11-contrastive-episodic-memory/README.md) | Contrastive episodic memory | [video](https://drive.google.com/file/d/1n1zjI2KAiPpv9AsZGwmAc73u5FFHFhTk/view?usp=drive_link) | [log](./2026-10-11-contrastive-episodic-memory/FRICTIONAL.md) |
| [12–18 Oct](./2026-10-18-mathematical-counterfactual-learning/README.md) | Counterfactual learning, mathematical formalization | [video](https://drive.google.com/file/d/1fSU4r-HLR3fgLTpr5V6PRJH-QhBWUsz4/view?usp=sharing) | [log](./2026-10-18-mathematical-counterfactual-learning/FRICTIONAL.md) |
| [19–25 Oct](./2026-10-25-novelty-dampening/README.md) | Novelty dampening | [video](https://drive.google.com/file/d/1pkT49De-_GHOBI-F6t6xB9HxS_LeuFn1/view?usp=drive_link) | [log](./2026-10-25-novelty-dampening/FRICTIONAL.md) |
| [26–31 Oct](./2026-10-31-deep-sets/README.md) | Deep Sets in Multi-Agent RL | [video](https://drive.google.com/file/d/1dYoiJJnA_AUAjisluJ1Ar8t3h_hcg1AO/view?usp=drive_link) | [log](./2026-10-31-deep-sets/FRICTIONAL.md) |
| [2–8 Nov](./2026-11-08-rl-foundations/README.md) | RL foundations: returns, value functions, Bellman, Gaussian policies | [video](https://drive.google.com/file/d/1yj5O1pbrmni0xwaDMrMaKFrYSoGyfOYJ/view?usp=sharing) | [log](./2026-11-08-rl-foundations/FRICTIONAL.md) |
| [9–15 Nov](./2026-11-15-mappo/README.md) | MAPPO: why plain PPO works for cooperative teams | [video](https://drive.google.com/file/d/1aTe-W2_xOBPg4wFBpQ71xZgVzlob25fQ/view?usp=sharing) | [log](./2026-11-15-mappo/FRICTIONAL.md) |
| [16–22 Nov](./2026-11-22-lidar/README.md) | LiDAR: from laser pulses to point clouds | [video](https://drive.google.com/file/d/1NR7L5QbYsRzXLepbWO5cZZJUwRZBw8Qj/view?usp=sharing) | [log](./2026-11-22-lidar/FRICTIONAL.md) |
| [23–29 Nov](./2026-11-29-zero-few-streaming-rl/README.md) | Zero-shot, few-shot and streaming RL | [video](https://drive.google.com/file/d/1mhAlARONA7GgYLJL500P9k9vvX605t14/view?usp=sharing) | [log](./2026-11-29-zero-few-streaming-rl/FRICTIONAL.md) |
| [30 Nov – 6 Dec](./2026-12-06-kuberay/README.md) | KubeRay: running Ray clusters on Kubernetes | [video](https://drive.google.com/file/d/1pD6MM92M3wcFLkco4vDt6GOTL8rwihPZ/view?usp=sharing) | [log](./2026-12-06-kuberay/FRICTIONAL.md) |
| [7–13 Dec](./2026-12-13-ray-autoscaler/README.md) | Ray autoscaler: clusters that grow and shrink with the work | [video](https://drive.google.com/file/d/1v9_08wqFQTUaGYCiCt35FjuCPh_GWJYK/view?usp=sharing) | [log](./2026-12-13-ray-autoscaler/FRICTIONAL.md) |

## Hours and renewal

- [Weekly hours](HOURS.md)
- [Renewal request](RENEWAL.md)
