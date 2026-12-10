# 2026-11-27 - Freezing v1 and running the dev window unattended

**Week covered:** 2026-11-23 - 2026-11-29

**Video:** [Mycroft_OmMali_27_11_2026.mp4](https://drive.google.com/drive/u/1/folders/1ueu5Fy9flEOYmzNXVpHvwfMPR76A4LKv)

**Process log:** [FRICTIONAL.md](./FRICTIONAL.md)

## Result

The AI Debt Tracker is an AI agent, run entirely on a laptop, that reads companies' public
filings to keep an up to date record of every bond and loan owed by 25 AI-sector companies, and
is graded against the debt each company later reports officially.

This week the tracker was frozen as version 1 and left to run every development quarter by
itself.

- **The opening reader's misses, fixed.** Tables continued on the next page, convertible notes in
  an odd table, and total debt read from the wrong row. On the same 94 reports, bonds found rose
  from 89.7% to 96.8%, and total debt within 2% from 37 to 52 of 76.
- **The week's check: left alone.** 95 of 95 quarters finished with 0 crashes in 70 minutes, four
  companies at a time on one model slot.
- **Signals, checked against a contract.** 94 of 95 company records and 12 of 12 sector records
  pass. The one refused record is a real bug: TeraWulf's total debt came out at −$111 m because
  loan repayments were subtracted past what was owed (P68). That half of the check is not met.
- **Is v1 better?** Recall 85.8% against Week 6's 90.1%, precision 93.8% against 95.5%. Neither
  difference is shown by the paired interval. Total debt within 2% rose from 26 to 32 of 79.
- **Investigators search older filings.** 135 opened, 5 repaid bonds found that the opening
  ledger never held; 43 of 74 questions settled.
- **The answer key, checked again.** 5 of 5 fresh reports agree after the P59 fix.
- **The week's gate is cleared.** I set and approved the week's plan and delegated parts of the
  work to Claude Code. I reviewed the week's outputs manually and cleared the gate,
  with P68 open (recorded 2026-12-05). The v1 git tag is not made yet.

## Files

```
narration_script.md    the 2-3 minute script, with notes and where every number comes from
description.txt        the video description
adt-w7-opening.*       the opening reader, Week 6 vs Week 7, and the three fixes
adt-w7-unattended.*    the week's check: 95 of 95, 0 crashes, the contract and the refused record
adt-w7-accuracy.*      v1 against Week 6's agent start and carry-forward
adt-w7-questions.*     investigators, older filings and the self-checks
FRICTIONAL.md          the process log for the week
```
