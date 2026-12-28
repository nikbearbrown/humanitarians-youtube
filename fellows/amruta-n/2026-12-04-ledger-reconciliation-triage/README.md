# Reject Bad Data at the Door — Sprint 4

**Series:** Ledger Reconciliation Triage — Sprint 4  
**Channel:** @HumanitariansAI  
**Date:** 2026-12-04  

## Description

Sprint 4 of the Ledger Reconciliation Triage pipeline: ingestion with provenance, pandera data-quality checks, control totals that must balance, and halting on bad data — plus Docker and CI.

## Beat Summary

| Beat | Act | Summary |
|------|-----|---------|
| B00 | Cold Open | Building the front door — the part that decides whether raw accounting data is allowed into the pipeline at all. |
| B01 | Problem | Garbage in, garbage out: a malformed file or wrong column type poisons everything downstream and produces confident wrong answers. |
| B02 | Ask | Three layers of suspicion: provenance (record every file's source), shape checks (pandera schema), control totals (debits = credits). |
| B03 | Code | Pandera checks: exact column types, no nulls in key fields, amounts are Decimal — strict, fails loudly, and that's the point. |
| B04 | Output | Control-total check: the accountant's oldest safeguard — before reconciliation runs, the books must balance or the pipeline halts. |
| B05 | Change | Dockerized and in CI: every push runs the same checks automatically, so bad data never slips through a rushed merge. |
| BVDT | Verdict | The cheapest place to stop bad data is at the front door — before it poisons every result downstream. |
| BHTF | Your Turn | Look at where data enters your system: what's stopping bad data from getting in right there, at the boundary? |
| BOUT | Outro | Next week: exact matching first, then fuzzy near-matches for the leftovers. |

## Key Takeaway

> "The cheapest place to stop bad data is at the front door."
