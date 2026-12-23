# FACTCHECK — ledger-recon-week-4

A first-person weekly progress report. Most claims are the author's own account of their Sprint 4 work.

| Beat | Claim | Type | Status |
|---|---|---|---|
| B00, B02 | Ingestion records provenance, validates column shape and confirms control totals, and halts on failure | self-report | author-attested |
| B03 | The pandera schema on screen rejects bad data | technical | VERIFIED BY RUNNING (pandera 0.36.0, pandas): a valid row passes; an empty account, a null amount, a float amount and a missing date column each raise `SchemaError` |
| B03 | Code as supplied (`Check.not_null()`, `Check.str_length(min=1)`, bare `Decimal`) | technical | CORRECTED: `Check.not_null` does not exist; `str_length` takes `min_value`; a bare `Decimal` is read as Decimal(28, 0) and rejects 10.00. Shown as `nullable=False`, `min_value=1`, `pa.Decimal(28, 2)` |
| B04 | Control totals (comparing subledger and GL sums) are a standard accounting control | general | VERIFIED: standard reconciliation practice |
| B05 | Docker gives the same runtime on any host; CI (GitHub Actions) runs tests on every change | general | VERIFIED: what these tools do |
| B01 | "Garbage in, garbage out" | general | VERIFIED: long-standing computing maxim |

The film shows no statistics or citations.
