# Weekly Hours: Week 8 — Policy Decompilation: Exact Code from the Weights with Certified Folding

**Project:** RL_Environment — Policy Decompilation for Optimus  
**Report:** [Work Report](work_report.md)  
**Friction Log:** [Friction Log](FRICTIONAL.md)  
**Report Week:** Nov 9 to Nov 15, 2026  
**Total Hours:** 20 hrs

---

## Weekly Hours Breakdown

| Category | Activity / Task Description | Hours |
|---|---|---:|
| **Weight-based Decompiler (`src/exact_decompiler.py`)** | Classifying each ReLU neuron as dead, always on or switching; folding dead and always-on neurons; emitting one line of code per switching neuron; empirical folding from recorded play | 5.0 |
| **Interval Bounds & Certified Folding (`src/exact_decompiler.py`)** | Interval bound propagation over the CartPole input box (termination limits for position and angle, assumed speed bounds); folding only neurons proven dead or always on | 6.0 |
| **Evaluation Protocol & Benchmark (`src/evaluate.py`, `benchmark.py`)** | Decompile seeds `500–529`, unseen test seeds `1000–1099`; same move, perfect games, closed-loop score and AST size; running every method into `results/CartPole-v1_legacy-reinforce/` | 5.0 |
| **Rounding & Simplification Experiments** | 3- and 4-digit coefficient rounding; neuron-by-neuron simplification down to one linear rule | 1.0 |
| **Weekly Meeting** | Weekly meeting with supervisors | 1.0 |
| **Brutalist Videos** | Project-update video (16:9 and 9:16): beat sheet, review and checks | 2.0 |
| **Total** | | **20.0** |
