# FACTCHECK — hai-what-a-zero-means

Status: **GATE F — drafted 2026-12-04, references added 2026-12-20. 6 rows VERIFIED-LOCAL,
2 rows TEXTBOOK-CITED, 1 row ARGUMENT. No row is left uncited.**

Verdicts: **VERIFIED-LOCAL** — checked against my own run. **TEXTBOOK-CITED** — a standard
definition carrying the named reference it matches, checked for author, title, journal, volume
and pages; the wording on screen is mine, not a quotation. **ARGUMENT** — reasoning, not a
measurement.

| # | Beat | Claim (as spoken / shown) | Verdict | Source / derivation | Fix if needed |
|---|---|---|---|---|---|
| 1 | B00, B06 | 0 of 58 on the hard condition, and 0.000 in every one of five codebases | **VERIFIED-LOCAL** | `results/resp_occluded.jsonl` scored against the occluded task set; per-repository breakdown black 8, click 15, flask 15, jinja 15, requests 5 | Recompute if the run is repeated |
| 2 | B02 | A control is the same test with one thing deliberately changed | TEXTBOOK-CITED | Shadish, W. R., Cook, T. D. and Campbell, D. T. (2002), Experimental and Quasi-Experimental Designs for Generalized Causal Inference, Houghton Mifflin — controls and confounds | — |
| 3 | B03 | A null with a control is a measurement; without one it is an absence | ARGUMENT | Reasoning about interpretation, not a measured claim | Keep as reasoning |
| 4 | B04 | Definitions of null result, control, confound, floor effect | TEXTBOOK-CITED | Everitt, B. S. and Skrondal, A. (2010), The Cambridge Dictionary of Statistics, 4th ed., Cambridge University Press — a floor effect reduces the variation a measure can show by clustering scores at its lower limit; controls and confounds from Shadish, Cook and Campbell (2002), Experimental and Quasi-Experimental Designs for Generalized Causal Inference, Houghton Mifflin | — |
| 5 | B05 | The two conditions differ only in whether the lines mentioning the hidden definition are also removed | **VERIFIED-LOCAL** | `task.py`, strata `direct` and `occluded`; the occluded group is the target plus every definition that refers to it | — |
| 6 | B06 | Easy: F1 0.552, notices a gap 93.9% of the time. Hard: F1 0.180, 43.1% | **VERIFIED-LOCAL** | `verify.py --tier qualified`, mean of repository means; stopping figures against the `none` control set | Recompute if the run is repeated |
| 7 | B07 | The other withheld definitions, which keep call sites elsewhere, are recovered 13.1% of the time while the target is recovered 0% | **VERIFIED-LOCAL** | Split of the occluded responses into target and referrers, per repository | — |
| 8 | B08 | 16,069 tokens of harness prompt preceded every task, constant across both conditions | **VERIFIED-LOCAL** | Two cache-busting probes; recorded in `results/run.meta.json` and checkable from the `tokens` block on any response line | — |
| 9 | B08 | One model, one prompt, no repeat sampling | **VERIFIED-LOCAL** | `results/run.meta.json` | — |

## Honesty notes

- **Narration is AI-generated** (Kokoro `am_onyx`), disclosed in B00.
- **The confound is spoken, not buried.** B08 says the harness figure out loud, including
  that it is constant across conditions so the contrast survives it but single numbers do
  not. An earlier measurement of this as zero was a warm cache and was corrected before the
  run; that correction is in the project work log.
- **The reel does not claim no system can do this.** B08 says one model, one prompt, once.
