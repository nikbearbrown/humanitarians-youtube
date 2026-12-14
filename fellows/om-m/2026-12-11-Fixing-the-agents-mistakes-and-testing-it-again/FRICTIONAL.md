# Frictional log - 2026-12-11

**AI Debt Tracker, week 9 · v2 · Fixing the agent's mistakes and testing it again**

A frictional log is not a status report. It records where the work pushed back, what I did
about it, and what I still do not know. Every number here can be traced to `docs/v2_dev.md`,
`docs/v2_test.md`, `docs/worklog.md`, `DESIGN.md` (P68–P75), `manifests/v2_freeze.json`,
`manifests/week9_gate.json` or `logs/RUN_LOG.md` in the project.

---

## What I was working on

Week 9 is the design's "error analysis and one improvement round" week. Last week version 1 lost
to the simplest baseline on the 400 held-back test quarters: 73.8% of bonds found against 91.6% for
copying last quarter forward. The plan:
- sort every remaining failure by cause;
- fix the top causes, using the 95 development quarters only;
- freeze the result as version 2 and run the test split once more;
- record both versions' results side by side;
- build the read-only `debt_signals` server, which answers four questions with bounded output.

As in other weeks, I set the week's plan and checks from the design, and delegated parts of the
work to Claude Code. I reviewed everything it did, made the decisions below and cleared the gate.

## What I tried, and what I expected

Last week's diagnosis pointed at one cause: bonds read without their due year (P69). I expected
fixing the due years to recover most of the loss, with three smaller fixes alongside:
- totals taken from the wrong balance-sheet lines (P70);
- repayments taken past what was owed (P68);
- header dates written as numbers (P72, found while fixing P69).

## Where it resisted, and what I did next

**The planned fixes did not move the grade on practice data.** With P68, P69, P70 and P72 in,
recall on the 95 development quarters was the same as version 1's, 85.8%. The fixes changed records
the grader does not reach: IBM is graded on totals only, and its totals moved closer but not within
2%. So the plan's main fix was not where the practice data's misses were.

**Sorting the failures by cause found the real one.** 70 of the 83 missed bonds were at three
companies (Oracle, Intel, Cipher Mining) whose quarterly reports do not list bonds one by one; only
the annual report does. Version 1 never looked back to it. I decided to fix it now (P73) rather
than leave it for later. With it, practice recall rose to 96.2%, ahead of copying forward
(+5.3 points, +3.0 to +7.9).

**The first versions of that fix went wrong twice.** First, it subtracted Dell's and Oracle's
2024 bonds from a total that already left them out; fixed. Then I checked Meta's result
against its 2023 annual report. The notes were the report's own list, but in one quarter they sat
beside the offerings that already contain them: $18.5 bn counted twice. I decided the look-back
should not apply when the latest report already lists offerings, and the practice data was re-run.

**A lone year in a bond's name.** Last week I noticed Mastercard's labels ("2024 USD Notes") give
a series year, not a due date. Reading the year from labels would have turned those into wrong due
years, so I decided to leave a lone year unread. Only a stated due date or a maturity column is read.

**On unseen data the gain held, but smaller.** I tagged version 1 and committed the week's work,
then approved the freeze and one test run. 400 of 400 quarters, 0 crashes, 30.6 minutes. Recall was
79.1% against 73.8% (+5.3 points, +2.3 to +9.0). On the 25 AI companies it is now level with
copying forward; on the 75 others it is still 16.3 points behind. Practice data promised more
(+10.5) than the test gave, which is what practice data does.

**Precision fell, and the cause was a question of scope.** Precision dropped 2.0 points, mostly at
Hertz. Its annual report lists its car-fleet financing notes next to its corporate bonds, and the
look-back took them all: 59 extra bonds. They are real debt. The answer key leaves securitisation
series out by design, from week 1. I decided they are out of scope for the tracker too. The fix is
logged as P75 for the next version; version 2's result stands as it ran.

## What Claude contributed, and what I did with it

Claude Code wrote the code and ran the jobs to my plan:
- the five fixes and their tests (211 pass);
- the failure classification by code;
- the practice runs and the single test run;
- the scoring of both against version 1 and the baselines;
- the `debt_signals` server;
- the design document, worklog, gate and log drafts;
- the figures and the script for this video.

Which filings matter, which table rows are instruments, and what each filing announces are
`qwen3:4b`'s judgments, flagged in every record. The grades and the failure classes are code.

What I did with it:

- **I set the week's plan and its check** from the design, and delegated parts of the work to
  Claude Code. I reviewed everything it did.
- **I reviewed the code changes and the practice-data report** (2026-12-10) and found them good.
- **I made the week's decisions:**
  - leave a lone year in a label unread;
  - fix P73 now;
  - no look-back when the latest report lists offerings, after checking Meta's annual report;
  - Hertz's car-fleet notes out of scope (P75).
- **I tagged version 1, committed the work, and approved the freeze and the single test run**
  (2026-12-10). Nothing was fixed on test data, and it ran once.
- **I reviewed the test report** (2026-12-11), and **cleared the gate** (2026-12-11).

## What I understand now, and what I still do not

**Understood.** The diagnosis from last week was right about where the loss was (the starting
record), but the fix that mattered was not the one I planned. Sorting every failure by code before
fixing anything showed the cause the plan had missed. And a fix that takes more of a company's debt
table also takes what the answer key never counted. Scope has to be decided by a person, not
inferred from what the code can read.

**What I still do not know.**

- **Why the 75 other companies are still 16 points behind copying forward.** The largest failure
  class is unchanged in kind: 626 bonds in the starting report but missing from the opening record
  (749 last week).
- **How much P75 will recover**, once the look-back skips securitisation series.
- **Whether the follow-up investigators are worth keeping.** They added nothing measurable last
  week, and this week did not test them again.
