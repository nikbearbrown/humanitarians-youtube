# Week 8: Carry the Couch Milestone 2 — Rebuilding MAPPO Over Twelve Runs (v1–v12), Same-Test Comparison and Team-Size Transfer

- **Week:** 9–15 Nov 2026
- **Group:** RL Environment
- **Project:** Carry the Couch
- **Primary systems investigated:** Milestone 2 Code Walkthrough, Gated Contact Reward, Exploration Noise Floor, Parallel Seed Training, Positioning Reward & Spawn-Behind Curriculum, Shape-Aware Spawning, Warm Start with Earlier-Level Practice, Same-Test Comparison (900 Episodes), Zero-Shot Team-Size Test (N = 3–12)
- **Code:** [Neynax-AI/learning-environments/carry-the-couch](https://github.com/Nenyax-AI/team-work/tree/main/projects/learning-environments/carry-the-couch)
- **Progress video:** [Week 8 Video](https://drive.google.com/file/d/1-5aRGzOjscuj7Q4YpFtoHTtEjrXViceF/view?usp=sharing)
- **Frictional log:** [FRICTIONAL.md](FRICTIONAL.md)
- **This week's explainer:** [MAPPO](../2026-11-15-mappo/README.md)
- **Beat sheet:** [beatsheet.md](beatsheet.md) · [beat_sheet.json](beat_sheet.json) · **Narration:** [script.md](script.md)

## Summary

The week started by understanding the Milestone 2 code line by line, then rebuilt the failed first MAPPO run (`mappo_ladder_s0`, 0–4% success) over twelve short runs. The contact bonus now pays only while the couch moves toward the goal, the couch is lighter (20 kg), exploration noise has a floor, and training was narrowed to L1 and L2 with 2 agents and 3 seeds run in parallel. Stalled episodes showed agents pushing from the side or the goal side of the couch, so a positioning reward, a spawn-behind curriculum and shape-aware spawning were added. v10 reached 73.2% on L1 (39.7% under official tolerances) by training longer, and v12, warm-started from v10 with 50% L1 practice, learned L2 without forgetting L1: **79.6% / 50.0% on L1 and 63.1% / 20.1% on L2**. On the same 900 test episodes, v12 matches the scripted planner that sees the global state (76.6% / 49.6%). Trained with 2 agents, v12 still works with up to 12, best at 5–6 agents. 

## 1. Executive Summary & Engineering Scope

Week 8 is the second week of **Milestone 2 (Shared-Policy MAPPO Baseline & Layout Ladder)** for the **Carry the Couch Together** project.

### Core Research Question
> **Can a team of homogeneous agents—sharing identical neural network weights, relying strictly on local perception, and lacking agent IDs or predefined roles—learn to cooperatively transport a heavy, couch-shaped load through tight obstacles and corridors, and does a shared policy trained with small teams ($N = 2\text{--}4$) generalize zero-shot to large swarms ($N = 8\text{--}12$) across procedural layouts without retraining?**

### Concepts studied
- **MAPPO** (Yu et al., NeurIPS 2022): centralized training with decentralized execution, parameter sharing and IPPO, value normalization, agent-specific critic input, limited data reuse, the PPO clip and death masking. Explained in this week's [MAPPO explainer](../2026-11-15-mappo/README.md).
- **The Milestone 2 code, line by line:** environment changes, the shared actor-critic, buffer, MAPPO update, collector, evaluation and training loop, written up in `docs_self/Milestone_2_Code_Reference.md`.
- **The 24-number observation and the teammate block:** what each index means, how teammate features are summed, and how masking removes a whole teammate row.
- **Training and official tolerances:** training tolerances (0.3 m / 17° within 800 steps) are a looser curriculum stage; official tolerances (0.2 m / 8.6° within 500 steps) are the project's real success definition, used for every final test.

### What was implemented this week
1. **First-run review and fixes:** gated contact bonus, couch mass setting (20 kg), cached contact checks, exploration noise floor, progress checks every 75 iterations, and parallel seed training.
2. **Runs v1–v4:** reward weights and batch size tuned on L1 and L2 with 2 agents, cutting a run from 54 to 21 minutes without training on less data.
3. **Stall diagnosis and fixes:** a per-agent positioning reward, a spawn-behind curriculum and shape-aware spawning.
4. **Runs v5–v12:** longer L1 training (v10), then L2 with a warm start and L1 practice (v12).
5. **Evaluation tools:** a same-test comparison over 900 episodes, four result figures, and a team-size test for 3–12 agents.
6. **Results report:** "Carry the Couch: MAPPO Milestone 2 Results Update" for the team lead.

---

## 3. Codebase Architecture & File Manifest

### New and changed files

```text
rl/
├── src/
│   ├── env/
│   │   ├── couch_transport.py        # + gated contact bonus, couch mass, cached contact checks, position_weight, goal_rot_range
│   │   └── layouts.py                # + shape-aware spawn (min_clearance_radius), spawn-behind option
│   └── training/
│       └── train.py                  # + noise floor, progress checks, warm start, earlier-level practice, L1 check during L2
├── configs/
│   ├── mappo_l1l2.json               # L1 + L2, 2 agents (run name mappo_l1l2_v10)
│   └── mappo_l2_from_v10.json        # L2 warm start from v10 (run name mappo_l1l2_v12)
├── scripts/
│   ├── run_seeds_parallel.sh         # Train 3 seeds at once
│   ├── compare_same_test.py          # Every method on the same 900 test episodes
│   ├── plot_results.py               # Four figures in artifacts/figures/
│   └── test_team_sizes.py            # Frozen policy tested with 3–12 agents
├── runs/mappo_l1l2*_s{0,1,2}/        # v1–v12, config, metrics, eval and final_eval per seed
└── artifacts/                        # same_test_comparison_*.json, team_size_test_mappo_l1l2_v12.json, figures/
```

### Module Responsibilities

| Module | Responsibility |
|---|---|
| `src/env/couch_transport.py` | Contact bonus paid only while the couch moves toward the goal; couch mass; per-agent positioning reward for getting behind the couch. |
| `src/env/layouts.py` | Spawn-behind curriculum and shape-aware spawning so agents never start inside the couch. |
| `src/training/train.py` | Exploration noise floor, progress checks, starting from a checkpoint, practice on earlier levels, and an L1 check during L2 training. |
| `scripts/compare_same_test.py` | Random, heuristic, scripted planner and trained policies on the same 900 test episodes. |
| `scripts/test_team_sizes.py` | The 2-agent policy, frozen, on teams of 3–12. |

---

## 4. Technical Implementation Details

### 4.1 Reviewing the First Run

`mappo_ladder_s0` missed every phase threshold: 0–4% under official tolerances on L1 and 0% on L2–L5. Of its 8.7 hours, training took about 5.9 h and evaluation about 2.9 h; evaluating every 10 iterations cost about a third of the run time. It used one run seed (0), with every environment seed derived from it.

### 4.2 Changes Before v1

| Change | Purpose |
|---|---|
| Contact bonus paid only while the couch moves toward the goal | Stops the "hug the couch" reward hack |
| Couch mass setting; the new config uses 20 kg | Makes early learning easier |
| Contact checks cached once per step | Speed |
| Exploration noise floor 0.40, no entropy decay | Keeps noise from collapsing (it fell to 0.18 in `mappo_ladder_s0`) |
| Progress checks every 75 iterations | Less time spent on evaluation |
| `scripts/run_seeds_parallel.sh` | 3 seeds trained at once |
| L1 and L2 only, 2 agents only (`configs/mappo_l1l2.json`) | A smaller problem first; L3–L5 and 2–4 agents stay in the config, disabled |

All 46 tests passed after these changes.

### 4.3 Runs v1–v4 (3 seeds each, 2 agents)

| Run | Change | Outcome |
|---|---|---|
| v1 | First run with the changes above | Pushed the couch toward the goal but didn't rotate it; L1 0–6% official |
| v2 | Rotation weight 2 → 8, wall penalty 0.05 → 0.6, 128 environments per group with 4× fewer iterations (same data; 54 → 21 min) | Rotated in place without moving it; worse |
| v3 | Rotation weight 4 | Moved and turned; L1 12–18% training tolerance |
| v4 | L1 300 iterations, 50% earlier-level practice during L2 | L1 22–28% at the end of L1, but lost during L2; L2 0% |

### 4.4 Stall Diagnosis

In v5's stalled episodes the agents kept pushing from the side or the goal side of the couch, so their pushes cancelled out. Three fixes followed:
- a per-agent reward for getting behind the couch (`position_weight`);
- a spawn-behind curriculum;
- shape-aware spawning, so agents never start inside the couch (`min_clearance_radius` in `layouts.py`).

### 4.5 Runs v5–v12

| Run | Change | L1 result (training / official) |
|---|---|---|
| v5 | L1 only, 600 iterations | Plateaued at 28–38% (50-episode checks); 6–7% official on 100 episodes |
| v6 | Positioning reward + spawn-behind | 25–29% / 10–14% |
| v7 | Rotation reward doubled within 0.5 m of the goal + shape-aware spawn | 29.3% / 13.0% (900 episodes) |
| v8 | Rotation curriculum (±30° → ±180°) | 10.4% / 3.6%; reverted |
| v9 | v7 setup with gamma 0.995 | 26.2% / 9.6%, level with v7 |
| **v10** | 1,200 iterations (normal-spawn phase 300 → 900) | **73.2% / 39.7%**, still rising at the end |
| v11 | L2, warm start from v10, 50% L1 practice, wall penalty 0.6 | Stopped: agents learned not to move the couch |
| **v12** | Same as v11 with wall penalty 0.05 | **L1 79.6% / 50.0%, L2 63.1% / 20.1%** |

The main gain came from training longer (v10). v12 shows that one set of weights can do both L1 and L2 without catastrophic forgetting, because half of its L2 training episodes were L1 practice.

### 4.6 Same-Test Comparison on L1 (900 episodes)

| Method | Training tolerance | Official tolerance |
|---|---|---|
| Random | 0.6% | 0.2% |
| Heuristic | 19.8% | 10.1% |
| Scripted planner (sees the global state) | 76.6% | 49.6% |
| v10 | 73.2% | 39.7% |
| **v12** | **79.6%** | **50.0%** |


### 4.7 Team-Size Test

v12, trained with 2 agents only, was tested with 3–12 agents on L1 and L2. It was best at 5–6 agents (L1 93% training / 63% official at N = 5), declining gradually to 70% / 33% at N = 12. Teams of 10–12 agents overlap at the start (45% of episodes at N = 10, 100% at N = 11–12), so the large-team numbers are affected by invalid starts.

---

## 5. Execution Guide & Reproducibility

### 1. Training
```bash
# v10: L1 + L2 config, 3 seeds in parallel
scripts/run_seeds_parallel.sh configs/mappo_l1l2.json 0 1 2
# v12: L2 with a warm start from v10 and 50% L1 practice
scripts/run_seeds_parallel.sh configs/mappo_l2_from_v10.json 0 1 2
```

### 2. Evaluation and Figures
```bash
.venv/bin/python scripts/compare_same_test.py --run mappo_l1l2_v12 --level 1
.venv/bin/python scripts/test_team_sizes.py --run mappo_l1l2_v12 --levels 1 2
.venv/bin/python scripts/plot_results.py
```

---

## 6. Generated Deliverables & Output Artifacts

1. **Runs:** `runs/mappo_l1l2*_s{0,1,2}/` for v1–v12 (config, metrics, evaluation curves, `final_eval.json`).
2. **Configs:** `configs/mappo_l1l2.json`, `configs/mappo_l2_from_v10.json`.
3. **Comparisons:** `artifacts/same_test_comparison_mappo_l1l2_v10.json`, `artifacts/same_test_comparison_mappo_l1l2_v12.json` and their L2 versions.
4. **Team-size test:** `artifacts/team_size_test_mappo_l1l2_v12.json`.
5. **Figures:** `artifacts/figures/` (comparison, learning curves, success by start angle, wall penalty v11 vs v12).
6. **Documents:** `docs_self/Milestone_2_Code_Reference.md`, `Mileston2_exp_self.md`, and the "Carry the Couch MAPPO Milestone 2 Results Update" report.

---


## Attribution and Contribution

Research and review by Kriti S.: studying the Milestone 2 code, the observation and masking; approving the first-run fixes; asking for shorter runs; choosing L1 + L2 for the team-size test; questioning the reward, success angles, policies, hyperparameters and direction of the work; and editing the Milestone 2 results report. AI assistance: the code walkthrough, the v1–v12 changes and runs, the diagnoses and the results report were produced in a Claude Code working session that I directed and reviewed.
