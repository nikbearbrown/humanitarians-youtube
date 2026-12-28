# Weekly Hours: Week 10 — Policy Decompilation: Three Environments, Planted Rules and Reproducible Training

**Project:** RL_Environment — Policy Decompilation for Optimus  
**Report:** [Work Report](work_report.md)  
**Friction Log:** [Friction Log](FRICTIONAL.md)  
**Report Week:** Nov 23 to Nov 29, 2026  
**Total Hours:** 20 hrs

---

## Weekly Hours Breakdown

| Category | Activity / Task Description | Hours |
|---|---|---:|
| **Reproducible SB3 Training & Configs (`src/train_sb3.py`, `configs/*.json`)** | Seeded, config-driven Stable-Baselines3 training (PPO for CartPole, DQN for Acrobot and MountainCar); environment registry with certified input boxes (`src/envs.py`) | 5.0 |
| **Acrobot & MountainCar Training (incl. failed runs)** | DQN 32×32 agents; diagnosing MountainCar's failure to learn (velocity ±0.07 vs position 1.8); input rescaling folded into the first layer; abandoned 64×64 and 300k-step runs; bit-identical retrain check | 6.0 |
| **Planted-program Validation (`cli.py planted`)** | Training networks to copy 3 known rules, decompiling them blind; checking certified program = network on 20,000 box samples and rule recovery (boundary cosine) | 4.0 |
| **Benchmarks & Cross-environment Summary (`benchmark.py`, `results/SUMMARY.md`)** | Running every method on Acrobot and MountainCar under the shared protocol; writing the cross-environment summary | 3.0 |
| **Weekly Meetings** | Weekly meetings with supervisors | 1.0 |
| **Report & README** | Project README and weekly report | 1.0 |
| **Total** | | **20.0** |
