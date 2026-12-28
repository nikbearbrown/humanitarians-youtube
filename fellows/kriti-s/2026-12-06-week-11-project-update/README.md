# Week 11: Carry the Couch Milestones 3–4 — Interactive 3D Demo, Role Analysis, Team Repository Upload, and the First Step of a Production Simulation Service

- **Week:** 30 Nov – 6 Dec 2026
- **Group:** RL Environment
- **Project:** Carry the Couch
- **Primary systems investigated:** Milestone 3 Status Check, Interactive 3D Replay of v16 (three.js), Emergent Role Analysis Against Shuffled Teams, Deployment Cost Analysis, Simulation as a Service, Ray on Kubernetes (KubeRay), Production Stack and Phased Plan, Simulation Core with Weights-Only Loading, Simulation Speed Test
- **Code:** [Neynax-AI/learning-environments/carry-the-couch](https://github.com/Nenyax-AI/team-work/tree/main/projects/learning-environments/carry-the-couch) (this week's upload is on the branch `carry-the-couch-v16` and `carry-the-couch-week11`)
- **Interactive demo:** [Carry the Couch v16, 3D replay](https://claude.ai/artifact/PYC69PffRjWjdZw2bjXEDp) and [html file](slides.html). Note that both have similar contents.  
- **Progress video:** [Progress Video](https://drive.google.com/file/d/1cBuhpmX-IIyffm2fD-l1JUCxsy_nmGjz/view?usp=sharing)
- **Frictional log:** [FRICTIONAL.md](FRICTIONAL.md)
- **This week's explainer:** [KubeRay: Running Ray Clusters on Kubernetes](../2026-12-06-kuberay/README.md)
- **Beat sheet:** [beatsheet.md](beatsheet.md) · [beat_sheet.json](beat_sheet.json) · **Narration:** [script.md](script.md)

## Summary

The week checked Milestone 3 against the project plan and moved it toward completion. A public, interactive 3D demo now replays real v16 episodes on all five layouts with 2–12 robots, beside the results table and a comparison with the baselines. A role analysis over 40 layout × team-size cells found that v16 robots do not settle into fixed roles: they switch about 8 times every 10 seconds, no more consistently than shuffled teams, so they work as **interchangeable pushers**, which fits a shared policy with no robot IDs. Milestone 4's goal changed from a skill file to production infrastructure for the simulator, so the rest of the week went into deployment research. The design is to run each simulation job with Ray on Kubernetes through KubeRay, keep plain PyTorch, and stream frames live over WebSockets, privately and at minimum cost. The first build step is done: a simulation core that loads checked, weights-only v16 parameters, with 13 tests and a speed test showing that every layout runs at real time or faster with 12 robots, the L5 corner only just (1.03×).

## 1. Executive Summary & Engineering Scope

Week 11 completes most of **Milestone 3 (Zero-Shot Scaling & Team-Size Transfer)** and starts **Milestone 4**, now aimed at production infrastructure for the simulator, for the **Carry the Couch Together** project.

### Core Research Question
> **Can a team of homogeneous agents—sharing identical neural network weights, relying strictly on local perception, and lacking agent IDs or predefined roles—learn to cooperatively transport a heavy, couch-shaped load through tight obstacles and corridors, and does a shared policy trained with small teams ($N = 2\text{--}4$) generalize zero-shot to large swarms ($N = 8\text{--}12$) across procedural layouts without retraining?**

### Concepts studied
- **Emergent roles and chance baselines:** labelling each robot's role at every step, and comparing role persistence with teams whose labels are shuffled among robots, so that a pattern counts only if it beats chance.
- **Serving a simulation, not a model:** the v16 actor is tiny, so the cost is in the VMAS physics; the four kinds of request (an action, an evaluation, a replay, training) each need a different shape of service, and evaluation (statistics over many episodes) differs from replay (the frames of one episode).
- **Ray on Kubernetes:** explained in this week's [KubeRay explainer](../2026-12-06-kuberay/README.md). KubeRay runs whole simulation jobs on Ray workers that can scale to zero, compared with an ONNX + FastAPI stack that serves single actions well but cannot run VMAS without PyTorch.
- **Production practice for RL policies:** deploy only the actor, freeze the observation format and normalisers, make rollouts deterministic and seedable, cap what a user can request, and use Prometheus and Grafana to see inside the system during a k6 load test.

### What was implemented this week
1. **Milestone 3 status check** and a wrap-up plan.
2. **Interactive 3D demo of v16:** recorded episodes for L1–L5 × N = 2, 3, 4, 5, 6, 8, 10, 12, replayed in 3D beside the results and a baseline chart, published as a public page and presented at this week's meeting.
3. **Role analysis** on v16 across 40 cells.
4. **Deployment research** and the chosen production stack, with a full phased plan and a quick-start version.
5. **Phase 1, step 1:** the simulation core (`service/simcore/`) with weights-only loading, request checks, a command line and 13 tests, plus a speed test.

---

## 3. Codebase Architecture & File Manifest

### New and changed files

```text
rl/
├── scripts/
│   ├── demo3d/
│   │   ├── record_episodes.py        # Records 100 test episodes per cell (checkpoint s0, test seed 777)
│   │   ├── build_page.py             # Builds the single-page 3D demo
│   │   ├── template.html             # three.js replay, results table, baseline chart, summary box
│   │   └── eval_cell.py
│   └── role_analysis/
│       └── role_persistence.py       # Per-step role labels, persistence vs shuffled teams
├── artifacts/
│   ├── demo3d/                       # episodes_L1–L5.json, demo page
│   └── role_v16/                     # L1–L5.json
├── service/                          
│   ├── simcore/
│   │   ├── runner.py                 # SimulationRunner: one batched VMAS job, yields start / frame / result
│   │   ├── policy.py                 # Weights-only loading with a fingerprint check
│   │   ├── config.py · messages.py   # Request limits and message formats
│   │   ├── cli.py                    # export, and run a job from the command line
│   │   └── bench.py                  # Speed test
│   ├── api/ · dispatcher/            # Empty, for the next steps
├── models/v16_s0_serving.pt          # Weights-only copy of v16 seed 0
├── tests/test_simcore.py             # 13 tests
└── docs/
    ├── production_plan_simulation_service.md   # Full plan, Phases 0–10
    ├── production_plan_simulation_quick.md     # Quick-start version, Phases 1–2 and stages I1–I7
    └── simcore_benchmark.md                    # Speed test write-up
```

### Module Responsibilities

| Module | Responsibility |
|---|---|
| `scripts/demo3d/` | Record real v16 episodes and build the 3D replay page. VMAS is 2D, so the 3D view replays the recorded motion and adds no physics. |
| `scripts/role_analysis/role_persistence.py` | Label each robot's role at every step (smoothed over 0.5 s) and compare each measure with 200 shuffled teams. |
| `service/simcore/runner.py` | `SimulationRunner`: run one job (layout, team size, episodes, seed) with the official settings and yield `start`, `frame` and `result` messages; can stop partway for cancellation. |
| `service/simcore/policy.py` | Load the weights-only copy with `weights_only=True`, once per process, and reject weights whose fingerprint does not match. |
| `service/simcore/config.py` | Request checks: layouts 1–5, teams 2–12, and episode limits. |

---

## 4. Technical Implementation Details

### 4.1 Milestone 3 Status

Checked against the project plan on 2 December:

| Item | Status |
|---|---|
| Zero-shot evaluation at N = 5–12 with frozen weights | Done (L1, L3, L4, L5 at 94–100%; L2 rising from 26% to 84% with team size) |
| Full evaluation matrix on held-out test seeds, with baselines | Mostly done |
| Emergent role analysis (pushers, steerers, anchors) | Not started then; done this week (§4.3) |
| Body designs changing with team size | Not started (the body and budget modules exist but are unused) |

The project can wrap up without new training. Further L2 fixes (a v17) and the body-design work are left as limitations or future work.

### 4.2 Interactive 3D Demo of v16

- **Scope:** layouts L1–L5 with team sizes N = 2, 3, 4, 5, 6, 8, 10, 12, results on the page, and a presentation-quality 3D look with no third-party branding.
- **Recording:** `record_episodes.py` records 100 test episodes per cell (checkpoint s0, test seed 777, 20 kg couch, solid walls).
- **Page:** the 3D replay (three.js), a results table (300 test episodes per cell over three checkpoints), a success chart against the baselines, and a summary box.
- **Layout:** refined over several rounds (square 3D view, chart below the table, summary above the simulation, 28 px text at a 1440 px screen width, button and tile fixes), and checked at 1024–2560 px wide and on mobile.
- **Link:** [public demo](https://claude.ai/artifact/PYC69PffRjWjdZw2bjXEDp).

### 4.3 Role Analysis

**Question:** do v16 robots settle into fixed roles (pusher, steerer, anchor) that stay the same across layouts?

**Method:** every L1–L5 × N = 2, 3, 4, 5, 6, 8, 10, 12 cell (40 cells), 100 episodes each, using the demo's episodes. Each robot gets a role at every step under the project plan's role rules, smoothed over 0.5 s, and each measure is compared with teams whose role labels were shuffled among robots, 200 times.

| Finding | Result |
|---|---|
| Fixed jobs? | No. Robots change role about 8 times every 10 s and push for 1–2 s at a stretch. |
| More consistent than chance? | No. While touching the couch, a robot's job is no more consistent than in the shuffled teams. |
| Any lasting difference? | Only one: some robots stay on the couch more and others stay off it more. The link is real but small: 0.05–0.17 on a 0–1 scale, p = 0.005 in all 40 cells. |
| Steering and anchoring | Rare under the plan's strict rules: 1–2% and close to 0% of the time. |

**Conclusion:** on every layout, v16 robots are **interchangeable pushers**, not specialists. This fits a shared policy with no robot IDs, and explains why the same weights work for 2 to 12 robots.


### 4.4 Deployment Research

- **Where the cost is:** the v16 network is tiny; most of the cost is VMAS physics, about 5 s per 100 episodes at N = 2 and about a minute at N = 12. So the service runs whole simulations, not single actions.
- **Recommendation:** Ray on Kubernetes through KubeRay. Compared with an ONNX + FastAPI stack, which serves single actions well, a simulation service needs PyTorch anyway because VMAS runs on it; v16 has no memory, so no session store is needed.
- **The product:** users choose layout, team size and number of episodes, then watch the run live. Each run is a Ray job that steps a batched VMAS environment and streams frames to the browser over a WebSocket.
- **Licences:** Ray, KubeRay and k3s are Apache 2.0; Valkey (BSD) is preferred over Redis because of Redis's licence changes.
- **Direction:** a private, load-tested service at minimum cost that still looks like a real deployment.
- **Brainstorming:** the design was also brainstormed with three other AI assistants. All pointed to the same core: Ray runs whole simulation jobs with the existing PyTorch policy on each worker, only the actor is deployed, runs are seeded and deterministic, user requests are capped, and the live view uses WebSockets. The differences were storage (object storage vs local files), exporting to ONNX or TorchScript (not done, because VMAS needs PyTorch anyway) and the timeline.

### 4.5 Production Stack and Phased Plan

| Layer | Choice |
|---|---|
| App | React + TypeScript + Vite with Canvas; FastAPI with WebSockets; VMAS + PyTorch + v16 |
| Execution | Ray Core on kind + KubeRay |
| Data | PostgreSQL as the job store and queue; Valkey Pub/Sub for live frames; local mounted files for replays and weights |
| Delivery and testing | Docker, Helm + GitHub Actions, k6, Prometheus + Grafana |

- **Full plan** (`docs/production_plan_simulation_service.md`): Phases 0–10 (foundations, simulation library, API and queue, Ray execution, live frontend, containers, kind + KubeRay, monitoring, CI/CD, load testing, hardening), each with a "done when" test, plus an architecture diagram and a production-readiness checklist.
- **Quick-start version** (`docs/production_plan_simulation_quick.md`): Phase 1 builds a thin version of every layer locally with Docker Compose; Phase 2 moves it to kind + KubeRay with monitoring, one k6 load test and basic CI; stages I1–I7 add the rest (reliable jobs, complete frontend, platform hardening, full observability, full CI/CD, full load testing, production readiness).
- **Why Prometheus and Grafana:** k6 sees only the outside, such as slow responses. Prometheus and Grafana show the queue length, Ray adding worker pods, CPU use and time to first frame at the same moments, which locates the bottleneck and shows autoscaling.

### 4.6 Simulation Core (Phase 1, Step 1)

- **`SimulationRunner`** runs one job as one batched VMAS environment with the demo's official settings (20 kg couch, solid walls, 500 steps or 1,000 on L2 and L5, noise σ = 0.05) and yields:
  - `start`: arena, walls, goals, step limit, policy fingerprint and playback delay;
  - `frame`: one focus episode's poses at every step, plus progress (focus moves to a running episode when the shown one ends);
  - `result`: success rate, 95% confidence interval, mean time to goal and failure counts.
- **Safe weights:** the training checkpoints contain more than weights, so they cannot be read safely. A one-time export writes a weights-only copy, `models/v16_s0_serving.pt`; the service loads it with `weights_only=True` and rejects it if the fingerprint does not match.
- **Request checks:** layouts 1–5, teams 2–12, and episode limits.
- **Example:** L4 with 8 robots, 10 episodes: 10 of 10 succeeded in 12 s.

### 4.7 Speed Test

One CPU thread on an Apple M4, at the episode limits. Steps per second; one physics step is 0.05 s, so 20 steps/s is real time.

| Robots | L1 | L2 | L3 | L4 | L5 |
|---|---|---|---|---|---|
| 2 | 199 | 80 | 51 | 79 | 51 |
| 6 | 78 | 47 | 38 | 42 | 31 |
| 12 | 37 | 25 | 24 | 25 | 20.5 |

The table shows the rerun of the speed test on 6 Dec. Raw results: `artifacts/simcore_benchmark.json`.

- Speed depends on the number of robots and walls, not on batch size: running 50 episodes together instead of 10 costs only 3–20% speed.
- Every cell runs at or above real time; L5 with 12 robots is the closest, at 1.03×.
- **Settings chosen from it:** an episode limit of 50 for up to 6 robots and 20 above; every step streamed; a playback delay sent in the `start` message, 2 s almost everywhere and 14 s (set from the first run) for L5 with 12 robots.

### 4.8 Verification Suite

`tests/test_simcore.py` adds 13 tests, including a determinism test for seeded runs. The full suite passed at 103 tests before the playback-delay change.


## 5. Execution Guide & Reproducibility

### 1. Simulation Core
```bash
# One-time export of the weights-only copy
python -m service.simcore.cli export
# Run one job and print its messages
python -m service.simcore.cli --layout 4 --team-size 8 --episodes 10
# Speed test
.venv/bin/python -m service.simcore.bench
```

---

## 6. Generated Deliverables & Output Artifacts

1. **3D demo:** `scripts/demo3d/`, `artifacts/demo3d/`, and the [public page](https://claude.ai/artifact/PYC69PffRjWjdZw2bjXEDp).
2. **Role analysis:** `scripts/role_analysis/role_persistence.py`, `artifacts/role_v16/L1–L5.json`.
3. **Team repository:** branch `carry-the-couch-v16` and `carry-the-couch-week11` in `Nenyax-AI/team-work`.
4. **Plans:** `docs/production_plan_simulation_service.md`, `docs/production_plan_simulation_quick.md`.
5. **Simulation core and speed test:** `service/simcore/`, `models/v16_s0_serving.pt`, `tests/test_simcore.py`, `docs/simcore_benchmark.md`.

## Attribution and Contribution

Work by Kriti S.: weekly results structured into a 12-beat update (`claude-liam-couch-week-eleven`), narration reviewed and approved with my rewrites of B01, B02, B06 and B07 and the meeting added to B03, voiced via Kokoro `am_onyx` (Liam in for Kriti). Research and review by Kriti S.: checking Milestone 3; choosing the demo's layouts and team sizes and approving each layout change; presenting the demo at the meeting; asking for the role analysis; setting the service's direction (private, load-tested, minimum cost); brainstorming the production design with three other AI assistants; and asking for the quick-start plan without time estimates. AI assistance: the demo, the role analysis, the upload, the deployment research, the plans, the simulation core and the speed test were produced in a Claude Code working session that I directed and reviewed.
