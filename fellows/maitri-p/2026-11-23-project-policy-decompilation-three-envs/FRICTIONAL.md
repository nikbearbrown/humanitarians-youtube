# Friction Log: Week 10 — Policy Decompilation: Three Environments, Planted Rules and Reproducible Training

**Project:** RL_Environment — Policy Decompilation for Optimus  
**Report:** [Work Report](work_report.md)  
**Hours Log:** [Weekly Hours](HOURS.md)  
**Report Week:** Nov 23 to Nov 29, 2026

---

## 1. Focus of the week

- Replacing hand-run training with seeded, config-driven Stable-Baselines3 training: PPO for CartPole, DQN for Acrobot and MountainCar ([`src/train_sb3.py`](https://github.com/maitripasale/policy-decompilation/blob/main/src/train_sb3.py), [`configs/`](https://github.com/maitripasale/policy-decompilation/tree/main/configs)).
- Registering three environments with their certified input boxes ([`src/envs.py`](https://github.com/maitripasale/policy-decompilation/blob/main/src/envs.py)).
- Planted-program validation: training networks to copy 3 known rules, then decompiling them without access to the rule (`cli.py planted` → [`results/planted/`](https://github.com/maitripasale/policy-decompilation/tree/main/results/planted)).
- Training and benchmarking Acrobot (DQN 32×32) and MountainCar (DQN 32×32) with [`benchmark.py`](https://github.com/maitripasale/policy-decompilation/blob/main/benchmark.py).
- A cross-environment summary ([`results/SUMMARY.md`](https://github.com/maitripasale/policy-decompilation/blob/main/results/SUMMARY.md)).

## 2. What was tried, and what was expected

- **Seeded, config-driven training.** Expectation: training every agent from a saved config with fixed seeds would remove last week's reproducibility gap (an unrecorded fine-tuning pass) and make any checkpoint rebuildable.
- **More environments with certified boxes.** Expectation: if certified folding is not CartPole-specific, it should match the network on every step in Acrobot and MountainCar too, given a correct input box for each.
- **Planted programs.** Expectation: training a network to imitate a rule chosen in advance, then decompiling it blind, would show whether the decompiler recovers the *right* thing, not just something that agrees with the network.
- **Standard DQN on MountainCar with a small network.** Expectation: RL Baselines3 Zoo hyperparameters with the network shrunk to 32×32 would still learn to reach the goal.

## 3. Points of resistance, and next steps taken

### MountainCar never learned without input scaling
- **Resistance:** without input scaling, a 32×32 network never reached the goal in 150k steps, and a 64×64 network had not reached it by 55k steps when stopped. The two inputs are on very different scales: velocity spans ±0.07, while position spans 1.8.
- **Next step:** rescaled the inputs to `[-1, 1]` with the simulator's fixed limits during training, then folded the rescaling exactly into the first layer on export. The decompiled code therefore still reads raw units. The 32×32 agent then reached the goal (mean return −131).

### The same config with a longer run failed
- **Resistance:** running the same config for 300k steps changes the exploration schedule, and that run never reached the goal.
- **Next step:** kept 150k steps, documented that DQN on MountainCar is fragile, and removed the abandoned 64×64 config. Retraining the 150k config gives **bit-identical weights**, which confirms reproducibility.

### Exact programs are long, and simplification still lags trees on Acrobot
- **Resistance:** the certified programs are about 1,650 AST nodes for CartPole and about 9,800 for Acrobot. On Acrobot, a decision tree beats the simplifier at small program sizes.
- **Next step:** recorded it as an open problem. Exactness now holds across environments; readability does not yet.

## 4 . Understood now, and still unresolved

### Understood
- **Known answers are the real test:** agreeing with a network shows the program copies the network. Only networks trained on a rule chosen in advance show the decompiler recovers the *right* thing. The certified program equalled the network on 100.0000% of 20,000 samples from the whole box for all 3 planted rules, and both linear rules were recovered exactly (boundary cosine 1.0000).
- **Small networks need scaled inputs, and that costs nothing in exactness:** input rescaling is a linear map, so it can be folded into the first layer, and the decompiled program still works in raw units.
- **Exactness generalises across these three environments:** certified code matched every move on 100/100 unseen games in CartPole, Acrobot and MountainCar. The best tree got 92.78%, 94.66% and 97.75% of moves, with 0, 2 and 22 perfect games.

### Unresolved (To Be Tested in Week 11)
- **One agent per environment is not enough evidence:** train independent agents per environment.
- **No held-out final test and no confidence intervals:** add both to the protocol.
- **No simple baselines:** compare against a hand-written rule and a random policy.
- **Readability:** exact programs remain long (about 1,650 and 9,800 nodes), and simplification is still behind trees on Acrobot.

**Evidence:** [beat_sheet.json](beat_sheet.json) · [README.md](README.md) · [results/SUMMARY.md](https://github.com/maitripasale/policy-decompilation/blob/main/results/SUMMARY.md) · [results/planted/results.json](https://github.com/maitripasale/policy-decompilation/blob/main/results/planted/results.json)
