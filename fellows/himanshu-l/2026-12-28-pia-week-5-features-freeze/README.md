# Week 5: features built, rules written, data frozen

**Report by Himanshu L. · dated 28 December 2026 · for Week 5, 28 Dec 2026 – 3 Jan 2027**

- **Project:** Pipeline-Induced Alpha ([project folder](https://github.com/Nenyax-AI/team-work/tree/pipeline-induced-alpha/projects/data-and-knowledge/pipeline-induced-alpha) · [tracking issue #48](https://github.com/Nenyax-AI/team-work/issues/48))
- **Project manager:** [Dev S.](../../project-managers/README.md#program-roster)
- **Role:** Fellow, Data & Knowledge · **GitHub:** [@Himanshu-Laddhad](https://github.com/Himanshu-Laddhad)
- **Presentation:** [slides.html](../2026-12-31-weekly-presentation/slides.html), Weeks 4 and 5 together
- **Brutalist videos:** [The Split Trap](../2026-12-28-split-trap-video/) and [Week 5 progress](../2026-12-28-pia-week-5-progress-video/) (made 28 Dec 2026)
- **Previous week:** [Week 4](../2026-12-28-pia-week-4-point-in-time/README.md)
- **Frictional log:** [FRICTIONAL.md](FRICTIONAL.md)
- **Dating:** written on 28 Dec 2026, the first day of the week, when all four tasks were finished. Later work will be added in an appended update.

## Summary of the week

All four Week 5 tasks are done.

1. **Features.** 20 per stock and day: 14 from filings (profitability, growth, debt, value) and 6 from prices.
   Each is ranked every day among the stocks that may be traded.
2. **Written rules.** Trading costs, the train, validation and test periods, and the pass marks are fixed in
   `docs/spec.md` before any agent is trained. Agents train on 2012–2019, are tuned on 2020–2021 and are tested
   once on January 2022 to October 2026.
3. **Frozen data.** `manifest.json` stores a fingerprint of every input, the code version and the software
   versions. The price loader refuses to run while the data is frozen.
4. **Arrays.** 3,728 trading days × 4,366 firms × 20 features. A second full build gave **7 of 7 identical files**.

**Stock splits.** Yahoo rewrites old prices after a split, but filed share counts stay as printed. NVIDIA in
June 2020 came out at $5.8 billion instead of $233.6 billion. 13% of tradable stock-days have a later split, so
every split after the share count is now undone (2,591 splits in the history).

**Limits.** Prices exist only for firms listed today (survivorship). Firms that report shares by class, such as
Visa and Berkshire Hathaway, have no market value. Research spending is available for 40% of tradable stock-days.

## Links to the work

Pushed on 28 Dec 2026. The project repository is private to the Nenyax-AI organization.

| What | Where to see it |
|---|---|
| Feature rules | [pipeline/features.py](https://github.com/Nenyax-AI/team-work/blob/pipeline-induced-alpha/projects/data-and-knowledge/pipeline-induced-alpha/pipeline/features.py) |
| Written rules | [docs/spec.md](https://github.com/Nenyax-AI/team-work/blob/pipeline-induced-alpha/projects/data-and-knowledge/pipeline-induced-alpha/docs/spec.md) |
| Freeze and fingerprints | [pipeline/freeze.py](https://github.com/Nenyax-AI/team-work/blob/pipeline-induced-alpha/projects/data-and-knowledge/pipeline-induced-alpha/pipeline/freeze.py) · [manifest.json](https://github.com/Nenyax-AI/team-work/blob/pipeline-induced-alpha/projects/data-and-knowledge/pipeline-induced-alpha/manifest.json) |
| Array build | [pipeline/arrays.py](https://github.com/Nenyax-AI/team-work/blob/pipeline-induced-alpha/projects/data-and-knowledge/pipeline-induced-alpha/pipeline/arrays.py) · [dags/build_arrays.py](https://github.com/Nenyax-AI/team-work/blob/pipeline-induced-alpha/projects/data-and-knowledge/pipeline-induced-alpha/dags/build_arrays.py) |
| Split history | [pipeline/splits.py](https://github.com/Nenyax-AI/team-work/blob/pipeline-induced-alpha/projects/data-and-knowledge/pipeline-induced-alpha/pipeline/splits.py) |
| Commands and results | [docs/RUNBOOK-weeks-4-5.md](https://github.com/Nenyax-AI/team-work/blob/pipeline-induced-alpha/projects/data-and-knowledge/pipeline-induced-alpha/docs/RUNBOOK-weeks-4-5.md) · [docs/stack.md](https://github.com/Nenyax-AI/team-work/blob/pipeline-induced-alpha/projects/data-and-knowledge/pipeline-induced-alpha/docs/stack.md) |
| Progress dashboard, Weeks 1–5 | [claude.ai artifact](https://claude.ai/artifact/NCYSjwPWPPaVMbKJ8Ru8jk) |
| Written progress report, Weeks 1–5 | [claude.ai artifact](https://claude.ai/artifact/6w8nruoyDUFtLfCKrRvp6T) |
| Hours | [HOURS.md](../HOURS.md) |

## Evidence for each claim

| Claim | What backs it | Evidence class |
|---|---|---|
| Features are computed as written | six features rebuilt with separate SQL on 6 random days: identical | Recorded in docs/stack.md |
| Dates line up | average stock return against the market, training years: 0.94 same day, 0.00 one day either side | Recorded in docs/stack.md |
| The build repeats exactly | 7 of 7 file fingerprints match manifest.json | Committed and checkable with the data |
| Python tests pass | 33 passed on my machine, 28 Dec 2026 | Local run; the GitHub result for this push has not been checked |

## Who did what

Claude (Claude Code) wrote this week's code at my request and ran every build and check listed above.
I set the plan and the definitions of done, and I have reviewed the code.

## Hours

Week 5 hours will be added to [HOURS.md](../HOURS.md) by me.
