# FACTCHECK — hai-ku-week-four

Status: **GATE F — drafted 2026-12-05. 5 rows VERIFIED-LOCAL, 0 ARGUMENT.**

**VERIFIED-LOCAL** — checked against first-party evidence from my own run, reproducible by
re-running the named script. **ARGUMENT** — reasoning, not a measurement; never narrated as
a cited fact.

| # | Beat | Claim (as spoken / shown) | Verdict | Source / derivation |
|---|---|---|---|---|
| 1 | B01 | 0 of 58 on the occluded stratum, 0.000 in every one of five repositories | **VERIFIED-LOCAL** | `results/resp_occluded.jsonl` scored against the occluded task set |
| 2 | B02 | The two conditions differ only in whether the lines mentioning the hidden definition are removed | **VERIFIED-LOCAL** | `task.py`, strata `direct` and `occluded` |
| 3 | B04 | Every call asked for sufficiency, a missing list and a confidence in one response | **VERIFIED-LOCAL** | Prompt template recorded verbatim in `results/run.meta.json` |
| 4 | B05 | Easy F1 0.552 and sensitivity 0.939; hard F1 0.180 and sensitivity 0.431; referrers recovered 13.1% | **VERIFIED-LOCAL** | `verify.py --tier qualified`, mean of repository means |
| 5 | B06 | Separating a deficient context from a complete one on confidence alone gives AUC 0.536 | **VERIFIED-LOCAL** | Rank-based AUC over 58 occluded and 40 control confidences |

## Honesty notes

- **Narration is AI-generated** (Kokoro `am_onyx`), disclosed in metadata and spoken in B00.
- **Every figure is first-party.** Nothing is quoted from a paper or reconstructed; the
  underlying run data is committed so each number can be recomputed.
- **Scope is spoken, not buried.** Where a figure rests on one model and one prompt, the
  reel says so.
