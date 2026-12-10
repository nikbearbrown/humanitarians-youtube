# FACTCHECK: Pipeline-Induced Alpha, Week 1.

Checked 9 Dec 2026 by Claude (Claude Code) against the project's own data; to be
re-checked by Himanshu L. during the full watch-through.

Every number spoken or shown was compared with the source listed below. Numbers
from the SEC table were re-queried on 9 Dec 2026, not copied from notes.

Status: all on-screen figures match their sources. Judgement calls are listed
under "Corrections and judgement calls" or "Note".

---

# Sources: Pipeline-Induced Alpha, Week 1

| On screen | Source |
|---|---|
| 14-week plan, phases and week ranges | `docs/timeline.md` (project repo) |
| Scope change on 3 Dec 2026 | project README and commit 05d3188 |
| Idle memory: scheduler 413 MB, API server 272 MB, DAG processor 196 MB, Postgres 48 MB | `docs/stack.md`, S1 row (2 Dec 2026) |
| companyfacts.zip 1,430,015,819 bytes; first download dropped at 710 MB | `docs/stack.md`, SEC download row (6 Dec 2026) |
| Resume code (Range header, 8 attempts, CRC check) | `spikes/sec_spike.py`, `download()` — lines shown are excerpts of the real code |
| Apple FY2008 $4.834 B → $6.119 B | `docs/stack.md`, V2 row; re-queried 9 Dec 2026 |

Excerpted code lines are trimmed for the screen (the dictionary in the second
line drops the `Accept-Encoding` key); the logic shown is unchanged.
