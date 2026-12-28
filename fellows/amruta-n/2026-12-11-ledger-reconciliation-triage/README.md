# Exact First, Then Fuzzy — Sprint 5

**Series:** Ledger Reconciliation Triage — Sprint 5  
**Channel:** @HumanitariansAI  
**Date:** 2026-12-11  

## Description

Sprint 5 of the Ledger Reconciliation Triage pipeline: exact matching as dbt models on DuckDB, then Splink near-match candidates for the leftovers, and a transparent rules-only baseline classifier.

## Beat Summary

| Beat | Act | Summary |
|------|-----|---------|
| B00 | Cold Open | The pipeline starts reconciling — matching subledger transactions to general ledger entries for the first time. |
| B01 | Problem | Order matters: mixing certain and uncertain matches contaminates both — certain matches must be locked before fuzzy matching starts. |
| B02 | Ask | Three-stage approach: exact matching in dbt, Splink near-match candidates for leftovers, rules-only baseline classifier. |
| B03 | Code | Exact matching in dbt: each rule is a SQL model with a dbt test — every match is auditable and reproducible. |
| B04 | Output | Splink handles the leftovers: probabilistic matching surfaces near-match candidates — still UNREVIEWED, never auto-accepted. |
| B05 | Change | Rules baseline abstains when unsure — the classifier suggests, the human decides, same principle held from sprint one. |
| BVDT | Verdict | Lock in the certain matches first, then surface near-matches as candidates — never mix them or let either skip human review. |
| BHTF | Your Turn | In any matching or classification task: separate the certain from the uncertain, and handle them differently. |
| BOUT | Outro | Exact first, then fuzzy: lock in the certain, treat near-matches as candidates, let the classifier abstain when unsure. |

## Key Takeaway

> "Lock in the certain matches first — never mix certain and uncertain."
