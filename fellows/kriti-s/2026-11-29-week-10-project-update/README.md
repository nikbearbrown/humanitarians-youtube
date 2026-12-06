# Week 10: Carry the Couch Milestone 2 — Solid Walls, a Route-Based Reward, v16 Across All Five Layouts, and Zero-Shot Team-Size Transfer

- **Week:** 23–29 Nov 2026
- **Group:** RL Environment
- **Project:** Carry the Couch
- **Primary systems investigated:** Layout Solvability & Failure Breakdown, Passable Walls in VMAS Soft Contacts, Solid Walls, Per-Layout Time Limits, Route-Based Progress Reward, v16 Warm Start from v13 with Zero-Weight Lidar Inputs, Staged Layout Curriculum, L2 Failure Diagnosis, Zero-Shot Team-Size Sweeps (N = 2–12), Fixed vs Scaled Couch Mass, Baselines Across Team Sizes
- **Code:** [Neynax-AI/learning-environments/carry-the-couch](https://github.com/Nenyax-AI/team-work/tree/main/projects/learning-environments/carry-the-couch)
- **Progress video:** [Week 10 Video](https://drive.google.com/file/d/1UfkwDCvIX8BlvBil4UB8kMiUpPiZ_LWX/view?usp=sharing)
- **Frictional log:** [FRICTIONAL.md](FRICTIONAL.md)
- **This week's explainer:** [Zero-Shot, Few-Shot and Streaming RL](../2026-11-29-zero-few-streaming-rl/README.md)
- **Beat sheet:** [beatsheet.md](beatsheet.md) · [beat_sheet.json](beat_sheet.json) · **Narration:** [script.md](script.md)

## Summary

A solvability check on the obstacle layouts found that **the walls were passable**: VMAS's soft contacts are too weak against two agents pushing at 30 N, so on L2 the couch went straight through the divider in most episodes and on L4 it passed the 0.9 m gate turned 80° across. The v15 scores on L2, L4 and L5 and the 20 kg baseline grid from week 9 are therefore not valid. Solid walls were added (penetration 1 mm or less), L2 and L5 got 1,000-step limits for their longer routes, and the progress reward now follows the shortest route round the walls instead of a straight line through them. v16, warm-started from v13 with zero-weight lidar inputs and trained on a staged layout mix, reached **95% on L1, 27% on L2, 98% on L3, 87% on L4 and 100% on L5** (official tolerances, 2 agents, solid walls). Trained with 2 agents only, it transferred zero-shot to teams of 3–12 on a 20 kg couch (L2 rising to 84% at N = 12) and beat the random, heuristic and scripted-planner baselines in every cell. 

## 1. Executive Summary & Engineering Scope

Week 10 is the third week of **Milestone 2 (Shared-Policy MAPPO Baseline & Layout Ladder) and Milestone 3(Zero-Shot Scaling & Team-size transfer) ** for the **Carry the Couch Together** project.

### Core Research Question
> **Can a team of homogeneous agents—sharing identical neural network weights, relying strictly on local perception, and lacking agent IDs or predefined roles—learn to cooperatively transport a heavy, couch-shaped load through tight obstacles and corridors, and does a shared policy trained with small teams ($N = 2\text{--}4$) generalize zero-shot to large swarms ($N = 8\text{--}12$) across procedural layouts without retraining?**

### Concepts studied
- **Zero-shot, few-shot and streaming RL:** three ways an agent adapts to something new without full retraining, explained in this week's [explainer](../2026-11-29-zero-few-streaming-rl/README.md). The project's team-size test is zero-shot in this sense: the 2-agent policy runs on larger teams with no weight updates.
- **Why a policy suits team-size transfer:** mean pooling over teammates, limited sensing range, distance-sorted teammates, a shared actor with no agent IDs, and a centralised critic used only in training.
- **Push per kilogram:** with a fixed couch, a bigger team has more force per kilogram (3 N/kg at N = 2, 18 N/kg at N = 12), so the task gets easier as the team grows

### What was implemented this week
1. **Solvability check and failure breakdown** on L2, L4 and L5, with a scripted waypoint planner as a lower bound.
2. **Solid walls** (`solid_walls`, 7 tests).
3. **Per-layout time limits** (`max_steps_by_level`: 1,000 steps on L2 and L5, 5 tests).
4. **v16 configuration:** a warm start from v13 with zero-weight lidar inputs and a six-phase staged layout curriculum (6 tests).
5. **Route-based progress reward** (`route_progress`, 8 tests); 91 tests pass.
6. **v16 training** (3 seeds) and an L2 failure diagnosis.
7. **Zero-shot sweeps** of v16 on N = 2–12 with a fixed 20 kg couch
8. **Baselines across team sizes:** random, heuristic, scripted planner and planner + waypoints on the same grid.

---

## 3. Codebase Architecture & File Manifest

### New and changed files

```text
rl/
├── src/
│   ├── env/
│   │   ├── couch_transport.py        # + solid_walls, route_progress, positioning aimed at the next route corner
│   │   └── wrappers.py               # + max_steps_by_level
│   └── training/
│       ├── train.py                  # + warm start with zero-weight lidar inputs, staged layout phases, per-level step limits
│       └── evaluate.py               # + per-level step limits in phase checks
├── configs/
│   └── mappo_mix_v16.json            # v16: warm start from v13, solid walls, staged layouts, 2 agents
├── scripts/
│   ├── eval_grid.py · baseline_matrix.py   # + per-level step limits
├── tests/                            # + test_solid_walls.py (7), test_step_limits.py (5),
│                                     #   test_v16_features.py (6), test_route_progress.py (8)
├── runs/mappo_mix_v16_s{0,1,2}/
└── artifacts/
    ├── zeroshot_v16/                 # 20 kg sweep, baselines_comparison.md, summary_with_baselines.json, parts/
    └── zeroshot_v16_mass10perN/      # 10 kg-per-agent sweep
```

### Module Responsibilities

| Module | Responsibility |
|---|---|
| `solid_walls` | After each physics step, push the couch (an oriented box) and the agents back out of any wall or the arena edge, and remove velocity into the wall. Off by default. |
| `max_steps_by_level` | Longer episode limits for layouts with longer routes, applied in training, phase checks and evaluation. |
| `route_progress` | Progress measured along the shortest path for the couch centre round the walls (widened by the couch's half-width). |
| `src/training/train.py` | Warm start from v13 with 16 + 16 zero-weight lidar inputs, and phases that add layouts one at a time. |

---

## 4. Technical Implementation Details

### 4.1 Solvability Check: the Walls Were Passable

A scripted waypoint planner (hand-placed waypoints round the wall, through the gate and round the corner) was run as a lower bound, and v13 and v15 failures were classified by milestone. VMAS's soft contacts (force 100 × penetration) are too weak against 2 agents × 30 N:
- v15 pushed the couch 10 cm or more into walls in 99–100% of L2, L4 and L5 episodes.
- On L2 the couch went straight through the divider in 288 / 300 episodes (v15) and 219 / 300 (v13).
- On L4 the couch passed the 0.9 m gate turned 80° across.

**Consequence:** the v15 scores on L2, L4 and L5, and the 20 kg baseline grid from week 9, are not valid.

### 4.2 Solid Walls and Longer Time Limits

With `solid_walls`, penetration stays at 1 mm or less. Re-measured under official tolerances with 2 agents:

| Policy | L2 wall | L4 gate | L5 corner | L3 |
|---|---|---|---|---|
| v15 | 0% | 0–1% | 0–6% | 85–90% |
| v13 | 0% | 0% | 0% | – |

The L2 route round the divider is about 4.8 m against 3.5 m straight, so `max_steps_by_level` gives L2 and L5 1,000 steps. The couch size is unchanged (1.2 × 0.6 m); only its mass is set per config (20 kg).

### 4.3 Route-Based Progress Reward

Progress had been measured as straight-line distance, which on L2 points through the divider: pressing the couch onto the divider earned 1.15 m of progress. `route_progress` measures progress along the shortest route round the walls, and the positioning reward now aims at the next corner of that route. Pushing onto the divider now earns 0.35 m, against 2.17 m for reaching its end; L1 rewards are identical.

### 4.4 v16 Design

- **Warm start:** v13 with 16 + 16 zero-weight lidar inputs added, so it behaves exactly like v13 at step 0. The new inputs' normaliser statistics come from start states.
- **Settings:** solid walls; entropy 0.005; 2 agents throughout; at most 1,650 iterations; L1 never below 30% of the mix.

| Phase | Layout mix |
|---|---|
| 1 | L1 + L3 |
| 2 | + L4 |
| 3 | + L2 |
| 4 | + L5 |
| 5 | Tight tolerances (0.25 m / 0.2 rad) |
| 6 | Official tolerances |

At step 0, under official tolerances: L1 91%, L3 51%, L2/L4/L5 0–3%.

### 4.5 v16 Training and Results

Three seeds in parallel, 512 environments × 64 steps, about 105 M agent-steps per seed. Phases 1 and 2 passed their thresholds; phases 3–6 used their full budgets because L2 stayed below the thresholds. 

Share of training per layout: L1 33%, L2 16%, L3 13%, L4 22%, L5 17%.

| Seed | L1 | L2 wall | L3 | L4 gate | L5 corner | Mean |
|---|---|---|---|---|---|---|
| s0 | 92% | 30% | 96% | 82% | 99% | 0.80 |
| s1 | 97% | 25% | 100% | 92% | 100% | 0.83 |
| s2 | 97% | 26% | 99% | 87% | 100% | 0.82 |
| **Average** | **95%** | **27%** | **98%** | **87%** | **100%** | **0.82** |

Official tolerances, test seeds, 2 agents, solid walls.

### 4.6 L2 Diagnosis

300 episodes per seed, with full trajectories recorded:
- **76–89% of failures never get round the divider.** The couch sits against the divider face for a median 88% of the episode, turned about 45°, and the agents push towards the goal rather than towards the divider's end (cosine about 0.5 towards the goal and 0.1 towards the end in failures, against 0.33–0.48 and 0.24–0.32 in successes).
- **About a third of those reach the divider's end but snag:** the couch is turned 50–65°, so its trailing end catches on the divider. The route's corner points assume a flat couch (0.3 m clearance); a tilted couch needs about y ≥ 2.1.
- **11–24% get round too late** (median step 725–814).
- **Successes are slow:** median about 750 steps; only 1–3% finish within 500.

### 4.7 Zero-Shot Team-Size Sweeps

Test seeds 777–779 × 100 episodes × 3 checkpoints = 300 episodes per cell; solid walls; L2 and L5 at 1,000 steps. The first L3 batch scored 0% because the sweep had the L3 corridor inset off; v16 trains with it on, so L3 was rerun.

**Sweep 1: fixed 20 kg couch**

| Layout | N=2 | N=3 | N=4 | N=5 | N=6 | N=8 | N=10 | N=12 |
|---|---|---|---|---|---|---|---|---|
| L1 | 96% | 98% | 99% | 100% | 100% | 100% | 100% | 99% |
| L2 wall | 26% | 41% | 49% | 60% | 67% | 74% | 80% | 84% |
| L3 | 97% | 99% | 98% | 98% | 96% | 98% | 99% | 98% |
| L4 gate | 87% | 95% | 94% | 96% | 97% | 98% | 98% | 98% |
| L5 corner | 98% | 96% | 98% | 97% | 99% | 99% | 99% | 100% |


### 4.8 Baselines Across Team Sizes (27 Nov)

The same test as sweep 1, with four controllers: random; the heuristic (assigns contact positions by agent ID); the scripted planner (sees the full state, no obstacle avoidance); and planner + waypoints (hand-placed waypoints round the obstacles, L2, L4 and L5 only). The cells were run in timed foreground batches, one job per test seed, in about 1.5 hours.

| Layout | Controller | N=2 | N=3 | N=4 | N=5 | N=6 | N=8 | N=10 | N=12 |
|---|---|---|---|---|---|---|---|---|---|
| **L1** | **v16** | **96%** | **98%** | **99%** | **100%** | **100%** | **100%** | **100%** | **99%** |
| | Scripted planner | 51% | 47% | 45% | 44% | 48% | 48% | 52% | 50% |
| | Heuristic | 5% | 11% | 14% | 19% | 12% | 11% | 15% | 19% |
| **L2 wall** | **v16** | **26%** | **41%** | **49%** | **60%** | **67%** | **74%** | **80%** | **84%** |
| | Planner + waypoints | 12% | 18% | 36% | 42% | 41% | 56% | 51% | 49% |
| | Scripted planner | 1% | 9% | 8% | 11% | 12% | 16% | 16% | 20% |
| | Heuristic | 0% | 1% | 1% | 0% | 1% | 1% | 1% | 4% |
| **L3** | **v16** | **97%** | **99%** | **98%** | **98%** | **96%** | **98%** | **99%** | **98%** |
| | Scripted planner | 28% | 70% | 67% | 76% | 81% | 84% | 83% | 89% |
| | Heuristic | 0% | 12% | 0% | 4% | 0% | 0% | 0% | 0% |
| **L4 gate** | **v16** | **87%** | **95%** | **94%** | **96%** | **97%** | **98%** | **98%** | **98%** |
| | Planner + waypoints | 27% | 9% | 32% | 19% | 20% | 12% | 16% | 11% |
| | Scripted planner | 0% | 7% | 13% | 26% | 32% | 49% | 55% | 55% |
| | Heuristic | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% |
| **L5 corner** | **v16** | **98%** | **96%** | **98%** | **97%** | **99%** | **99%** | **99%** | **100%** |
| | Planner + waypoints | 12% | 2% | 8% | 16% | 21% | 30% | 42% | 44% |
| | Scripted planner | 0% | 27% | 19% | 28% | 32% | 50% | 58% | 55% |
| | Heuristic | 0% | 0% | 2% | 0% | 2% | 3% | 4% | 4% |

Official success. Random scored 0% in all 40 cells.

- **v16 beats every baseline in every cell.** The best baseline anywhere is the scripted planner on L3 at N = 12 (89%). On L1, L4 and L5, v16 leads by 40–98 points; on L2 it leads the waypoint planner by 14–35 points.
- **The comparison favours the baselines:** the planners see the full state and the heuristic uses agent IDs, while v16 uses only each agent's local observations.
- **Baselines also improve with team size** (the plain planner on L4 and L5 goes from 0% to about 55%), because more push lets them scrape along walls. So part of v16's L2 rise with team size comes from extra force, not only coordination.
- **The waypoint planner helps only on L2**; its waypoints and heading checks were tuned for 2 agents.

### 4.9 Verification Suite

Thirteen test files, 91 tests, all passing: the 65 from week 9, plus `test_solid_walls.py` (7, including a regression record of the old leak), `test_step_limits.py` (5), `test_v16_features.py` (6) and `test_route_progress.py` (8).

---

## 5. Execution Guide & Reproducibility

### 1. Tests
```bash
.venv/bin/python run_tests.py
```

### 2. Training
```bash
# v16: warm start from v13, solid walls, staged layouts, 3 seeds
scripts/run_seeds_parallel.sh configs/mappo_mix_v16.json 0 1 2
```

---

## 6. Generated Deliverables & Output Artifacts

1. **v16:** `configs/mappo_mix_v16.json`, `runs/mappo_mix_v16_s{0,1,2}/`.
2. **Zero-shot sweeps:** `artifacts/zeroshot_v16/summary.json` and `artifacts/zeroshot_v16_mass10perN/summary.json`.
3. **Baselines across team sizes:** `artifacts/zeroshot_v16/baselines_comparison.md`, `artifacts/zeroshot_v16/summary_with_baselines.json`, and per-seed parts in `artifacts/zeroshot_v16/parts/`.
4. **Tests:** `test_solid_walls.py`, `test_step_limits.py`, `test_v16_features.py`, `test_route_progress.py`.

---

## Attribution and Contribution

Research and review by Kriti S.: studying zero-shot, few-shot and streaming RL; asking about time limits, route lengths and couch size; approving the v16 training launch; AI assistance: the solvability check, solid walls, step limits, route reward, v16 design and training, the L2 diagnosis, the zero-shot sweeps and the baseline comparison were produced in a Claude Code working session that I directed and reviewed.
