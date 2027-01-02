# Frictional log - 2027-01-01

**AI Debt Tracker, week 12 · extension week 2 · Fixing how the agent reads existing company debt**

A frictional log is not a status report. It records where the work pushed back, what I did
about it, and what I still do not know. Every number here can be traced to `docs/v3_dev.md`,
`docs/worklog.md`, `manifests/week12_gate.json`, `manifests/v3_freeze.json` or `logs/RUN_LOG.md`
in the project.

---

## What I was working on

Last week's sorting showed that most misses outside AI come from the agent's starting record: it
reads the debt a company already owes, then files real bonds as the wrong kind. On 25 December I
chose three fixes. This week:
- protect the daily job from this week's code changes;
- build the three fixes (version 3);
- measure them on practice data only, beside version 2 and copying last quarter forward;
- decide whether to freeze version 3 for one test next week.

As in other weeks, I set the week's plan and checks, and delegated parts of the work to Claude
Code. I reviewed everything it did, made the decisions below and cleared the gate.

## What I tried, and what I expected

I expected fix 1 (keep bond rows as bonds) to do most of the work, fix 2 (Hertz) to matter only
for one company, and fix 3 (the remaining misses) to be the hardest to get right without side
effects. I also expected the comparison to be noisy, because the model does not give exactly the
same answer every run.

## Where it resisted, and what I did next

**The daily job runs from the same code I was about to change.** Changing the reading code would
also change what the daily job does, and break version 2's fingerprint check. So before any fix I
moved the daily job onto a locked copy of version 2 outside the project, checked file by file
against version 2's fingerprints (53 of 53 match). I ran it by hand from the copy to confirm it works.

**The scheduled run on 1 January was interrupted** before it read anything (Windows reported the
process as ended). It left its copy of the model software running. I ran the job again by hand from
the new copy and it finished cleanly; the leftover model process was stopped at the end of the day.

**Model noise could hide the effect of the fixes.** If the model is asked again, some differences
would come from its run-to-run variation, not the code. So every starting report was re-read with
the new code while reusing the model's saved answers: 471 reports, the model asked again 0 times.
Some annual reports did not match at first because they were saved under a different key; a fallback
fixed that before the runs.

**The first version of fix 3 went too far.** With fixes 1 and 2 alone, version 3 gained 6.8 points.
Adding fix 3 raised that to 9.9, but on the AI companies it turned Core Scientific's loans ("Bremer
loan", "ACM financing") into bonds, about 10 bonds worse. I had it narrowed so it skips rows named as
loans, financing, facilities, leases or "other", and re-ran. The final run keeps the 9.9-point gain
with only one extra wrong bond on Core Scientific. All three tries are kept in the records.

**Fixing one kind of miss creates small new ones.** A few more bonds the company has repaid are now
kept (62 to 69), and "principal right" dropped slightly (90.5% to 88.4%). These are recorded, not hidden.

## What Claude contributed, and what I did with it

Claude Code wrote the code and ran the jobs to my plan:
- the locked copy for the daily job (`scripts/v2_copy.py`) and the job change (`scripts/live_daily.ps1`);
- the three fixes (`src/ai_debt_tracker/graph/nodes/opening.py`) and 8 new tests (226 pass);
- the re-reading, runs, grading and freeze (`scripts/run_week12.py`) and the results report
  (`docs/v3_dev.md`);
- the design, worklog, gate and log drafts;
- the figures and the script for this video.

Which filings matter and which table rows are instruments remain `qwen3:4b`'s judgments, flagged in
every record. The fixes, the grades and the sorting are code.

What I did with it:

- **I set the week's plan and its checks**, and delegated parts of the work to Claude Code. I
  reviewed everything it did.
- **I chose the three fixes** (2026-12-25).
- **I reviewed `docs/v3_dev.md`** (2027-01-01) and found it good.
- **I approved freezing version 3 as measured** (2027-01-01), so next week's test is run once on
  code that cannot change.
- **I cleared the gate** (2027-01-01).

## What I understand now, and what I still do not

**Understood.** Most of the gap outside AI was the code that files rows, not the model: fixing it
gained almost 10 points with no loss in precision and no change on the AI companies. Reusing the
model's saved answers made the comparison clean. And a fix can look good on the main number while
hurting one company; checking both practice sets caught that.

**What I still do not know.**

- **Whether the gain holds on new reports.** That is next week's one test, on the September 2026
  reports.
- **How to close the last 6.7 points** to copying forward: Mastercard's bonds grouped by issue year,
  and cases where the agent picks the wrong table or report (Owens Corning, Novelis, AMC).
- **Whether the daily records are right.** Their first grades come with the year-end reports,
  February to April 2027; 8 September-quarter replay cases still wait for the December notes data.
