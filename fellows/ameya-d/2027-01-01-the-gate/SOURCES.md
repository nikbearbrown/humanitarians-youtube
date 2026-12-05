# SOURCES — The Gate That Caught My Bug (Donor-Assistant Ep. 10)

Primary (repo: donor-assistant):
- DECISIONS.md — D42 (tests and the regression gate: suite counts, 5 thresholds, first-run BLOCK at groundedness 0.0, second-run PASS figures).
- PANEL_NOTES.md — line 18 (Gate: "It blocked my own bug: groundedness 0.0 from a missing field").
- evals/gate.py — the gate implementation (frozen sample through the served path).
- evals/gate_sample.json — the frozen 20 golden + 8 trick sample.
- deploy/ , RUNBOOK.md — deploy.sh runs unit tests + the gate before building.

External:
- None. All figures are repo-measured.

No external numbers introduced. No "trained model" claim.
