# Frictional log - 2026-12-25

**AI Debt Tracker, week 11 · extension week 1 · Finding why the agent misses debt outside AI companies**

A frictional log is not a status report. It records where the work pushed back, what I did
about it, and what I still do not know. Every number here can be traced to `docs/gen_dev.md`,
`docs/notes/2026-Q3.md`, `docs/worklog.md`, `manifests/week11_gate.json` or `logs/RUN_LOG.md`
in the project.

---

## What I was working on

Last week finished the design's ten-week plan. Two things were left: the quarterly written note
the plan promised, and the gap outside AI (the tracker trails copying last quarter forward by about
16 points on the 75 other companies). This week:
- finish the quarterly note;
- check the daily job after its first week on its own;
- decide whether to extend the project, and plan the extension;
- build practice data for the other 75 companies, run the tracker on it and sort every miss by cause.

As in other weeks, I set the week's plan and checks, and delegated parts of the work to Claude
Code. I reviewed everything it did, made the decisions below and cleared the gate.

## What I tried, and what I expected

I expected to start on the fixes for the companies outside AI straight away, using the practice
data already on disk. I also expected the daily job to have run every morning without trouble.

## Where it resisted, and what I did next

**There was no practice data for the other companies.** The practice (dev) split holds only the
25 AI companies; the other 75 were in the final test only, by design since week 1. Fixing them by
looking at the test would make the next test result meaningless. So I had a new practice set
built from the same earlier quarters (September 2024 to June 2025): 300 cases from 75 companies.
No test quarter is used.

**The daily job failed on its first two days.** On 19 and 20 December another copy of Ollama was
already running on the machine without the project's model, and the job stopped before doing
anything. From 21 December it ran every morning. The job now starts the project's own Ollama on a
second port when that happens, and still stops only what it started. It was tested with a
stand-in that had no model.

**One week was not enough for real progress.** Measuring the tracker on the new practice data and
fixing it, then testing the fixes once, takes more than a week. I extended the project by six weeks
(to 31 January 2027), so this week does the measuring, next week the fixing, and later weeks the
one-time test and new features.

**The first sorting of the misses was wrong.** It put 579 of 621 misses under "nothing read from
the debt table". Checking one company (Mastercard) showed the tracker had read the rows; the sorting
code looked for them in a saved record that keeps only tables and totals. After the fix the picture
changed completely: most misses are rows read but filed as the wrong kind. The bug and the fix are
in the run log.

**Hertz could not be scored.** Hertz's car-financing notes are listed as bonds in all 4 practice
quarters. But the answer key does not list Hertz's bonds one by one in these quarters, so the
effect on the score cannot be measured here, only counted.

## What Claude contributed, and what I did with it

Claude Code wrote the code and ran the jobs to my plan:
- the quarterly note script and its check (`scripts/quarterly_note.py`), with 4 tests (218 pass);
- the daily-job fix (`scripts/live_daily.ps1`);
- the practice set, the run and the grading (`scripts/run_week11.py`);
- the design, worklog, gate and log drafts;
- the figures and the script for this video.

Which filings matter, which table rows are instruments, and what each filing announces are
`qwen3:4b`'s judgments, flagged in every record. The grades and the sorting are code.

What I did with it:

- **I set the week's plan and its checks**, and delegated parts of the work to Claude Code. I
  reviewed everything it did.
- **I reviewed the quarterly note** (2026-12-25) and found it clear.
- **I approved the six-week extension** and its week-by-week plan (2026-12-25).
- **I reviewed `docs/gen_dev.md`** (2026-12-25) and found it good.
- **I chose next week's fixes:** keep bond rows as bonds; leave out securitisation notes wherever
  the starting record is read; then the remaining starting-record misses.
- **I cleared the gate** (2026-12-25).

## What I understand now, and what I still do not

**Understood.** The gap outside AI is mostly not the model failing to find the debt. It is the
step after: rows that clearly name a bond ("5.25% due September 15, 2024") are filed as "other" or
"offering" and never counted. That points to a fix in code, which can be checked on the practice
data before the test is touched again. Also: sorting failures is itself code that can be wrong,
and a surprising result is worth checking against one real case before acting on it.

**What I still do not know.**

- **How much the fixes will close the gap.** The 240 rows that name a bond were found by a text
  pattern; some may not be real misses.
- **What the other 214 misses are**, where the tracker read bonds but not these ones.
- **Whether leaving out Hertz's notes helps the score**, since it cannot be measured on the practice
  data.
- **Whether the daily records are right.** Their first grades come with the year-end reports,
  February to April 2027.
