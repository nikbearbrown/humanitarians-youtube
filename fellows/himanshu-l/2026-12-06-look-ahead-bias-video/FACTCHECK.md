# FACTCHECK: Look-Ahead Bias, Explained.

Checked 9 Dec 2026 by Claude (Claude Code) against the project's own data; to be
re-checked by Himanshu L. during the full watch-through.

Every number spoken or shown was compared with the source listed below. Numbers
from the SEC table were re-queried on 9 Dec 2026, not copied from notes.

Status: all on-screen figures match their sources. Judgement calls are listed
under "Corrections and judgement calls" or "Note".

---

# Sources: Look-Ahead Bias, Explained

All figures come from the Pipeline-Induced Alpha project's own SEC data
(Nenyax-AI/team-work, branch `pipeline-induced-alpha`), loaded from SEC's
companyfacts archive (snapshot 5 Dec 2026).

| On screen | Source | How it was checked |
|---|---|---|
| Apple (CIK 320193) FY2008 net income $4.834 B, 10-K filed 2009-10-27 | Delta table `raw_facts`, tag `NetIncomeLoss`, end 2008-09-27, accn 0001193125-09-214859 | DuckDB query run 9 Dec 2026 (B03 shows it) |
| Restated to $6.119 B, 10-K/A filed 2010-01-25 | same, accn 0001193125-10-012091 | same query |
| Repeated at $6.119 B, 10-K filed 2010-10-27 | same, accn 0001193125-10-238044 | same query |
| "latest value only" returns $6.119 B; "as of 1 Dec 2009" returns $4.834 B | the two queries in B06 | run 9 Dec 2026 against the same table |

## Corrections and judgement calls (DOUBLE-CHECK LAW)

- The $4.834 B figure is shown as filed in the 10-K of 27 Oct 2009, the first
  XBRL filing in SEC's data that reports FY2008. Apple's original FY2008 10-K
  (Nov 2008) predates XBRL, so it is not in this dataset. The video says "a filing
  from October 2009", not "the original filing".
- "Survivors only" and "same-bar prices" (B04) are named as general backtesting
  risks; no figures are claimed for them. Lehman and Enron are confirmed absent
  from SEC's current ticker list (docs/stack.md, CIK→ticker row).
