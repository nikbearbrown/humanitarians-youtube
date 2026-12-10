# Frictional log - 2026-11-20

**AI Debt Tracker, week 6 · agent start · Reading the opening ledger instead of borrowing it**

A frictional log is not a status report. It records where the work pushed back, what I did
about it, and what I still do not know. Every number here is traceable to `docs/agent_start.md`,
`docs/opening_reader.md`, `docs/handcheck.md`, `docs/triage.md`, `docs/worklog.md`,
`manifests/week6_gate.json` or `logs/RUN_LOG.md` in the project.

---

## What I was working on

Week 5 ran whole quarters end to end, but with two crutches. Every quarter started from an opening
ledger borrowed from the answer key (oracle start), and the merge step added 26 bonds that were not
in the report. Week 6 was about removing the first crutch and fixing the second. The design's check
for the week: measure the gap between a borrowed start and a read one (ablation A4), and measure how
often the self-checks notice when an episode ends wrong (the self-catch rate).

Last week's leftovers came first: the three merge fixes (P56 to P58), two triage false alarms (P53,
P54), two answer-key findings (P47, P49), and loans, where the size of a new facility is not debt
until it is drawn.

As in other weeks, I set the week's plan and checks from the design, and used Claude Code to write the
code and run the jobs. I reviewed the outputs manually and cleared the gate.

## What I tried, and what I expected

The merge fixes are code: a launch notice with no coupon folds into the priced bond that follows it,
a bond named with no amount becomes a question instead of an addition, and the banks' option is
recorded but not added. I expected precision to recover without costing recall.

The opening-ledger reader follows the same rule as the event reader: the model points, code reads.
Code finds the tables that look like a debt note; `qwen3:4b` names the rows that are one bond or loan;
code reads every value from the cited cell and the row's own label. I expected it to be close to the
answer key on companies with clean debt tables, and to struggle on the messy ones.

Investigators were meant to answer the questions the engine raises: a bond with no amount, a bond
with no maturity, a repayment of a bond the ledger does not hold. I expected them to close a good
share of the 53 questions from last week.

## Where it resisted, and what I did next

**The merge fixes worked.** On the same readings, the wrong additions fell from 26 to 3 and precision
rose from 90.2% to 93.3%, level with carrying forward, with recall unchanged at 97.9%. The three
additions left are not yet diagnosed.

**The opening reader had two code defects on its first pass.** Salesforce prints a header with one
cell per column, and the reader took the last number in each row, the coupon, as the amount. Super
Micro's caption was cut by the parser before "(in thousands)", and a total came out in billions.
Both were fixed on development data, every report was re-read, and both passes are reported. After
the fix: recall 89.7%, precision 98.8% on 94 reports; without the model, 83.8%.

**The model does not answer the same way twice.** The first pass had stored only the first 3,000
characters of each model answer, so nine long answers could not be reused and were asked again.
Broadcom's January 2025 report gave 36 matching bonds the first time and 22 the second. That
variance is part of what the reader is, and it is now reported rather than averaged away.

**Reading the start costs recall.** Agent start against oracle start, the same 45 quarters: recall
90.1% against 97.9%, 7.9 points lower; precision 95.5% against 93.3%, higher, because fewer bonds
held means fewer held wrongly. Most of the gap is a few companies. The total debt is the weakest
number: within 2% on 26 of 79 quarters at agent start, against 44 at oracle start.

**The point-in-time rule said no.** Four opening reports, Core Scientific's amendments and two late
Super Micro reports, were filed so close to the report being predicted that the agent may not read
them (P60). That is the rule doing its job, and it is counted in the gap rather than worked around.

**The investigators did less than I hoped.** They settled 21 of the 67 questions this week's runs raised (the 53 above were last week's count). Nineteen of the 21
confirmed the ledger rather than changing it: 17 bonds named with no amount that the ledger already
held, and 2 the model judged not offered in the filing. Two were repayments matched to a held bond on a looser key. No graded bond
changed. All 24 maturity questions stayed open, because the passages the
model pointed at gave no due date. The real answers are in older filings, which the investigators do
not search yet.

**The laptop ran out of memory again.** Midway through, the model server and the opening-ledger run
were stopped. I said "resume it", and they were restarted one job at a time with one model and one
slot. The 73 readings saved before the stop were reused.

**The fresh hand-check mostly held.** Five reports drawn by seed before reading: 4 of 5 agree.
Alphabet's euro notes are keyed at their dollar carrying amount, logged as P59 and not fixed against
the set that found it. Last week's TeraWulf disagreement now agrees after the P47 fix.

**No fresh triage set this week.** The two triage fixes only remove false alarms, and the re-run kept
every labelled set at full recall. But all three sets are now calibrations, and that is stated.

## What Claude contributed, and what I did with it

Claude Code wrote the code and ran the jobs to my plan: the fixes, the fresh draw and transcriptions, the
opening-ledger reader, the investigators, the three episode runs, the reports, the design document and
worklog updates, and the figures and script for this video. The test suite stands at 182 offline tests,
all passing.

The hand-check transcriptions are a model judgment, and each file says so; I reviewed them. Which table
rows are instruments, and which passage states a missing value, are `qwen3:4b`'s judgments, flagged in
every record. Every number in a ledger was parsed by code.

What I did with it:

- **I set and approved the week's plan and the check** from the design, and had the runs resumed
  after the memory stop.
- **I worked on the fixes** for the merge step (P56-P58), the two triage false alarms and the
  answer key findings, with Claude Code writing the code changes, and reviewed them.
- **I reviewed what was built**: the opening-ledger reader and the investigators.
- **I read the results**: the opening-reader results, the agent-start vs oracle-start gap, the
  self-catch rate and the investigator results.
- **I reviewed the 5 held-out transcriptions.**
- **I decided to leave P59 open, and to fix P61 on development data** with both passes reported.
- **The safeguards from earlier weeks still applied.** The held-out set was drawn by seed before
  reading and graded once; the defect it found was logged, not fixed against it. The fixes made after
  seeing results (P61) were made on development data, and both passes are reported.
- **I cleared the gate** after that review (recorded 2026-12-05; my week 6 statement is in the run
  log, 2026-12-10).

## What I understand now, and what I still do not

**Understood.** The borrowed start was hiding a real cost, and now it has a number: about eight points
of recall. The cost is concentrated, not spread evenly. A few hard debt tables account for most of it,
so it can be worked on. And a check that cannot see a missing bond cannot flag it: a third of the wrong
episodes were flagged, and I do not yet know how many of the rest any check could have caught.

**What I still do not know.**

- **How much of the reader's variance is noise.** One re-ask moved Broadcom by 14 bonds. One run per
  report cannot say how often that happens.
- **Whether investigators that search older filings would close the 15 unknown repayments**, or whether
  those bonds were simply missed by the opening reader.
- **Why total debt is so often off at agent start**, even where the bonds are right.
- **Whether any of this holds on the test split**, which has not been touched.
