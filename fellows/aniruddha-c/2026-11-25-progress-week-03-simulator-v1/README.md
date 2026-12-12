# Week 3 Progress Update: Simulator v1

**Backfilled** (written 12/05/2026)

- **Week:** Week 3, 11/19/2026 – 11/25/2026
- **Project:** Intervene to Debug (RL Environments), Causal Science vertical (Nenyax-AI team-work)
- **Project Manager:** Shilpa V.
- **Supervisor:** Dev S.
- **Hours:** 26
- **Brutalist progress video:** [Watch on Drive](https://drive.google.com/file/d/1CEPvuncaRgHJ_LdhngY_7TlxHE4TGlKQ/view?usp=sharing)

## What I worked on

- Nov 19: proposed Intervene to Debug.
- Nov 21: project approved by Dhruv.
- Nov 22: project folder with README (problem, hypothesis, approach, end goal, plan) and dated work log, [PR #29](https://github.com/Nenyax-AI/team-work/pull/29), commit [489bc7b](https://github.com/Nenyax-AI/team-work/commit/489bc7bf3a87698b61a8426a00be1620cd2cc94d).
- Nov 23: simulator v1 (5 services, one hidden root cause per seeded episode, noisy metrics, CPU decoy, Gymnasium interface, 12 tests), [PR #30](https://github.com/Nenyax-AI/team-work/pull/30), commit [eb0c06c](https://github.com/Nenyax-AI/team-work/commit/eb0c06c3ee6b4beef51f8c32fbe115c43b4a0cc3). v1 baselines over 100 episodes: highest latency 100/100, highest CPU 45/100, so observation alone was enough.
- Nov 25: ambiguous observations, restart intervention (cost 3), held-out test seeds, experimenter baseline, 21 tests, [PR #33](https://github.com/Nenyax-AI/team-work/pull/33), commits [ca1c402](https://github.com/Nenyax-AI/team-work/commit/ca1c402ef69d974f3e3a8399acc5cc238713d6fc) and [ffe84f1](https://github.com/Nenyax-AI/team-work/commit/ffe84f1a73769ac696f52f148b570fc90df5b76e). On 100 held-out episodes: log-readers 54% and 59% (5.0 time units), experimenter 100% (11.0), an upper bound because restarts were noise-free.

## Evidence

- [HOURS.md, Week 3](../HOURS.md#week-3--nov-19--nov-25-2026)
- [WORK_PROGRESS.md](https://github.com/Nenyax-AI/team-work/blob/main/projects/causal-science/intervene-to-debug/WORK_PROGRESS.md), entries 2026-11-21, 2026-11-22, 2026-11-23, 2026-11-25
- [PR #29](https://github.com/Nenyax-AI/team-work/pull/29)
- [PR #30](https://github.com/Nenyax-AI/team-work/pull/30)
- [PR #33](https://github.com/Nenyax-AI/team-work/pull/33)

## Files

- `beat_sheet.json`: Brutalist beat sheet (8 beats, about 131 s estimated, voice `am_onyx`, style preset `show-tell`)
- `SOURCES.md`: the source for each claim in the narration
- `FRICTIONAL.md`: retrospective Frictional entry (written 12/05/2026)

## Status

Rendered with Brutalist (Kokoro am_onyx); video linked above.
