# FACTCHECK: Pipeline-Induced Alpha, Week 2.

Checked 9 Dec 2026 by Claude (Claude Code) against the project's own data; to be
re-checked by Himanshu L. during the full watch-through.

Every number spoken or shown was compared with the source listed below. Numbers
from the SEC table were re-queried on 9 Dec 2026, not copied from notes.

Status: all on-screen figures match their sources. Judgement calls are listed
under "Corrections and judgement calls" or "Note".

---

# Sources: Pipeline-Induced Alpha, Week 2

| On screen | Source |
|---|---|
| 1.43 GB archive, 42 batches of 500, 781 s of loading, 127,401,359 facts, 18,149 companies, 488,121 filings, dbt 17 pass / 1 warn | `docs/stack.md`, S7 row; load manifest of run `manual__2026-12-10T00:15` |
| Free-memory series, 500 MB floor, lowest 315 MB | `measurements/s7-20261209-180705.csv` (copied to `evidence/`), per-minute minimum of `windows_available_mb`; every other minute plotted plus the two lowest minutes |
| Yahoo vs Nasdaq 99th-percentile gaps, 20 stocks, 2016–2026 | `spikes/p1_prices.py` output (`evidence/prices.csv`); `docs/stack.md`, P1 row |
| Lehman, Enron, SVB absent from SEC's ticker list | `docs/stack.md`, CIK→ticker row |

Note: the memory dips below 500 MB in this sample happened three times
(326, 318 and 315 MB). The video says "a few times", not only during dbt.
