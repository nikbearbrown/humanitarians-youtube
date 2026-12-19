### Week 6 - November 29 to December 5, 2026
## RL Teaching Environment Development and Benchmarking (v0.1)

### Overview

This week focused on implementing the first functional version of ImmuneUnite's reinforcement learning environment, introducing simulated learners, structured teaching actions, and a reproducible evaluation framework.

### Key Contributions and Outcomes

- **RL Environment Development:** Built v0.1 with eight interconnected educational concepts covering RA, PsA, and SLE, including prerequisites and misconception handling.
- **Learner Simulation:** Implemented Bayesian Knowledge Tracing (BKT) with four simulated learner styles to model knowledge acquisition and different learning preferences.
- **Teaching Policy Development:** Defined six teaching actions and trained a tabular Q-learning policy using a reward based on hidden post-test improvement.
- **Benchmarking and Evaluation:** Compared Q-learning against random, rule-based, and adaptive rule-based strategies using 5,000 simulated learners per approach and a shifted evaluation simulator.
- **Experimental Findings:** Q-learning achieved a mean post-test score of 0.560, outperforming basic baselines but remaining comparable to the strongest time-matched rule-based strategy (0.562). Performance declined under distribution shift, revealing limitations in generalization and personalization.
- **Research Reliability:** Addressed reward hacking, sparse rewards, simulator calibration, and unfair baseline comparisons.

### Hours Breakdown

| **Activity** | **Hours** |
|---|---:|
| RL environment and concept map development | 8 |
| Learner simulation and reward design | 7 |
| Q-learning implementation and benchmarking | 8 |
| Evaluation, debugging, and research documentation | 7 |
| Weekly team meeting and preparation | 2 |
| **Total Estimated Hours** | **32** |

### Supporting Evidence

- [ImmuneUnite Project Repository](https://github.com/Nenyax-AI/team-work/tree/main/projects/causal-science/ImmuneUnite)
- [Research Progress Log](https://github.com/Nenyax-AI/team-work/blob/main/projects/causal-science/ImmuneUnite/lab-work-progress.md)
- [Week 6 Progress Video](https://drive.google.com/drive/folders/16qRj1PTOJoajFHWVKzEMLlpzzCWuAS_z)

### Challenges

- **Limited Personalization:** Q-learning selected similar teaching strategies across learner styles because its observations did not adequately capture learner differences.
- **Generalization:** Performance declined on the shifted simulator, indicating sensitivity to training assumptions.
- **State Representation:** The environment did not expose remaining session time, contributing to inefficient teaching decisions.
- **Medical Validation:** Educational content required further verification against authoritative medical sources, and simulation results could not establish real-world effectiveness.
