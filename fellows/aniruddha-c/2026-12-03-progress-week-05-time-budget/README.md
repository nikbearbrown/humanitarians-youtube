# Week 5 Progress Update: Time Budget (in progress)

- **Week:** Week 5, 12/03/2026 – 12/09/2026 (in progress, covers work through 12/05/2026)
- **Project:** Intervene to Debug (RL Environments), Causal Science vertical (Nenyax-AI team-work)
- **Project Manager:** Shilpa V.
- **Supervisor:** Dev S.
- **Hours:** 23
- **Brutalist progress video:** to be rendered

## What I worked on

- Dec 5: time budget (running out before declaring = failure).
- Experimenter v2: retries a failed restart once, confirms improvements with a second read, declares best remaining suspect when no test fits.
- Cut-offs tuned on training seeds only (30-setting grid; surface nearly flat, 73.2–73.6%; chosen 80 ms / 0.8).
- Accuracy-vs-budget sweep, noisy, 100 held-out episodes: v2 59% at budgets 6–8, 62% at 10–12 (within noise), 90% at 15, 92% at 20, 100% with no limit (14.92 time units); v1 0% at 6–8, 47% at 10–12, 81% at 15, 88% at 20 and no limit.
- 46 tests passing (30 earlier tests unchanged).
- Fellows reporting: set up my fellows folder, fixed privacy issues (surname and full names removed), installed Brutalist and wrote the Week 1–5 progress beat sheets.

> Note: Week in progress (ends 12/09/2026). This folder covers only work recorded through 12/05/2026.

## Evidence

- [HOURS.md, Week 5](../HOURS.md#week-5--dec-3--dec-9-2026-in-progress)
- [WORK_PROGRESS.md](https://github.com/Nenyax-AI/team-work/blob/main/projects/causal-science/intervene-to-debug/WORK_PROGRESS.md), entry 2026-12-05
- [PR #41](https://github.com/Nenyax-AI/team-work/pull/41), commit [e0f1a46](https://github.com/Nenyax-AI/team-work/commit/e0f1a462c582d502178080bf20753f95eabb3d78)
- [results/budget_sweep.csv](https://github.com/Nenyax-AI/team-work/blob/main/projects/causal-science/intervene-to-debug/results/budget_sweep.csv) · [results/tune_cutoffs.csv](https://github.com/Nenyax-AI/team-work/blob/main/projects/causal-science/intervene-to-debug/results/tune_cutoffs.csv) · [results/accuracy_vs_budget.png](https://github.com/Nenyax-AI/team-work/blob/main/projects/causal-science/intervene-to-debug/results/accuracy_vs_budget.png)

## Files

- `beat_sheet.json`: Brutalist beat sheet (7 beats, about 114 s estimated, voice `am_onyx`, style preset `show-tell`)
- `SOURCES.md`: the source for each claim in the narration
- `FRICTIONAL.md`: retrospective Frictional entry (written 12/05/2026)

## Status

Beat sheet ready to render with Brutalist. No audio or video has been generated yet.
