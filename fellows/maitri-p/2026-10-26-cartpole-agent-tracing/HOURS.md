# Weekly Hours: Week 6 — Policy Decompilation: Trained CartPole Baseline and Full Activation Recording

**Project:** RL_Environment — Policy Decompilation for Optimus  
**Report:** [Work Report](work_report.md)  
**Friction Log:** [Friction Log](FRICTIONAL.md)  
**Report Week:** Oct 26 to Nov 1, 2026  
**Total Hours:** 20 hrs

---

## Weekly Hours Breakdown

| Category | Activity / Task Description | Hours |
|---|---|---:|
| **Network Design & REINFORCE Training (`src/policy.py`, `src/train.py`)** | Designing the `4 → 16 → 8 → 2` ReLU policy (234 parameters, 24 hidden neurons) with an activation-returning forward pass; writing batched REINFORCE training and training the first CartPole agent | 6.0 |
| **Rollout Tracer & Recording (`src/tracer.py`)** | Recording state, action and all 24 hidden activations per step; saving to `data/trajectories.npz` | 3.0 |
| **Neuron Co-activation Analysis (`src/correlations.py`)** | Neuron correlation matrix and neuron–action correlations; identifying neurons that never switch; `artifacts/neuron_correlations.png` | 4.0 |
| **Tests (`tests/`)** | Unit tests for the policy, tracer, correlations and edge cases | 2.0 |
| **Weekly Meeting** | Weekly meeting with supervisors | 1.0 |
| **Notes & Documentation** | Project notes and weekly documentation | 2.0 |
| **Brutalist Videos** | Project-update video (16:9 and 9:16): beat sheet, review and checks | 2.0 |
| **Total** | | **20.0** |
