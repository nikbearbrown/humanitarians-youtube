# Week 4 Progress Update: Noisy Interventions

**Backfilled** (written 12/05/2026)

- **Week:** Week 4, 11/26/2026 – 12/02/2026
- **Project:** Intervene to Debug (RL Environments), Causal Science vertical (Nenyax-AI team-work)
- **Project Manager:** Shilpa V.
- **Supervisor:** Dev S.
- **Hours:** 20
- **Brutalist progress video:** [Watch on Drive](https://drive.google.com/file/d/1VyhBxG_DMherrOESQTsumDEIsAxlJAZr/view?usp=sharing)

## What I worked on

- Noisy restarts: root restart succeeds with probability p (default 0.8), partial recovery, false improvement on non-root restarts with probability q (default 0.1); p=1, q=0 reproduces the old episodes exactly (golden-trace tests).
- Experimenter reads again after an unclear recovery; `run_demo.py` runs noise-free and noisy settings; project plan updated.
- 30 tests passing (21 earlier tests unchanged).
- 100 held-out episodes, noisy: experimenter 88% (11.9 time units), down from 100% (11.0); log-readers 54% / 59% unchanged. Misses: 10 failed root restarts, 2 accepted false improvements.

> Note: The work-log entry is dated 2026-12-02 (inside Week 4), but the commit and PR #40 merge are dated 2026-12-05. I've assigned the work to Week 4 by its work-log date and stated the commit date openly.

## Evidence

- [HOURS.md, Week 4](../HOURS.md#week-4--nov-26--dec-2-2026)
- [WORK_PROGRESS.md](https://github.com/Nenyax-AI/team-work/blob/main/projects/causal-science/intervene-to-debug/WORK_PROGRESS.md), entry 2026-12-02
- [PR #40](https://github.com/Nenyax-AI/team-work/pull/40), commit [0c5149a](https://github.com/Nenyax-AI/team-work/commit/0c5149a5cd85882ba638cf18483693e0e981909b)

## Files

- `beat_sheet.json`: Brutalist beat sheet (7 beats, about 102 s estimated, voice `am_onyx`, style preset `show-tell`)
- `SOURCES.md`: the source for each claim in the narration
- `FRICTIONAL.md`: retrospective Frictional entry (written 12/05/2026)

## Status

Rendered with Brutalist (Kokoro am_onyx); video linked above.
