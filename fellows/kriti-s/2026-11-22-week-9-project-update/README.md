# Week 9: Carry the Couch Milestone 2 — v13 Reaches the L1 Target, a Frozen-Weights Baseline Across Layouts and Team Sizes, and Lidar (v15)

- **Week:** 16–22 Nov 2026
- **Group:** RL Environment
- **Project:** Carry the Couch
- **Primary systems investigated:** Failure Breakdown of v12, Tolerance Curriculum, Potential-Based Precision Reward, Goal Hold & Settling Penalty, Value-Target Normalisation, Validation-Picked Checkpoints, Hidden-Seed Leakage Check, Safe Spawning, Couch Mass Calibration, Frozen-Weights Baseline Matrix (L1–L5 × N = 1–12), L3 Corridor Layout Bug, 16-Ray Agent Lidar, Mixed-Layout Training (v15)
- **Code:** [Neynax-AI/learning-environments/carry-the-couch](https://github.com/Nenyax-AI/team-work/tree/main/projects/learning-environments/carry-the-couch)
- **Progress video:** [Week 9 Video](https://drive.google.com/file/d/153DFBa0opg4A3iyYtCrch4RI_MiWkfxR/view?usp=drive_link)
- **Frictional log:** [FRICTIONAL.md](FRICTIONAL.md)
- **This week's explainer:** [LiDAR: From Laser Pulses to Point Clouds and 3D Models](../2026-11-22-lidar/README.md)
- **Beat sheet:** [beatsheet.md](beatsheet.md) · [beat_sheet.json](beat_sheet.json) · **Narration:** [script.md](script.md)

## Summary

The week reached the L1 target. A failure breakdown of v12 showed that about 75–80% of failures were precision and settling: the couch reached the goal area, then drifted while the angle was being fixed. v13, trained from scratch with a tolerance curriculum, a potential-based precision reward, a 10-step hold and value-target normalisation, scored **99.4% / 94.8% on L1** (training / official) on the same 900 test episodes, against 79.6% / 50.0% for v12 and 49.6% official for the scripted planner. A leakage check found that the test seeds had been reused for design decisions, so the headline is now the score on never-used hidden seeds: **98.1% / 93.6%**. Spawning was made safe for 1–12 agents, and a couch calibration showed that from 80 kg one agent can no longer move the couch, but at 100 kg even scripted teams barely succeed, so the couch stays at 20 kg for now. A frozen-weights baseline over all five layouts and 1–12 agents showed where v13 breaks: it never solves the L3 corridor, which turned out to be a layout bug (the couch started partly outside the arena). Agents also could not see walls, so v15 added a 16-ray lidar and trained from scratch on all five layouts. v15 solved L3 (89%) and improved L4 (27%), but lost L1 steering (11%). 

## 1. Executive Summary & Engineering Scope

Week 9 is the third week of **Milestone 2 (Shared-Policy MAPPO Baseline & Layout Ladder)** for the **Carry the Couch Together** project.

### Core Research Question
> **Can a team of homogeneous agents—sharing identical neural network weights, relying strictly on local perception, and lacking agent IDs or predefined roles—learn to cooperatively transport a heavy, couch-shaped load through tight obstacles and corridors, and does a shared policy trained with small teams ($N = 2\text{--}4$) generalize zero-shot to large swarms ($N = 8\text{--}12$) across procedural layouts without retraining?**

### Concepts studied
- **LiDAR:** time of flight ($d = c\,t/2$), point clouds, and the processing pipeline (noise removal and registration, segmentation, meshing), as background for the agent lidar added in v15. Explained in this week's [LiDAR explainer](../2026-11-22-lidar/README.md).
- **Training practice from the MAPPO paper:** value-target normalisation, minibatch count and the number of parallel environments, used in the v13 design.
- **Seed hygiene and leakage:** separate training, validation, test and hidden seeds, and why reusing test seeds for design decisions inflates results.
- **Warm start vs earlier-level practice:** two independent choices: a warm start sets the starting weights, the practice share sets the episode mix.
- **Combining trained policies:** why averaging the weights of separately trained networks does not work, and distillation, kickstarting, Prioritized Level Replay and PopArt as alternatives.

### What was implemented this week
1. **v13:** a failure breakdown of v12, then a tolerance curriculum, a precision reward, a goal hold, value-target normalisation and validation-picked checkpoints, trained from scratch on L1 with 2 agents.
2. **Leakage check** and a hidden-seed test of v13.
3. **Step 0 fixes:** a threshold rounding bug, a one-agent crash, safe spawning, a minimum goal distance on L1, and a couch calibration script.
4. **Frozen-weights baseline:** v13, the heuristic and the scripted planner over L1–L5 × N = 1–12
5. **L3 diagnosis** and the `corridor_inset` fix.
6. **v15:** 16-ray agent lidar, couch lidar for the critic, and mixed-layout training on all five layouts.
7. **Learnings document:** `rl_train_learning.md`, the run-by-run history from `mappo_ladder` to v13.

---

## 3. Codebase Architecture & File Manifest

### New and changed files

```text
rl/
├── src/
│   ├── env/
│   │   ├── couch_transport.py        # + precision reward, goal hold, settling penalty, agent and couch lidar
│   │   └── layouts.py                # + safe_spawn, fix_goal_distance, corridor_inset (L3 fix)
│   └── training/
│       ├── state.py                  # Fix: one-agent crash in flatten_agents
│       └── train.py                  # + tolerance curriculum, value-target normalisation, validation checkpoints,
│                                     #   threshold rounding fix, mixed-layout groups, per-layout checks
├── configs/
│   ├── mappo_l1_v13.json             # v13: L1, 2 agents, from scratch
│   ├── mappo_l2_v14.json             # v14: prepared, never run
│   └── mappo_mix_v15.json            # v15: lidar, all five layouts
├── scripts/
│   ├── calibrate_couch.py            # Couch mass vs success for 1–4 scripted agents
│   ├── baseline_matrix.py            # Frozen-weights baseline over layouts × team sizes
│   └── plot_baseline.py              # Baseline heatmaps
├── tests/                            # + test_v13_features.py (7), test_safe_spawn.py (3), test_v15_features.py (9)
├── runs/                             # mappo_l1_v13_s{0,1,2}, mappo_mix_v15_s{0,1,2}, baseline_logs
├── artifacts/                        # same_test_comparison_mappo_l1_v13.json, couch_calibration.json,
│                                     #   baseline_matrix_mappo_l1_v13_20kg.json, figures/baseline_*.png
└── rl_train_learning.md              # Run-by-run history and lessons
```

### Module Responsibilities

| Module | Responsibility |
|---|---|
| `src/env/couch_transport.py` | Precision reward as a potential (so it cannot be farmed), a 10-step goal hold, a settling penalty near the goal, and the lidar observations. |
| `src/env/layouts.py` | `safe_spawn` moves overlapping or invalid starts to free slots; `fix_goal_distance` keeps the L1 couch from starting next to the goal; `corridor_inset` moves the L3 start and goal inside the arena. |
| `src/training/train.py` | Tolerance curriculum, value-target normalisation, best checkpoint picked on validation seeds, and one environment group per layout for mixed training. |
| `scripts/calibrate_couch.py` | How success changes with couch mass for 1–4 scripted agents. |
| `scripts/baseline_matrix.py` · `plot_baseline.py` | Every policy on every layout and team size, and the heatmaps. |

All post-v13 options are off by default, so v13 still reproduces its result and its checkpoints still load.

---

## 4. Technical Implementation Details

### 4.1 Failure Breakdown of v12 (900 episodes)

- About 75–80% of failures were precision and settling: the couch reached the goal area, then drifted while the angle was being fixed.
- 87 official failures were time-outs.
- None were stuck on a wall.

### 4.2 v13 Design

| Change | Detail |
|---|---|
| Tolerance curriculum | 0.3 / 0.3 → 0.25 / 0.2 → official 0.2 / 0.15 at 500 steps |
| Precision reward | A potential, so it cannot be farmed |
| Goal hold and settling | A 10-step hold, plus a settling penalty near the goal |
| From the MAPPO paper | Value-target normalisation, 4 minibatches and 256 environments |
| Checkpoint choice | Best checkpoint picked on validation seeds |

v13 was trained **from scratch** rather than warm-started from v12, because the new reward terms and value normalisation would invalidate v12's critic. Training used 3 seeds on L1 with 2 agents, in phases of 150 behind / 150 mixed / 500 / 400 tight / 500 official iterations; each seed took 2.2–2.6 hours.

### 4.3 v13 Results (same 900-episode test as v12)

| Policy | L1, training / official |
|---|---|
| Scripted planner (sees the global state) | 76.6% / 49.6% |
| v12 | 79.6% / 50.0% |
| **v13** | **99.4% / 94.8%** |
| v13 per seed (official) | 95.3% / 93.0% / 96.0% |
| **v13 on hidden seeds 20000–20002** | **98.1% / 93.6%** |

The final angle error fell from 21° to 7.4°, and success on starts needing 120–180° turns rose from about 40% to about 90%.

**Leakage check:** training, validation and test seeds do not overlap, no start states were copied, the actor sees only local observations, and checkpoints were chosen on validation seeds. One weakness: test seeds 777–779 had been reused for design decisions, so the hidden-seed score, about 1 point lower, is now the v13 headline.

### 4.4 Step 0 Fixes and Couch Calibration

- **Bugs:** a threshold rounding bug (95% was stored as 0.94999 and failed the 0.95 threshold) in `train.py`, and a one-agent crash in `flatten_agents` (`state.py`).
- **`safe_spawn`:** takes invalid starts to 0% on every level for N = 1–12, and leaves already-valid starts unchanged.
- **`fix_goal_distance`:** L1 never starts the couch right next to the goal.
- **Calibration** (`scripts/calibrate_couch.py`): floor resistance is 0.35 × mass and each agent pushes up to 30 N, so "needs 2 agents" means about 86–171 kg.

| Couch mass | Result |
|---|---|
| 20 kg | One scripted agent succeeds 64% (training tolerance) |
| 80 kg and above | One agent gets 0% |
| 100 kg | 2–4 scripted agents reach only 1–19% (training tolerance), about 0% official |

**Decision:** keep 20 kg for now. The couch size (1.2 × 0.6 m, 3× the agent width) is in line with published work.

### 4.5 Frozen-Weights Baseline (20 kg)

v13 (frozen), the heuristic and the scripted planner on L1–L5 × N = 1–12, 900 episodes per cell, 132 cells:

| Layout | v13, N = 2 (official / training) | v13, N = 3–12 (official) | Heuristic, best N |
|---|---|---|---|
| L1 open floor | 92% / 99% | 64–71% | 17% |
| L2 wall | 10% / 35% | up to 54–60% from N = 5 | 14% |
| L3 corridor | 0% | 0% | 0% |
| L4 gate | 9% / 45% | up to 53–58% from N = 5 | 7% |
| L5 L-corner | 0% / 3% | up to 14–20% from N = 6 | 0% |

A 100 kg baseline was started before the mass was decided and stopped after 6 minutes; only its L5 part had run.

### 4.6 L3 Corridor Bug

L3 failed because of the layout, not a skill gap: the couch started with its back end 0.4 m outside the arena, so no agent could get behind it, and the goal had the same problem at the far end. Moving the start and goal inward (couch at −1.6, goal at 1.6) gave v13 69% / 52% at N = 2 in a scratch test. The fix is `corridor_inset`.

### 4.7 v15: Lidar and Mixed-Layout Training

Agents could not see walls at all; their observation had no wall or arena-edge information. v15 added:
- a 16-ray agent lidar (2 m range, walls and arena edge, body frame, scaled 0–1);
- a 16-ray couch lidar for the critic only;
- `corridor_inset`;
- mixed-layout training with one environment group per layout (L1 15% / L2 20% / L3 20% / L4 20% / L5 25%), 2 agents;
- per-layout progress checks and best checkpoints;
- lidar settings saved with the model, so evaluation reproduces them.

v15 was trained from scratch with v13's settings. The first estimate of 9–11 hours was cut to about 4.5 hours without less data per iteration (512 environments × 64 steps, checks every 100 iterations, 1,400 iterations). The run took about 5.0 hours for 3 seeds.

| Layout | v15 official success (mean of 3 seeds, 100 episodes each) | v13 at N = 2 (900 episodes) |
|---|---|---|
| L1 open floor | 11% | 92% |
| L2 wall | 8% | 10% |
| L3 corridor | **89%** | 0% |
| L4 gate | **27%** | 9% |
| L5 L-corner | 6% | 0% |
| Mean of 5 | 28% | 22% |

**Why L1 failed:** a steering failure. The couch swings 60–75° by halfway and v15 never corrects it; it fails even at 0–20° start turns (7–11% vs v13's 88–94%). L3 needs about a 4° turn, while L1, L2, L4 and L5 need about 90°. The reward terms are already shared by the team and identical to v13's, so the cause is the layout mix: pushing fast with a swing pays more than steering until success is reached. Lidar is applied on all five layouts and detects walls in 100% of starts on L2–L5; L3 improved because of the start fix and because its walls guide the couch.

### 4.8 Verification Suite

Nine test files, 65 tests, all passing: the 46 from week 7, plus `test_v13_features.py` (7), `test_safe_spawn.py` (3) and `test_v15_features.py` (9). Before v15 the count was 56, and v13 still reproduced 99.4% / 94.8%.

---

## 5. Execution Guide & Reproducibility

### 1. Tests
```bash
.venv/bin/python run_tests.py
```

### 2. Training
```bash
# v13: L1, 2 agents, 3 seeds
scripts/run_seeds_parallel.sh configs/mappo_l1_v13.json 0 1 2
# v15: lidar, all five layouts
scripts/run_seeds_parallel.sh configs/mappo_mix_v15.json 0 1 2
```

### 3. Evaluation, Calibration and Baseline
```bash
.venv/bin/python scripts/compare_same_test.py --run mappo_l1_v13 --level 1
.venv/bin/python scripts/calibrate_couch.py --run mappo_l1_v13
.venv/bin/python scripts/baseline_matrix.py --run mappo_l1_v13 --couch_mass 20
.venv/bin/python scripts/plot_baseline.py --run mappo_l1_v13 --couch_mass 20
```

---

## 6. Generated Deliverables & Output Artifacts

1. **v13:** `configs/mappo_l1_v13.json`, `runs/mappo_l1_v13_s{0,1,2}/`, `artifacts/same_test_comparison_mappo_l1_v13.json`.
2. **Calibration:** `scripts/calibrate_couch.py`, `artifacts/couch_calibration.json`.
3. **Baseline:** `artifacts/baseline_matrix_mappo_l1_v13_20kg.json`, `artifacts/figures/baseline_mappo_l1_v13_20kg_official.png` and `_train.png`.
4. **v15:** `configs/mappo_mix_v15.json`, `runs/mappo_mix_v15_s{0,1,2}/`.
5. **Prepared, not run:** `configs/mappo_l2_v14.json`.
6. **Documents:** `rl_train_learning.md`
---


## Attribution and Contribution

Research and review by Kriti S.: proposing the plan to raise L1 to 90–95% on every seed; asking for the leakage check and the model summary; deciding to keep the couch at 20 kg; stopping the 100 kg baseline and setting the rule that nothing runs in the background without permission; choosing lidar, training from scratch and the layout mix for v15; questioning the v15 results, L1 deadlock and team rewards. AI assistance: the v13 design and training, the step 0 fixes, the baseline, the L3 diagnosis, lidar and v15, the learnings document and the research on couch size and combining policies were produced in a Claude Code working session that I directed and reviewed.
