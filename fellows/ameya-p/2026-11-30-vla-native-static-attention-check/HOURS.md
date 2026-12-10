# Weekly Hours: Week 11 — Security & Exploitation in Physical AI: Native Static Attention Check for a Trained Attention-Magnet Patch

**Project:** Security & Exploitation in Physical AI (VLA Adversarial Robustness)  
**Report:** [Work Report](work_report.md)  
**Friction Log:** [Friction Log](FRICTIONAL.md)  
**Report Week:** Nov 30 to Dec 6, 2026  
**Total Hours:** 20.0 hrs

---

## Weekly Hours Breakdown

| Category | Activity / Task Description | Hours |
|---|---|---:|
| **Native Static Evaluator (`hypothesis_1/evaluate_attention_magnet_static.py`)** | Implementing matched native plain- and trained-patch coaster rendering, patch-face projection to the `16 x 16` token mask, `/act` and `/attention` queries, paired-frame persistence, SHA-256 recording, and action/attention comparison without simulator stepping | 6.0 |
| **Renderer Isolation & Reliability (`evaluate_isolated`, `evaluate_static`)** | Diagnosing the textured-environment stall after prior tasks; adding one worker process per task/state, worker-report integrity checks, deterministic renderer teardown, phase-level logs, and the `--no-isolate` debugging path | 4.0 |
| **Kaggle Training and Native Static Evaluation** | Running the trained `attention_magnet_run_001` patch through the isolated live `libero-object` protocol for task IDs `0`, `1`, and `2` at held-out init-state `4`, then reconciling the paired attention and action-discrepancy results | 5.5 |
| **Local Validation (`smoke_tests/patch_and_coaster_tests.py`)** | Running evaluator compilation and CLI checks plus the 9-test projection/coaster smoke suite; reviewing the static metric boundary against the saved result record | 2.0 |
| **Documentation & Work Logging (`README.md`, `WORK_PROGRESS.md`)** | Recording the native static condition, per-task metrics, metric limitation, next `> 0.80` milestone, and authoring this week's report, hours, and friction documents | 1.5 |
| **Meetings** | Weekly Humanitarians AI fellow meeting and coordination on the Kaggle/native-evaluation workflow | 1.0 |
| **Total** | | **20.0** |
