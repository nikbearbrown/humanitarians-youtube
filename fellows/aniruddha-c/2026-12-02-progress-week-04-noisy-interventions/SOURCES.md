# Sources for beat_sheet.json

Every narration claim traces to these sources. Team-work paths are under [`projects/causal-science/intervene-to-debug/`](https://github.com/Nenyax-AI/team-work/tree/main/projects/causal-science/intervene-to-debug); commit dates from `git log --date=short` on that folder.

| Beat | Claim | Source |
|---|---|---|
| B00 | Week 4 = Nov 26 – Dec 2, 2026 | Fellow-supplied dates; HOURS.md Week 4 |
| B01 | 20 hours; Week 3 restart was noise-free | Fellow-supplied hours; WORK_PROGRESS.md 2026-11-25 ("Restart is a noise-free test") |
| B02 | p=0.8, partial recovery, q=0.1, exact reproduction, 30 tests; log date Dec 2, commit Dec 5, PR #40 | WORK_PROGRESS.md 2026-12-02; git log 0c5149a (2026-12-05); merge 0d719f8 (#40) |
| B03 | Second read on unclear recovery | WORK_PROGRESS.md 2026-12-02, experimenter bullet |
| B04 | 88% / 11.9 vs 100% / 11.0; log-readers 54% / 59% | WORK_PROGRESS.md 2026-12-02 results table |
| B05 | 12 misses: 10 failed root restarts, 2 false improvements; next step budget study | WORK_PROGRESS.md 2026-12-02 finding and next step |
| BOUT | Title restate; handle @HumanitariansAI | Derived; handle per fellow |

## Visuals

Redesigned 2026-12-06: see SHOTLIST.md (per-beat visuals) and FACTCHECK.md (V-rows: every on-screen value and its source). Images are rebuilt by `make_visuals.py` into `pantry/` (local only).
