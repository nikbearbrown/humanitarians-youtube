# Frictional log: Week 5 progress update (time budget)

## 12/05/2026, retrospective entry, written 12/05/2026 about Week 5 (12/03/2026–12/09/2026, in progress, covering work through 12/05/2026)

> Retrospective entry: written on 12/05/2026, not during the week. Cross-checked against HOURS.md, the renewal report and the team-work records.

**What I tried and expected.** I added a time budget, built Experimenter v2 (retry a failed restart, confirm any improvement, fall back to the best remaining suspect when time runs out) and ran an accuracy-vs-budget sweep. 46 tests pass (PR #41). I expected v2 to beat the log-readers once the budget allowed at least one test.

**Where it resisted, and what I did next.** Three practical problems. First, the sweep scripts failed with "No module named 'baselines'" when run directly, so I had them fixed before committing. Second, my first commit ran from the wrong folder and pushed an empty branch; I caught it and redid the commit. Third, I had to pull and merge a WORK_PROGRESS.md edit I had made on GitHub (the "Merge main into week5" commit). On the results, I insisted on stating the findings honestly: the tuned cut-offs barely matter (73.2–73.6% across 30 settings), v2's gains come from its strategy, and at budgets 10–12 its lead over the best log-reader (62% vs 59%) is within noise on 100 episodes.

**What Claude or another person contributed, and what I accepted, changed or rejected.**
- *During the week:* I designed the budget rules and v2's strategy and wrote the specs. Claude drafted the code, scripts and tests from them. I reviewed every change, ran the tests and the sweep, decided how to report the results, and committed and opened the PR.
- *Fellows reporting:* I also set up my fellows folder, fixed privacy issues, installed Brutalist and wrote these beat sheets with Claude's drafting help.
- *This folder (written 12/05/2026):* Claude drafted the README, beat sheet, SOURCES.md and this entry from my records. I reviewed them, corrected names, roles and hours, removed an unsupported claim, cut a repeated line, and approved the final text.

**Evidence.** [PR #41](https://github.com/Nenyax-AI/team-work/pull/41); [WORK_PROGRESS.md](https://github.com/Nenyax-AI/team-work/blob/main/projects/causal-science/intervene-to-debug/WORK_PROGRESS.md), entry 2026-12-05; results/budget_sweep.csv, results/tune_cutoffs.csv.

**What is now understood or still open.** Understood: experimenting pays off only once the budget covers reading all 5 services plus at least one restart-and-read test. Next, in Week 6: an LLM agent with observe and intervene tools, tested at the same budgets.
