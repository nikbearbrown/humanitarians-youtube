# Weekly Hours: Week 11 — Policy Decompilation: Rigorous Evaluation, Baselines and an Interactive Explorer

**Project:** RL_Environment — Policy Decompilation for Optimus  
**Report:** [Work Report](work_report.md)  
**Friction Log:** [Friction Log](FRICTIONAL.md)  
**Report Week:** Nov 30 to Dec 6, 2026  
**Total Hours:** 20 hrs

---

## Weekly Hours Breakdown

| Category | Activity / Task Description | Hours |
|---|---|---:|
| **Evaluation Protocol & Intervals (`src/evaluate.py`, `benchmark.py`)** | Separate seeds for decompiling (`500–529`), testing (`1000–1099`), training evaluation (`2000–2019`) and a held-out final test used once (`3000–3099`); 95% intervals (episode bootstrap, Wilson); git commit and library versions recorded with every result | 3.0 |
| **Training & Benchmarking 6 New Agents** | Two more independent agents per environment (`models/*_s1.pt`, `*_s2.pt`), 9 in total; benchmarking all into `results/<env>/seed<k>/` | 3.0 |
| **Baselines & Disagreement Analysis (`src/baselines.py`, `analyze.py`, `src/disagreement.py`)** | One-line hand rules written before any result, plus a random policy; classifying every mismatch as float32 tie, rare state, close call, switch moment or other | 4.0 |
| **Float32 Tie Investigation** | Tracing MountainCar certified misses (agents 1 and 2) to exactly equal float32 outputs; adding the float-tie category | 2.0 |
| **Explorer App & Demo Page (`app/`, `slides.html`)** | Side-by-side network and program play, mismatch timeline, results and chart, live rounding and code editing checked against the real network; published interactive demo page | 4.0 |
| **Weekly Meetings** | Weekly meetings with supervisors | 1.0 |
| **Results Summary, README & Tests** | `results/SUMMARY.md`, project README, test suite (79 passing) | 3.0 |
| **Total** | | **20.0** |
