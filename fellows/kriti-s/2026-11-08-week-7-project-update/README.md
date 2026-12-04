# Week 7: Carry the Couch Milestone 2 — Layout Ladder, Baselines, MAPPO Training Pipeline, and a First Full Training Run

- **Week:** 2–8 Nov 2026
- **Group:** RL Environment
- **Project:** Carry the Couch
- **Primary systems investigated:** Five-Level Layout Ladder (L1–L5), Solid Wall Obstacles & Collision Penalty, Heuristic and Privileged Scripted Baselines, Shared-Policy MAPPO with a Deep Sets Actor and Team-Level Critic, Rollout Buffer & GAE, Curriculum Trainer (Phases 2A–2F), Reward Hacking Diagnosis, Training Runtime Analysis
- **Code:** [Neynax-AI/learning-environments/carry-the-couch](https://github.com/Nenyax-AI/team-work/tree/main/projects/learning-environments/carry-the-couch)
- **Progress video:** [Week 7 Video](https://drive.google.com/file/d/11EoVuqe2Ex7c64GuoiO-Ytl6Bg3y4JBr/view?usp=sharing)
- **Frictional log:** [FRICTIONAL.md](FRICTIONAL.md)
- **This week's explainer:** [RL Foundations](../2026-11-08-rl-foundations/README.md)
- **Beat sheet:** [beatsheet.md](beatsheet.md) · [beat_sheet.json](beat_sheet.json) · **Narration:** [script.md](script.md)

## Summary

The week moved Carry the Couch from Milestone 1 into Milestone 2. A five-level layout ladder (open floor, dividing wall, corridor, a gate narrower than the couch, and an L-shaped turn) was added, with walls as solid obstacles carrying a collision penalty, plus a heuristic baseline and a privileged scripted reference controller. The shared-policy MAPPO stack was then built: a Deep Sets actor that acts on each agent's local view, a team-level critic used only during training, a rollout buffer with GAE, an evaluator and a six-phase curriculum. The repository's 46 tests pass. A first run learned to hug the couch for the contact bonus without moving it, so the reward was changed and training restarted. The full run took 8.7 hours (70M agent-steps, 1,900 iterations), and every curriculum phase missed its target: final success under official tolerances was 0–4% on level 1 and 0% on levels 2–5. The policy held the couch but pushed sideways. The pipeline now runs end to end; the next step is reward and spawn fixes, and faster runs.

## 1. Executive Summary & Engineering Scope

Week 7 is the first week of **Milestone 2 (Shared-Policy MAPPO Baseline & Layout Ladder)** for the **Carry the Couch Together** project. 

### Core Research Question
> **Can a team of homogeneous agents—sharing identical neural network weights, relying strictly on local perception, and lacking agent IDs or predefined roles—learn to cooperatively transport a heavy, couch-shaped load through tight obstacles and corridors, and does a shared policy trained with small teams ($N = 2\text{--}4$) generalize zero-shot to large swarms ($N = 8\text{--}12$) across procedural layouts without retraining?**

### Concepts studied
Alongside the build, I studied the theory behind Milestone 2:
- **Reinforcement learning foundations:** returns, value functions and Bellman equations.
- **Policies as networks:** how an MLP becomes a Gaussian policy.
- **Policy gradients:** the log-derivative trick, baselines and advantages.

MAPPO itself was not studied fully this week.

### What was implemented this week
1. **Layout ladder, levels 1–5:** walls as solid static obstacles, wall-collision detection, a reward penalty and an info flag.
2. **Baselines:** a decentralized heuristic baseline and a privileged scripted reference controller.
3. **Milestone 2 plan and algorithm choice:** MAPPO with shared weights and a permutation-invariant team critic, IPPO as the comparison, and random, heuristic and scripted baselines.
4. **MAPPO training stack:** shared actor-critic model, rollout buffer with GAE, PPO update, collector, evaluator and curriculum trainer, with configs, scripts and 9 new tests.
5. **First full training run:** `mappo_ladder_s0`, with a reward-hacking fix before it and a diagnosis after it.
6. **Setup review:**: epochs, value normalization, evaluation inputs and death masking.

---

## 3. Codebase Architecture & File Manifest

### New and changed files

```text
rl/
├── src/
│   ├── env/
│   │   ├── couch_transport.py        # + solid walls, obs_mode="structured", terminated/truncated
│   │   ├── layouts.py                # + layout ladder L1–L5, SymmetricDeadlockLayout
│   │   └── wrappers.py               # + wall integration
│   ├── baselines/
│   │   ├── heuristic_baseline.py     # Decentralized closed-loop heuristic baseline
│   │   └── scripted_controller.py    # Privileged scripted reference controller
│   ├── models/
│   │   └── shared_policy.py          # Shared Deep Sets actor-critic (MAPPO or IPPO critic)
│   └── training/
│       ├── state.py                  # Observation stacking and team-level critic state
│       ├── buffer.py                 # Rollout buffer with GAE
│       ├── mappo.py                  # PPO update
│       ├── collector.py              # One VMAS env per (level, team size)
│       ├── evaluate.py               # Deterministic evaluation on fixed validation seeds
│       └── train.py                  # Curriculum trainer
├── configs/                          # mappo_default.json, mappo_smoke.json
├── scripts/                          # check_solvability, compare_baselines, noise_ablation, plot_curves, reproduce.sh
├── tests/                            # + test_layouts.py, test_baselines.py, test_mappo.py
├── runs/mappo_ladder_s0/             # config, metrics.csv, eval.csv, final_eval.json
├── artifacts/                        # benchmark results, solvability check, baseline comparison, demo GIFs and plots
├── demo_baseline.py · demo_physics_tests.py
```

### Module Responsibilities

| Module | Responsibility |
|---|---|
| `src/env/layouts.py` | Layout ladder L1–L5, and a mirror-symmetric start (`SymmetricDeadlockLayout`) for the noise study. |
| `src/baselines/heuristic_baseline.py` | `DecentralizedPotentialFieldPolicy` and `HeuristicBaselineController`: assign push positions at the back of the couch and push forward. |
| `src/baselines/scripted_controller.py` | Privileged reference controller (global state and agent indices), used only to check that level 1 is solvable. |
| `src/models/shared_policy.py` | `SharedActorCritic`: one set of weights for every agent, with no agent ID in the inputs. |
| `src/training/buffer.py` · `mappo.py` | Rollout storage with GAE; clipped PPO update with value clipping, entropy decay, gradient clipping and KL early stopping. |
| `src/training/collector.py` · `evaluate.py` · `train.py` | Rollout collection per (level, team size); evaluation on fixed seeds; the curriculum trainer with logging and checkpoints. |

---

## 4. Technical Implementation Details

### 4.1 Layout Ladder (Levels 1–5)

| Level | Layout | What it tests |
|---|---|---|
| L1 | Open floor, 6 × 6 m | Basic force coordination |
| L2 | Dividing wall (0.2 × 3.0 m at x = 0) with 1.5 m gaps around it | Steering around an obstacle |
| L3 | Corridor 1.8 m wide, 4.0 m long | Moving straight in a confined space |
| L4 | Gate 0.9 m wide, narrower than the 1.2 m couch | Rotating 90° in place to fit through |
| L5 | L-shaped corridor, 1.8 m wide | Moving in, turning at the corner, moving out |

Walls are solid static obstacles in VMAS (`couch_transport.py`, `wrappers.py`), with wall-collision detection, a reward penalty and an info flag.

### 4.2 Baselines

- **Heuristic baseline** (`heuristic_baseline.py`): works from the 24-number local observation without global state, assigns push positions at the back of the couch and pushes forward. It does use the agent's index to pick its push position (`act()` takes `agent_idx`), so it is not an ID-free comparison with the MAPPO policy. In a 50-seed benchmark it moved the couch 0.173 m closer to the goal on L1 and 0.224 m on L2, with no wall collisions, on a task of roughly 1.4 m. In the later comparison it reached 6–12% success on L1 and 0% on L2–L4.
- **Privileged scripted controller** (`scripted_controller.py`): uses global state and agent indices, as a solvability check only. After three rounds of fixes (agents switching between pushing and moving, the push-lane test, face selection), it reaches 88–98% on L1 under curriculum tolerances (0.3 m, 0.3 rad, 800 steps) and 28–60% under official tolerances (0.2 m, 0.15 rad, 500 steps).

### 4.3 Shared-Policy MAPPO Model

`SharedActorCritic` (`src/models/shared_policy.py`) uses one set of weights for every agent and no agent ID anywhere in its inputs:
- **Actor:** each agent's local observation (`obs_mode="structured"`: a 20-number vector of ego state, couch, goal and private noise) plus an unordered set of visible teammates. Teammates pass through a Deep Sets encoder with mean pooling and an "any teammate visible" flag, then a LayerNorm MLP trunk and a Gaussian action head.
- **Critic:** a permutation-invariant team-level critic (MAPPO), or a local critic (IPPO) for comparison. The team-level state is seen only during training; evaluation runs the actor alone, on local observations.
- **Normalization:** running observation normalizers are saved with the checkpoint.

### 4.4 Training Stack and Curriculum

The trainer (`src/training/train.py`) runs PPO with $\gamma = 0.99$, GAE $\lambda = 0.95$, clip $0.2$, learning rate $3 \times 10^{-4}$, 128-step rollouts and 32 environments per (level, team size) group. Time-limit truncation is bootstrapped separately from success. The curriculum runs six phases, each with a success threshold and an iteration budget:

| Phase | Level | Team sizes | Threshold | Iterations | Epochs |
|---|---|---|---|---|---|
| 2A | L1 | 2 | 85% | 300 | 5 |
| 2B | L1 | 2–4 | 85% | 300 | 5 |
| 2C | L2 | 2–4 | 70% | 300 | 4 |
| 2D | L3 | 2–4 | 70% | 300 | 4 |
| 2E | L4 | 2–4 | 60% | 400 | 3 |
| 2F | L5 | 2–4 | — | 300 | 3 |

A phase that uses its whole budget without reaching its threshold advances anyway, and the miss is recorded in `final_eval.json`.

### 4.5 Reward Hacking and the Reward Change

The first training run learned to hug the couch to collect the contact bonus without moving it. The run configuration was changed and training restarted with these reward weights:

| Term | Environment default | Restarted run |
|---|---|---|
| Progress toward goal | 1.0 | 10.0 |
| Heading alignment | 0.5 | 2.0 |
| Contact bonus | 0.05 | 0.005 |
| Wall-collision penalty | — | 0.05 |

### 4.6 Training Run `mappo_ladder_s0`

The run took 8.7 hours (31,384 s), 69,952,000 agent-steps and 1,900 iterations. Every curriculum phase missed its threshold. Final evaluation under official tolerances (0.2 m, 0.15 rad, 500 steps; 50 episodes per cell):

| Level | Success, N = 2 | N = 3 | N = 4 |
|---|---|---|---|
| L1 | 4% | 0% | 2% |
| L2 | 0% | 0% | 0% |
| L3 | 0% | 0% | 0% |
| L4 | 0% | 0% | 0% |
| L5 | 0% | 0% | 0% |

**Diagnosis:** the policy settled on a cheaper strategy: hold onto the couch, push sideways to rotate it, and keep effort low. It touched the couch 91% of the time, but its push direction was nearly perpendicular to the goal (cosine 0.05), agents spawned at the couch's sides, and exploration noise fell too far (standard deviation 0.6 → 0.18).

**Runtime:** about 67% of the time went to simulation in small batches, where step cost is mostly fixed, and about 33% to evaluation. There was no early stop after level 1 failed.

### 4.7 Setup Review

| Question | Finding |
|---|---|
| Epochs | 5 (2A, 2B), 4 (2C, 2D) and 3 (2E, 2F), with 4 minibatches each: 30,000 gradient steps in total. KL early stopping never triggered. |
| Value normalization | Not used (no ValueNorm or PopArt); reward scaling, advantage normalization and observation normalization are. Probably not the main cause of the failure. |
| Evaluation inputs | Local observations only; the global state reaches only the critic, during training. |
| Death masking | Not implemented and not needed: agents never leave an episode early. |

### 4.8 Verification Suite

Six test files, 46 tests, all passing: `test_couch_env.py` (8), `test_body.py` (11), `test_budget.py` (7), `test_layouts.py` (6), `test_baselines.py` (5) and `test_mappo.py` (9). The MAPPO tests cover tensor shapes, permutation invariance and equivariance, GAE including truncation, log-probabilities, gradients, checkpoint round trips, the absence of identity inputs, and an end-to-end smoke run.

---

## 5. Execution Guide & Reproducibility

### 1. Running the Tests and the Solvability Check
```bash
.venv/bin/python run_tests.py
.venv/bin/python scripts/check_solvability.py
```

### 2. Training
```bash
# MAPPO curriculum run (the week 7 run)
.venv/bin/python -m src.training.train --config configs/mappo_default.json --run_id mappo_ladder_s0 --seed 0
# IPPO comparison
.venv/bin/python -m src.training.train --config configs/mappo_default.json --run_id ippo_ladder_s0 --critic_type ippo
```

### 3. Evaluation and Plots
```bash
.venv/bin/python scripts/compare_baselines.py --policy MAPPO=checkpoints/mappo_ladder_s0/latest.pt
.venv/bin/python scripts/noise_ablation.py --checkpoint checkpoints/mappo_ladder_s0/best_L1.pt
.venv/bin/python scripts/plot_curves.py runs/mappo_ladder_s0
```

---

## 6. Generated Deliverables & Output Artifacts

1. **Layout ladder and baselines:** `src/env/layouts.py`, `src/baselines/heuristic_baseline.py`, `src/baselines/scripted_controller.py`, `artifacts/baseline_benchmark_results.json`.
2. **MAPPO stack:** `src/models/shared_policy.py`, `src/training/`, `configs/mappo_default.json`, `configs/mappo_smoke.json`, and five scripts under `scripts/`.
3. **Training run:** `runs/mappo_ladder_s0/` (config, metrics, evaluation curves, `final_eval.json`).
4. **Reference results:** `artifacts/m2_solvability_L1.json` and `artifacts/m2_baseline_comparison_baselines_only.md`.
5. **Demos:** `demo_baseline.py`, trajectory plots and metrics for the baseline and the physics tests.

---

## 7. Downstream Dependencies & Next Steps

Raised this week but not implemented yet:
- **Get the policy pushing:** remove or gate the contact bonus, drop the rotation reward early on, spawn agents behind the couch, keep exploration noise from collapsing, and start with a lighter couch.
- **Faster runs:** larger environment batches, less frequent evaluation, an early abort when a phase fails, cached contact checks, and seeds run in parallel.
- **Value function:** ValueNorm, and a looser value clip.
- **Analysis:** run the trained checkpoint through `compare_baselines.py`, `plot_curves.py` and `noise_ablation.py`.


## Attribution and Contribution

Work by Kriti S.: weekly results structured into a 12-beat update (`claude-liam-couch-week-seven`), narration reviewed and approved with edits to B01 and B09, voiced via Kokoro `am_onyx` (Liam in for Kriti). Research and review by Kriti S.: studying RL foundations and policy gradients; reviewing the Milestone 2 plan against the project plan; choosing to let the full training run continue; and questioning the run's failure, runtime, epochs, value normalization, evaluation inputs and death masking.
