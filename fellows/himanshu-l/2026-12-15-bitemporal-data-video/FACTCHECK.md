# FACTCHECK: Two Clocks: Bitemporal Data, Explained.

Checked 15 Dec 2026 by Claude (Claude Code) against the project's own data; to be
re-checked by Himanshu L. during the full watch-through.

Every number spoken or shown was compared with the source listed below. Numbers
from the silver table were queried on 15 Dec 2026 after the dbt build, not copied from notes.

Status: all on-screen figures match their sources.

Corrections and judgement calls:
- Spoken "three point eight million" and "more than fifteen thousand companies" round 3,775,886 and 15,621.
- "Almost four million versions changed a number" (verdict narration) rounds 3.78 M.
- The 24 Jan 2010 row is derived from the same three rows, not from a separate test; the golden test
  checks 26 Oct 2009, 1 Dec 2009, 1 Feb 2010 and 3 Jan 2011.
- `filed` is a date: on 25 Jan 2010 itself the rule shows the 10-K/A; when it was tradable that day
  depends on the acceptance time, which the Week 4 as-of layer handles. The video avoids that day.

---

# Sources: Two Clocks, Bitemporal Data, Explained

Every number comes from the project's own data, queried on 15 Dec 2026.

| On screen | Value | Source |
| --- | --- | --- |
| Apple FY2008 period | 30 Sep 2007 to 27 Sep 2008 | `raw_facts` / `silver_fact_versions`, cik 320193, tag NetIncomeLoss, `start`/`end` |
| Three versions, dates, values | 10-K 2009-10-27 $4.834 B; 10-K/A 2010-01-25 $6.119 B; 10-K 2010-10-27 $6.119 B | same rows; accessions 0001193125-09-214859, -10-012091, -10-238044. Checked by dbt golden tests 1-3 and 5 |
| known from / known to | 2009-10-27 to 2010-01-25; 2010-01-25 to 2010-10-27; 2010-10-27 to (latest) | `silver_fact_versions.known_from`, `known_to`; golden tests 1-3 |
| Visible on 2009-10-26 / 2010-01-24 / 2010-02-01 | none / $4.834 B / $6.119 B | the `versions_visible_on(d)` rule; golden test 4 checks 2009-10-26, 2009-12-01, 2010-02-01 and 2011-01-03. 24 Jan 2010 follows from the same rows (the 10-K/A is not filed until 25 Jan) |
| 127.4 M versions | 127,401,359 | `count(*)` on `silver_fact_versions` (equals raw rows; test `silver_version_chain`) |
| 70.3 M distinct numbers | 70,283,352 | versions with `version_no = 1` (one per period) |
| 3.78 M changed a number | 3,775,886 | `is_revision` (a later version whose value differs from the one before) |
| at 15,621 companies | 15,621 | distinct `cik` with at least one revision |

Concept: "valid time" and "transaction time" are the standard names in temporal databases
(Snodgrass, *Developing Time-Oriented Database Applications in SQL*, 1999).
