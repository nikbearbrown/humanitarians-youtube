# Frictional log - 2026-12-18

**AI Debt Tracker, week 10 · v2 live · Running the agent on new reports and preparing the launch**

A frictional log is not a status report. It records where the work pushed back, what I did
about it, and what I still do not know. Every number here can be traced to `docs/live.md`,
`docs/demo.md`, `docs/findings.md`, `docs/worklog.md`, `manifests/week10_gate.json` or
`logs/RUN_LOG.md` in the project.

---

## What I was working on

Week 10 is the last week of the design's plan: live mode and the launch. The plan:
- run version 2, exactly as frozen last week, on company reports that appeared after the freeze,
  and grade it automatically when the official numbers arrive;
- make a demo that someone else can run from the README;
- freeze the signal contract (the output format other agents read) as version 1.0;
- write the launch documents: proposal, system and data architecture, findings, demo.

As in other weeks, I set the week's plan and checks from the design, and delegated parts of the
work to Claude Code. I reviewed everything it did, made the decisions below and cleared the gate.

## What I tried, and what I expected

The design's check for the week asks for "the first live episode graded automatically". I expected
to run the tracker on new filings and have a grade by the end of the week. I also expected the
live numbers to look like last week's test: ahead or level on the AI companies, behind on the rest.

## Where it resisted, and what I did next

**A truly live grade cannot exist yet.** A record the tracker makes today predicts the quarter
ending 31 December. Its official report arrives in February at the earliest, and the SEC's notes
data that grades it a month later. So a grade by Friday could only come from reports already
filed. The week ran two things instead:
- a **replay** of the September 2026 quarter: 99 companies, each run with the cut-off at the moment
  its report was filed. Nobody had looked at these reports, but they existed before the run;
- a **daily run** as of today, whose 25 records wait for their reports.

I decided the replay counts as the first live episodes graded automatically (option A), on the
condition that it is recorded as a replay everywhere it is reported. The first grade of a record
made before its report existed is carried forward to the daily runs.

**The first daily run started from nothing.** Its first start did not reuse the saved model
decisions from the replay, so it was rereading filings the replay had already read. It was stopped
after a few minutes, before any company had finished, changed to copy those decisions in, and
restarted. It then ran all 25 companies in 19 minutes. The stop and restart is logged.

**The baselines are still ahead overall.** On the 91 graded companies the tracker found 81.4% of
bonds; copying last quarter forward found 95.7% and the text pattern reader 98.9%. On the AI
companies it is ahead of copying forward (99.0% against 89.7%), but that rests on only 9 quarters
graded bond by bond, and the interval touches zero. The pattern reader is level with it there.
Nothing was tuned on these reports: version 2 refuses to run if any of its 53 frozen files has
changed.

**The demo had to prove it runs for someone else.** A demo written from my own saved records
only shows it ran once on my machine. So `demo.py --fresh` starts from an empty data folder,
downloads what it needs and runs the episode from scratch. It took 121 seconds and wrote the same
transcript. I decided that run meets the demo check (option A).

**Contract 1.0.** Freezing the format means other agents can depend on it. I decided to freeze it
exactly as drafted in week 7, with only the version changed, since every live record already
passes the draft's rules. All 99 replay records and all 25 daily records are valid.

**Keeping it running.** The daily job needed to run without me. It is scheduled for 9:00 every
morning: it brings in any new notes data, runs only the companies whose filings changed, and
grades any record whose report has arrived. It starts the local model only if it is not already
running and stops only what it started. I tested it by hand and once through the scheduler; both
carried all 25 companies over, because nothing new had been filed.

## What Claude contributed, and what I did with it

Claude Code wrote the code and ran the jobs to my plan:
- live mode (`scripts/live.py`) and its grading (`scripts/live_report.py`), and 3 tests (214 pass);
- the replay, the daily runs and the scheduled job;
- the demo script and the fresh run;
- contract 1.0's schema;
- the launch documents, the design document, worklog, gate and log drafts;
- the figures and the script for this video.

Which filings matter, which table rows are instruments, and what each filing announces are
`qwen3:4b`'s judgments, flagged in every record. The grades are code.

What I did with it:

- **I set the week's plan and its check** from the design, and delegated parts of the work to
  Claude Code. I reviewed everything it did.
- **I reviewed `docs/live.md`, `docs/findings.md` and `docs/demo.md`** (2026-12-18) and found them
  good.
- **I made the week's decisions:**
  - freeze contract 1.0 as proposed;
  - the September replay counts as the first live episodes, recorded as a replay (option A);
  - the fresh run from an empty folder meets the demo check (option A).
- **I cleared the gate** (2026-12-18) and **had the daily job scheduled** (2026-12-18).

## What I understand now, and what I still do not

**Understood.** "Live" has two meanings, and only one of them can be measured this week. A
replay on reports nobody had seen shows the result did not depend on the test data; only a record
made before its report existed shows the tracker can see ahead. Writing that difference down in
every place the number appears matters more than the number. The result also held: one quarter
later, on new companies' reports, the tracker tells the same story as the test.

**What I still do not know.**

- **Whether the daily records are right.** The first grades come with the year-end reports,
  February to April 2027.
- **Why the companies outside AI are still 16 points behind.** The weak step is unchanged: bonds
  in the starting report that never reach the opening record.
- **How wide the AI result really is.** 9 quarters graded bond by bond is too few to separate the
  tracker from copying forward with confidence.
- **Whether the pattern reader is a fair comparison.** It reads the filings the tracker chose to
  keep, so it shares the tracker's first step.
