# FACTCHECK — hai-ku-week-three

Status: **GATE F — drafted 2026-12-05. 5 rows VERIFIED-LOCAL, 0 ARGUMENT.**

**VERIFIED-LOCAL** — checked against first-party evidence from my own run, reproducible by
re-running the named script. **ARGUMENT** — reasoning, not a measurement; never narrated as
a cited fact.

| # | Beat | Claim (as spoken / shown) | Verdict | Source / derivation |
|---|---|---|---|---|
| 1 | B01 | The same answers scored F1 0.163 at one tier and 0.000 at another | **VERIFIED-LOCAL** | `verify.py --baseline B0-lexical` at the symbol and qualified tiers, direct stratum |
| 2 | B04 | The matcher declares four tiers and records the strictest at which each match holds | **VERIFIED-LOCAL** | The TIERS list and `accepts()` in `verify.py` |
| 3 | B05 | Acceptance: correct-in-prose 0.000/1.000, wrong-same-name 0.000/1.000, correct-without-name 0.000/0.000, unrelated 0.000/0.003 | **VERIFIED-LOCAL** | `matcher_eval.py` over 1,149 withheld definitions |
| 4 | B05 | Up to 25.3% of right answers share a short name with something else | **VERIFIED-LOCAL** | Collision census over 4,815 definitions; flask is the 0.253 case |
| 5 | B06 | Constraining responses to exact identifiers makes both tiers agree to three decimals | **VERIFIED-LOCAL** | Confirmed in Part 4 across every repository and both strata |

## Honesty notes

- **Narration is AI-generated** (Kokoro `am_onyx`), disclosed in metadata and spoken in B00.
- **Every figure is first-party.** Nothing is quoted from a paper or reconstructed; the
  underlying run data is committed so each number can be recomputed.
- **Scope is spoken, not buried.** Where a figure rests on one model and one prompt, the
  reel says so.
