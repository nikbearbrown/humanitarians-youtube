# Week 10: Policy Decompilation — Three Environments: Reproducible Training, Planted-Program Validation, Acrobot and MountainCar

- **Week:** 23–29 Nov 2026
- **Group:** RL Environment
- **Project:** Policy Decompilation
- **Primary systems investigated:** Stable-Baselines3 Training (PPO, DQN), Config-Driven Reproducibility, Certified Input Boxes, Planted-Program Validation, Observation Rescaling Folded into Weights, Cross-Environment Benchmark
- **Code:** [maitripasale/policy-decompilation](https://github.com/maitripasale/policy-decompilation)
- **Progress video:** [Progress Video](https://drive.google.com/file/d/1THR-HQ02NYwCOhomuJkpuimvVsWsPAg9/view?usp=sharing)
- **Frictional log:** [FRICTIONAL.md](FRICTIONAL.md)

## 1. Introduction

By the end of Week 8, the weight-based decompiler with certified folding matched the CartPole agent on **100/100 unseen games, at every step**. That covered only one environment and one agent, and the agent came from hand-run training that could not be exactly reproduced.

This week tested whether the result holds beyond CartPole, and whether the decompiler recovers the *right* answer when the answer is known. The week covered five streams:

1. Seeded, config-driven Stable-Baselines3 training ([`src/train_sb3.py`](https://github.com/maitripasale/policy-decompilation/blob/main/src/train_sb3.py), [`configs/`](https://github.com/maitripasale/policy-decompilation/tree/main/configs)).
2. Three registered environments with certified input boxes ([`src/envs.py`](https://github.com/maitripasale/policy-decompilation/blob/main/src/envs.py)).
3. Planted-program validation (`cli.py planted` → [`results/planted/`](https://github.com/maitripasale/policy-decompilation/tree/main/results/planted)).
4. Training and benchmarking Acrobot and MountainCar ([`benchmark.py`](https://github.com/maitripasale/policy-decompilation/blob/main/benchmark.py)).
5. A cross-environment summary ([`results/SUMMARY.md`](https://github.com/maitripasale/policy-decompilation/blob/main/results/SUMMARY.md)).

The main outcome: **certified code matched every move on 100/100 unseen games in all three environments**, and recovered planted rules exactly. Limits: one agent per environment, no confidence intervals, no held-out final test and no simple baselines yet.

## 2. Reproducible Training

| Environment | Algorithm | Network |
| :--- | :--- | :--- |
| CartPole-v1 | PPO | 16×8 |
| Acrobot-v1 | DQN | 32×32 |
| MountainCar-v0 | DQN | 32×32 |

Each agent is trained from a JSON config in `configs/` with a fixed seed. Hyperparameters come from RL Baselines3 Zoo, with the network shrunk. **Check:** retraining MountainCar from its config reproduces the saved weights bit for bit.

## 3. MountainCar: Input Scaling

Without input scaling, MountainCar did not learn:
- A 32×32 network never reached the goal in 150k steps.
- A 64×64 network had not reached it by 55k steps when stopped.

The inputs are on very different scales: velocity spans ±0.07, while position spans 1.8.

**Fix:** observations are rescaled to `[-1, 1]` with the simulator's fixed limits during training. Because rescaling is linear, it is folded exactly into the first layer on export, so the decompiled program still uses raw units. The 32×32 agent then reached the goal (mean evaluation return −131).

**Fragility:** the same config run for 300k steps (which changes the exploration schedule) never reached the goal. The config stays at 150k steps, and the abandoned 64×64 config was removed.

## 4. Planted-program Validation

Networks were trained to imitate three rules chosen in advance, then decompiled without access to the rule:

| Planted rule | Environment |
| :--- | :--- |
| `push_right if pole_theta + 0.3*pole_omega > 0` (linear) | CartPole |
| `push_right if velocity > 0 else push_left` (linear) | MountainCar |
| `if \|pole_theta\| < 0.05: push_right if pole_omega > 0 else: push_right if pole_theta > 0` (piecewise) | CartPole |

- **Exactness:** for all 3 rules, the certified program equals the network on **100.0000% of 20,000 samples** drawn from the whole input box.
- **Recovery:** both linear rules were recovered exactly. The decision boundary points the same way as the planted rule's (boundary cosine **1.0000**), using the expected inputs.

## 5. Cross-environment Results

100 unseen games per environment (seed-0 agent):

| Environment | Best tree: same move | Best tree: perfect games | Certified: same move | Certified: perfect games |
| :--- | ---: | ---: | ---: | ---: |
| CartPole (PPO 16×8) | 92.78% | 0 / 100 | 100.000% | **100 / 100** |
| Acrobot (DQN 32×32) | 94.66% | 2 / 100 | 100.000% | **100 / 100** |
| MountainCar (DQN 32×32) | 97.75% | 22 / 100 | 100.000% | **100 / 100** |

**Program size:** the exact programs are long, about 1,650 AST nodes for CartPole and about 9,800 for Acrobot. On Acrobot, a decision tree beats the simplifier at small sizes.

## 6. Status and Next Steps

| Item | Status |
| :--- | :--- |
| Seeded, config-driven training | Done: bit-identical retrain (MountainCar) |
| Three environments with certified boxes | Done |
| Planted-program validation | Done: exact on all 3; linear rules recovered |
| Certified exactness across environments | Done: 100/100 in all three |
| Multiple agents, intervals, held-out test, baselines | **Not started** |
| Readable exact programs | **Open** |

**Next week (Nov 30 – Dec 6):**
- Train independent agents per environment.
- Add a held-out final test and confidence intervals.
- Compare against simple baselines (a hand-written rule and a random policy).
