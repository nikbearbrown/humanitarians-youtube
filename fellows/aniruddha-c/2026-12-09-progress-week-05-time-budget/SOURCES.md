# Sources for beat_sheet.json

Every narration claim traces to these sources. Team-work paths are under [`projects/causal-science/intervene-to-debug/`](https://github.com/Nenyax-AI/team-work/tree/main/projects/causal-science/intervene-to-debug); commit dates from `git log --date=short` on that folder.

| Beat | Claim                                                                                                       | Source                                                                                                                                        |
| ---- | ----------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------- |
| B00  | Week 5 = Dec 3 – Dec 9, 2026                                                                   | Fellow-supplied dates; HOURS.md Week 5                                                                                                        |
| B01  | 23 hours; time budget, out of time = failure                                                                | Fellow-supplied hours; WORK\_PROGRESS.md 2026-12-05 "Time budget"                                                                             |
| B02  | Experimenter v2 rules                                                                                       | WORK\_PROGRESS.md 2026-12-05 "Experimenter v2"                                                                                                |
| B03  | Training seeds only; 30 settings; 73.2%–73.6%                                                               | results/tune\_cutoffs.csv (30 rows, mean\_acc 0.732–0.736); WORK\_PROGRESS.md 2026-12-05 "Cut-offs"; team-work README "Experimenter cut-offs" |
| B04  | v2 59% below 10, 62% at 10–12, 90% at 15, 100% no limit, \~15 time units (14.92); within-noise caveat       | results/budget\_sweep.csv rows Experimenter v2 / Log-reader (highest latency); WORK\_PROGRESS.md 2026-12-05 caveats                           |
| B05  | v1 worse than log-readers below 15 (0% at 6–8, 47% at 10–12 vs 59%); 46 tests; PR #41; next step LLM agents | results/budget\_sweep.csv rows Experimenter v1; WORK\_PROGRESS.md 2026-12-05; git log e0f1a46 (2026-12-05); merge 69acdd8 (#41)               |
| BOUT | Title restate; handle [HumanitariansAI](mention:HumanitariansAI)                                            | Derived; handle per fellow                                                                                                                    |

## Visuals

Redesigned 2026-12-06: B01–B02 are Manim diagrams (`scenes.py`); B03–B05 are plotted by `make_visuals.py` from team-work `results/budget_sweep.csv`, `results/tune_cutoffs.csv` and a recorded pytest run. Images are written to `pantry/` (local only). See SHOTLIST.md for the per-beat list.
