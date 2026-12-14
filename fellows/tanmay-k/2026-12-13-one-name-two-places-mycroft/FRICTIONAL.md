# Frictional Log: one-name-two-places (Week 35 work video, long and Short)

**Record provenance:** drafted 2026-12-13 with Claude from this folder's own records (`ANGLE.md`, `FACTCHECK.md`, `PEDAGOGY.md`, `PROOF-REVIEW.md`) and the session's measurements, after the work was done rather than while it happened. **Reviewed by Tanmay.** Every entry points at the record it comes from.

## 2026-12-13: my first port of the number formatter overflowed
- **Where it resisted:** the first check of the port against the workflow's own code in Node (400 generated summaries) found a number like 1e300 that the port could not format; my own port was wrong.
- **What was done:** the formatter now works in a wider decimal context, the check was extended with discriminating numbers, and the port matches Node on all 400 (`logs/portfolio-dashboard/README-steps-2-to-6-and-run-audit.md`).

## 2026-12-13: two checks of my own passed on the first run
- **Where it resisted:** three self-tests passed first time, which proved nothing about whether they could fail.
- **What was done:** I removed `$` from step 4's list of unsafe characters and confirmed the matching test failed, then restored it (README, "Checks run").

## 2026-12-13: the film's first words judged someone else's page
- **Where it resisted:** draft 1 said the page "was built wrongly", which fault-finds in the recipe's own workflow node (`PROOF-REVIEW.md`, finding 1).
- **What was done:** both scripts now say what was measured, that the chart's script could no longer be read, and that my own quality step stops such names before a page is built.

## 2026-12-13: a sentence said something the page does not do
- "The table makes it bold" was wrong: the cell is already bold. The measured fact is one extra element. Fixed before the sign (`FACTCHECK.md`).

## 2026-12-13: the audit could not support the hook alone
- The audit marks the odd-name pages "not available" because step 4 stops them, so "every figure came out right" rests on the render check, which ran the page step directly. The script now says so and `FACTCHECK.md` records it as OK-scope.
