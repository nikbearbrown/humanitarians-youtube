# Freeze the Answer Key First — Sprint 3

**Series:** Ledger Reconciliation Triage — Sprint 3  
**Channel:** @HumanitariansAI  
**Date:** 2026-11-27  

## Description

Sprint 3 of the Ledger Reconciliation Triage pipeline: building synthetic data with known planted errors and freezing a hashed answer key and pass thresholds BEFORE any model runs — so you can't fool yourself.

## Beat Summary

| Beat | Act | Summary |
|------|-----|---------|
| B00 | Cold Open | Wrote down the right answers — and the score needed to pass — before running any model at all. |
| B01 | Problem | The human trap: build first, then see 80% recall and decide that's "good enough" — the bar moved to fit the result. |
| B02 | Ask | Pre-registration borrowed from real science: write the answer key and the passing threshold before any model sees the data. |
| B03 | Code | Synthetic data generator plants every exception class on purpose — amount mismatches, duplicate IDs, missing entries. |
| B04 | Output | Pre-registration frozen before any model runs: exception classes named, per-class recall thresholds locked. |
| B05 | Change | No moving the goalposts: when the matching model runs, it passes or fails against the frozen bar — no adjustments. |
| BVDT | Verdict | Decide what success means before you can see the result — never after. |
| BHTF | Your Turn | For your next evaluation, write the passing threshold before you run anything. Commit it somewhere you can't edit quietly. |
| BOUT | Outro | Next week: ingestion, validation, and control totals at the front door. |

## Key Takeaway

> "The time to decide what success means is before you can see the result — never after."
