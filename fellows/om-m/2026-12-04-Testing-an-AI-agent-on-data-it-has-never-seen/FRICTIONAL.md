# Frictional log - 2026-12-04

**AI Debt Tracker, week 8 · v1 · Testing an AI agent on data it has never seen**

A frictional log is not a status report. It records where the work pushed back, what I did
about it, and what I still do not know. Every number here can be traced to `docs/test_results.md`,
`docs/worklog.md`, `DESIGN.md` (P68–P71), `manifests/week8_gate.json` or `logs/RUN_LOG.md` in the
project.

---

## What I was working on

Week 8 is the design's "full evaluation" week. The test split has been frozen since week 1:
400 company-quarters, the 25 AI companies and 75 others the tracker had never seen. The plan was to
run on it:
- v1, exactly as frozen last week;
- the three baselines: carry forward (B0), regex (B1) and one model call per document (B2);
- the ablations A1 to A5.

Everything graded the same way, with bootstrap intervals and a cost table. The check: a complete
results table. The rule that matters most: the test split is run once for v1, and every dropped
episode is counted.

As in other weeks, I set the week's plan and checks from the design, and used Claude Code to write the
code and run the jobs. I reviewed the outputs manually and cleared the gate.

## What I tried, and what I expected

I expected v1 to beat carry-forward on test, as it roughly matched it on dev (85.8% recall against
90.9%, no difference shown). I expected the 75 other companies to be harder than the AI-25, but not
by much: the tracker reads tables and filings, not anything AI-specific.

B1 and B2 had only ever been scored on single documents. To grade them like v1 they had to become
full quarter ledgers: carry-forward's starting ledger, then the filings v1's triage kept, read by
regex or by one model call, and applied naively.

## Where it resisted, and what I did next

**The laptop ran out of memory, twice.** The v1 run was stopped by the system after 34 and again
after 81 quarters. Restarting a test run is exactly what the rules forbid, so it mattered how. The run
checkpoints every quarter, and a resume skips finished quarters and continues the rest, so each
quarter ran once to completion. I allowed each restart and closed other programs before the third.
The report counts the three sessions (47 + 43 + 185 minutes) rather than hiding them.

**v1 lost to the floor.** 73.8% of bonds found, against 91.6% for carry-forward and 95.7% for a few
regular expressions; −17.8 points paired, with an interval nowhere near zero. Precision was close
for all three. This is the opposite of the result I expected.

**The loss has one main cause, and it is small.** Started from carry-forward's ledger, the same run
finds 95.7%, so the readings of the quarter's filings are fine; the starting ledger is the problem.
Every lost bond was classified by code. 483 of the 801 are in quarters where the opening reader
found the bonds but not their due year. Mastercard: 24 of 24 bonds, with their coupons and amounts,
not one year. The grader matches on the year, so each counts as missed. Across all 400 opening
ledgers, a third of the bonds had no year (P69).

**It held on the AI companies and fell apart on the others.** On the 25 AI companies, 82.9% against
89.2%, no difference shown. On the 75 others, 71.6% against 92.2%. Every fix to the opening reader
was made on AI-25 development reports, so it fits their tables and not other companies'. That is
a reading, not a measurement.

**Two parts I built add nothing measurable.** The investigators (+0.1 points) and reading the exhibits
(+0.4) change no grade the interval can show. Four companies at a time is only 1.11× faster than one,
because the GPU serves one request at a time.

**SEC went quiet for seven seconds.** It returned empty replies during the exhibits ablation, and 40
quarters crashed at once. The client retries errors but not an empty reply (P71). All 40 finished on
resume. v1's own run was not affected.

**The contract caught two more impossible totals.** Goodyear and Occidental came out below zero. Both
opening totals were summed from the wrong balance-sheet lines (P70), and then repayments were
subtracted past them (P68, from last week).

## What Claude contributed, and what I did with it

Claude Code wrote the code and ran the jobs to my plan:
- the week 8 harness (the freeze check before every run, the run variants, the baselines as ledgers);
- every run and the resumes;
- the report with paired intervals, the cost table and the loss diagnosis;
- the design document, worklog, gate and log updates;
- the figures and the script for this video.

Which filings matter, which table rows are instruments, and what each filing announces are
`qwen3:4b`'s judgments, flagged in every record; so is every value B2 reports. Every number in a v1
ledger was parsed by code from a cited cell or passage. The grades and the diagnosis classes are
code. The explanations of P69 and P70 are Claude's reading of the records, which I reviewed.

What I did with it:

- **I set and approved the week's plan and its check** from the design: run v1 once on the test
  split, the baselines and ablations, and a complete results table. Parts of the work were delegated
  to Claude Code, and I reviewed them. During the week I decided to resume the run after each memory
  stop and closed other programs so it could finish.
- **I reviewed the week 8 harness, the ablation runs and the B2 run**, and accepted running B2 and
  A2 on the AI-25 only.
- **The safeguards held.** The frozen tree was checked before every run, and nothing in it changed.
  The test split ran once. Nothing was fixed on test data. The reduced runs (B2 and A2 on the AI-25
  only, A5 not run) are stated as such.
- **I approved rebuilding B1 and B2** as full quarterly records, so every method is graded the
  same way as v1.
- **I reviewed the runs during the week, and the outputs manually**: the results table, the loss diagnosis and the cost table,
  along with the model judgments and readings above.
- **My review checks (2026-12-05):** the freeze check showed 48 files, 0 changed. In the opening
  records, AMD's bond labels carry their due years and the due-year field is filled; Mastercard's
  bonds have a year, but the labels show only a year and the currency of the notes ("2024 USD
  Notes"), not a due date, which does not match the report's "24 bonds, no year", so I logged it
  as an open question. Goodyear's rejected record shows total debt of -$1m but not why; the cause in
  the report is a reading, not something the record shows. I also looked at the second refused
  record, Occidental's.
- **I cleared the gate** (recorded 2026-12-05). The v1 git tag is not made yet. My week 8
  statement is in the run log (2026-12-10).

## What I understand now, and what I still do not

**Understood.** A tracker that looked level with the baseline on development data can be far worse on
data it has never seen. That is what the held-back split is for. The reason here is not the model's
reading of new filings; it is one narrow step, reading a debt table's due years, tuned on 25 companies.
A precision number that holds steady can hide a recall collapse when the grader skips what it cannot
match.

**What I still do not know.**

- **How much of the 801 the year fix will recover.** The 483 is an upper bound for that one cause, not
  a forecast; the fix has to be made on development data, and the test split is run only once more.
- **Why 159 bonds are missed even when their years were read.**
- **Whether v2 will beat carry-forward**, or only close the gap.
- **Whether the investigators are worth keeping** at all, given they add nothing measurable here or on dev.
