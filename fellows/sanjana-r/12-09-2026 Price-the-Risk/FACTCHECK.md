# FACTCHECK — "Price the Risk." (Expected Monetary Value, project management)

Register: Teardown (Liam / Kokoro am_onyx). A how-to cli-explainer. Demo scenario is a worked
example; the math is run live in src/emv.py.

| # | Claim (on screen / narrated) | Status | Basis |
|---|---|---|---|
| 1 | EMV = upfront + Σ(probability × impact) | VERIFIED | Standard decision-analysis definition of expected monetary value. |
| 2 | A risk decision is a decision tree (choice → chance nodes) | TRUE | Standard decision-tree framing. |
| 3 | Accept: $0 upfront + 0.30 × −$50k = −$15,000 | VERIFIED | src/emv.py emv(), run live. |
| 4 | Mitigate: −$8k + 0.05 × −$50k = −$10,500 (BEST) | VERIFIED | src/emv.py; highest (least negative) EMV. |
| 5 | Transfer: −$12k premium, risk covered = −$12,000 | VERIFIED | src/emv.py. |
| 6 | By upfront cost, Accept ($0) looks cheapest | VERIFIED | src/emv.py by_upfront(); the trap. |
| 7 | By EMV, Accept is worst; the ranking flips | VERIFIED | by_upfront vs by_emv orderings differ. |
| 8 | Limit: EMV is an average over many bets | TRUE | Expected value is a long-run mean; one-shot outcomes still vary. |
| 9 | Limit: output only as good as the probability estimates | TRUE | Garbage-in/garbage-out; p and impact must be calibrated. |

All code shown is the real `src/emv.py`; the on-screen option cards reflect its exact output.
The scenario (a vendor-risk decision) is an illustrative worked example; no real vendor named.
