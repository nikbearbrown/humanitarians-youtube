# Decide the Rules Before the Data — Sprint 2

**Series:** Ledger Reconciliation Triage — Sprint 2  
**Channel:** @HumanitariansAI  
**Date:** 2026-11-20  

## Description

Sprint 2 of the Ledger Reconciliation Triage pipeline: writing the recipe spec with phase gates and typed schemas — exact Decimal money and "unreviewed until a named human decides" — before any real data flows.

## Beat Summary

| Beat | Act | Summary |
|------|-----|---------|
| B00 | Cold Open | Writing the rules of the reconciliation pipeline before letting any real data near it. |
| B01 | Problem | Money and floating-point don't mix: 19.99 + 9.30 ≠ 29.29 in floating point — catastrophic for a financial tool. |
| B02 | Ask | Lock the rules in a typed schema: Decimal money, typed rows, and "unreviewed until a named human decides." |
| B03 | Code | Schema heart: money is Decimal (exact arithmetic), status field defaults to UNREVIEWED, schema enforces the human gate. |
| B04 | Output | Six-step recipe spec with phase gates — a checkpoint that must pass before the pipeline proceeds to the next step. |
| B05 | Change | Rules encoded in schema, not comments — a comment can be ignored; a typed field fails loudly if violated. |
| BVDT | Verdict | In a financial pipeline, the rules are the product — decide them before the data arrives, not after. |
| BHTF | Your Turn | Find the rule that absolutely must hold in your project — and encode it in a type or a test, not a comment. |
| BOUT | Outro | Next week: seeded data with planted errors and a frozen answer key. |

## Key Takeaway

> "In a financial pipeline, the rules are the product — decide them before the data."
