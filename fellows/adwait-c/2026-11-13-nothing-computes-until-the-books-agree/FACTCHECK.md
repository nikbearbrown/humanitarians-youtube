# FACTCHECK — "Nothing Computes Until the Books Agree"

Source of truth is `mycroft_finance_investigator/validation.py` in the Mycroft Finance
Investigator project, and its test suite. See `SOURCES.md`.

| # | Claim (beat) | Verdict | Basis |
|---|---|---|---|
| 1 | "283 lines" (B00) | **ACCURATE** | `wc -l validation.py` → 283. |
| 2 | "Seventeen refusals" (B02) | **ACCURATE** | `grep -c 'raise ValidationError' validation.py` → 17. |
| 3 | The eight refusal messages shown (B02) | **ACCURATE** | Quoted from the `raise ValidationError(...)` sites, condensed to fit but not reworded. |
| 4 | "Decimal, not float" and the three checks (B04) | **ACCURATE** | `_decimal` shown verbatim: `Decimal(value)`, `is_finite()`, `< 0`. No float appears in the function. |
| 5 | "The message names file, row and field" (B05) | **ACCURATE** | `f"{file_name} row {row_number}: {field_name} is not a decimal"`. The three example lines on screen follow that format exactly. |
| 6 | Cross-file identities (B06) | **ACCURATE** | `actuals do not reconcile to ledger`, `customer revenue drivers do not reconcile to revenue totals`, `headcount cost drivers do not reconcile to payroll totals`, plus the single-period/single-entity scope check. |
| 7 | "It will not run on unclassified data" (B07) | **ACCURATE** | `raise ValidationError("only explicitly classified synthetic samples are accepted")`, guarded by a provenance-fields check. |
| 8 | "135 tests pass in 0.46s" (narration, BVDT) | **ACCURATE** | `pytest tests/ -q` → `135 passed in 0.46s`. |
| 9 | "Writes a verified copy with a checksum and an audit record" (B08) | **ACCURATE** | `_write_verified_csv`, `_sha256` and `_write_audit` exist in the module and are called by `validate_finance_pack`. |
| 10 | "Consistent is not correct" (B09) | **EDITORIAL, and correct** | A judgement, phrased as one. Reconciliation is internal to the pack by construction. |
| 11 | "A confident wrong answer is worse than a crash" (B01) | **EDITORIAL** | An argument about failure modes, phrased as one. |

## What this video does not claim

- The example error lines in B05 are illustrative instances of the real message format, not
  transcribed from a specific failing run. The format itself is verbatim.
