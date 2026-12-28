# Frictional log - 2026-11-27

**AI Debt Tracker, week 7 · v1 · Freezing v1 and running the dev window unattended**

A frictional log is not a status report. It records where the work pushed back, what I did
about it, and what I still do not know. Every number here can be traced to `docs/v1_run.md`,
`docs/handcheck.md`, `docs/worklog.md`, `manifests/v1_freeze.json`, `manifests/week7_gate.json`
or `logs/RUN_LOG.md` in the project.

---

## What I was working on

Week 6 had the tracker read its own opening ledger, and it measured what that cost. Week 7 is the
design's "freeze and scale up" week. Tag a version 1. Build a scheduler that runs companies in
parallel on one GPU. Compute the debt signals and write a contract they must pass. Then run the whole
development window with nobody watching. The check: the run completes with no crashes, and the
signal contract validates.

Last week's leftovers came first:
- the opening reader's misses (Broadcom, Snowflake, total debt within 2% on only 26 of 79 quarters);
- investigators that could not answer questions about bonds issued before the window;
- the Alphabet grading defect (P59);
- three wrong additions nobody had explained.

As in other weeks, I set the week's plan and checks from the design, and used Claude Code to write the
code and run the jobs. I reviewed the outputs manually and cleared the gate.

## What I tried, and what I expected

The opening reader's misses looked like three separate code problems, so I expected code fixes, not
prompt changes:
- a debt table split across pages;
- a convertible notes table scored as off-topic;
- total debt taken from whatever row the model named.

For the investigators, the answer to "which bond was repaid?" is usually in the prospectus that
issued it, years earlier. Searching those filings by coupon and year should explain a good share of
the unknown repayments.

For v1, I expected the unattended run to be the hard part: memory, crashes, a model server falling
over at 3 am. I expected the signal contract to be a formality.

## Where it resisted, and what I did next

**The opening reader improved a lot.** On the same 94 reports, with the model's old answers reused
wherever the tables were unchanged:
- recall rose from 89.7% to 96.8%;
- total debt within 2% rose from 37 to 52 of 76.

The fixes were made on development data, so this is not an independent estimate. The test split will
be.

**The older-filing search found nothing at first.** Dell's repaid 5.85% notes were not in the
prospectus forms it searched. They were in a 424B3, an exchange-offer prospectus. Adding that form,
and 8-Ks that report a new obligation, found them. Over the whole run, 135 older filings were opened
and 5 repaid bonds were found. 13 stayed open.

**Most of last week's maturity questions were not bonds at all.** "Minimum denominations of $2,000"
and a deal's total had become bonds with no due date. The engine now records them and does not ask
about them (P65): 7 denominations and 9 deal totals in this run.

**The P59 fix broke something else.** The fresh hand-check ran the calibration set too, and
Microsoft's euro offering moved: €4.1 bn was the original deal, $2.7 bn is what is left. The fix had
been too broad. I narrowed it to amounts that differ only by an exchange rate, and the calibration set
went back to 10 of 10. The fresh set agrees on 5 of 5, though four of those are totals-only, a weaker
test than last week's.

**The narrowed grader landed after the freeze.** It was saved ten minutes after the v1 run started.
The run never imports the grader, so its results stand. But the frozen hash no longer matches, so the
freeze manifest records the change as an amendment rather than hiding it.

**The unattended run was the easy part.** 95 of 95 quarters, 0 crashes, 70 minutes, four companies
at a time on one model slot. The scheduler's crash handling was never used.

**The contract was not a formality.** 94 of 95 company records passed. The one that failed says
TeraWulf owed minus $111 million in September 2024. Its opening report showed $72.3 m owed, and three
8-Ks in the quarter each reported a loan repayment, $183.5 m in all. The engine subtracted every one.
That is a real bug (P68), and v1 is frozen, so it stays open. I count the contract half of the check
as not met. That record also sits inside the September 2024 sector total.

**v1 is not shown to be better than last week.** Recall was 85.8% against 90.1% and precision 93.8%
against 95.5%, but both paired intervals cross zero (recall −20.6 to +10.0 points). v1 also chooses
its own opening report, which Week 6 did not. Total debt is closer: 32 of 79 quarters within 2%, up
from 26, but still behind carrying forward (40), which borrows its start from the answer key.

**Last week's three unexplained additions.** Two are answer-key defects: Applied Digital's
convertible is keyed with no maturity, and Cipher Mining's "Convertible Notes, 2023" is read as due
in 2023 (P67). One is the agent's: Digital Realty's euro bond was held in dollars and added again in
euros (P66).

## What Claude contributed, and what I did with it

Claude Code wrote the code and ran the jobs to my plan:
- the opening-reader, engine, investigator and grader fixes;
- the fresh draw and its transcriptions;
- the scheduler, the signals and the contract;
- the freeze, the unattended run and the reports;
- the design document, worklog and log updates;
- the figures and the script for this video.

The test suite stands at 190 offline tests, all passing.

The hand-check transcriptions were made by a subagent from printed text only. They are a model
judgment, and each file says so. Snowflake's table had been seen during the P63 work, and the
hand-check report says that. The diagnoses of last week's three additions are Claude's reading.
Which filings matter, which table rows are instruments, and which passage states a missing value are
`qwen3:4b`'s judgments, flagged in every record. Every number in a ledger and a signal was parsed or
computed by code. I reviewed these judgments along with the rest of the week's outputs.

What I did with it:

- **I set and approved the week's plan and its check** from the design: the dev window completing
  unattended, and the signal contract validating.
- **I reviewed the fixes**: the opening-reader fixes, the fix that stops denominations and deal
  totals being read as bonds, the investigators that search older filings, and the P59 fix and its
  narrowing.
- **I reviewed what was built**: the batch scheduler, the debt signals and the signal contract, and
  the v1 freeze.
- **The safeguards from earlier weeks still applied.** The held-out set was drawn by seed before
  reading and graded once. The fixes were made on development data. The test split was not touched.
  The late grader change was logged, not hidden.
- **I read the results**: the unattended run and v1's accuracy, and reviewed the 5 held-out
  transcriptions.
- **I cleared the gate, with P68 open** (94 of 95 contract records), recorded 2026-12-05. The
  refused record is one of 95 and the defect is logged for week 9, so I did not hold the gate on it.
- **I decided to leave P66-P68 for week 9, and to hold off the v1 tag**; the git tag is mine to
  make. My week 7 statement is in the run log (2026-12-10).

## What I understand now, and what I still do not

**Understood.** Running unattended was an engineering problem, and it was solved. Knowing whether the
output is sane is a different problem. The contract caught one impossible number, but a contract only
catches impossible numbers. A total debt that is plausible but wrong passes it. The opening reader's
gains on its own did not carry through into a better tracker end to end, at least not one this sample
can show.

**What I still do not know.**

- **Why v1's recall is lower than Week 6's**, if it really is. Fresh model answers, its own choice of
  opening report, or noise: the run cannot separate them.
- **How many other ledgers are wrong in ways the contract cannot see.** It checks shape and range, not truth.
- **Whether the opening reader's fixes hold on reports they were not tuned on.**
- **Whether any of this holds on the test split**, which week 8 opens for the first time.
