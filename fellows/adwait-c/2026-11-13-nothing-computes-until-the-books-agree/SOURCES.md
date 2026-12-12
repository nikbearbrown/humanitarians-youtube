# SOURCES — "Nothing Computes Until the Books Agree"

## Runs

```
cd projects/Mycroft-Finance-Investigator
wc -l mycroft_finance_investigator/validation.py        # 283
grep -c 'raise ValidationError' .../validation.py       # 17
python3 -m pytest tests/ -q                             # 135 passed in 0.46s
```

## The seventeen refusals, as grouped on screen

```
MISSING      required source file is missing
MISSING      raw source directory does not exist
MALFORMED    amount is not a decimal
MALFORMED    amount must be finite
MALFORMED    amount must be non-negative
MALFORMED    dataset must contain at least one row
MALFORMED    provenance.json missing fields
MALFORMED    unmapped accounts
POLICY       only explicitly classified synthetic samples are accepted
CONTRADICTS  actuals do not reconcile to ledger
CONTRADICTS  customer revenue drivers do not reconcile to revenue totals
CONTRADICTS  headcount cost drivers do not reconcile to payroll totals
```

Remaining raise sites are scope and shape checks on the same three groups.

## Code shown on screen

`mycroft_finance_investigator/validation.py`, function `_decimal`, verbatim, with the type
annotations elided to fit the card. The three refusals and their order are unchanged.
