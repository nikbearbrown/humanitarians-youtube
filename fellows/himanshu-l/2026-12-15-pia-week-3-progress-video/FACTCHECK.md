# FACTCHECK: Pipeline-Induced Alpha, Week 3.

Checked 15 Dec 2026 by Claude (Claude Code) against the project's own outputs; to be re-checked
by Himanshu L. during the full watch-through.

Status: all on-screen figures match `SOURCES.md`.

Judgement calls:
- "seven thousand three hundred tickers" rounds 7,353; "about nineteen hundred in 2012" rounds 1,915;
  "over four thousand this year" is 4,345 (2026 to 14 Dec); "about forty-four hundred firms" rounds 4,368.
- The universe size and start year are a **proposal**, said as such in the narration and the verdict card.
- "All five failed" refers to the mutation check run on 15 Dec, not to a CI run.
- "A pipeline that refreshes all of it weekly": the DAG is scheduled weekly but stays paused until
  Himanshu turns it on; its first end-to-end run was a manual trigger on 15 Dec (see `docs/RUNBOOK-week-3.md`).
