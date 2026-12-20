# FACTCHECK — hai-the-average-that-lies

Status: **GATE F — drafted 2026-12-04, references added 2026-12-20. 5 rows VERIFIED-LOCAL,
2 rows TEXTBOOK-CITED, 1 row ARGUMENT. No row is left uncited.**

Verdict vocabulary: **VERIFIED-LOCAL** — checked against first-party evidence from my own
run, reproducible by re-running the named script. **TEXTBOOK** — a standard definition, not
quoted from a named source in this session. **TEXTBOOK-CITED** — a standard definition now
carrying the named reference it matches, checked for author, title, journal, volume and pages;
the wording on screen is mine, not a quotation. **ARGUMENT** — reasoning, not a measurement.

| # | Beat | Claim (as spoken / shown) | Verdict | Source / derivation | Fix if needed |
|---|---|---|---|---|---|
| 1 | B00, B07 | The pooled effect size was +0.115 | **VERIFIED-LOCAL** | `tools/bias.py` over the census of 3,263 closures | Recompute if the census is rebuilt |
| 2 | B02 | An average cannot distinguish "no effect anywhere" from "large effects cancelling" | TEXTBOOK-CITED | Robinson, W. S. (1950), "Ecological Correlations and the Behavior of Individuals", American Sociological Review 15, 351-357 — a correlation over group means can differ from the individual-level one in magnitude and in sign | — |
| 3 | B03 | A bias in one direction can be subtracted out; one that changes sign cannot be corrected by a single adjustment | ARGUMENT | Reasoning about what a correction can do, not a measured result | Keep as reasoning — no citation implying measurement |
| 4 | B04 | Simpson's paradox is the name for a pattern that reverses when the data is split | TEXTBOOK-CITED | Simpson, E. H. (1951), "The Interpretation of Interaction in Contingency Tables", Journal of the Royal Statistical Society Series B 13(2), 238-241 | — |
| 5 | B05 | A census of 3,263 non-trivial closures across five repositories, not a sample | **VERIFIED-LOCAL** | `tools/census.py` output; one row per definition in each repository | Recount if the repositories move commit |
| 6 | B06 | Cliff's delta by repository: click +0.616, flask +0.189, jinja +0.065, black −0.321, requests −0.549 | **VERIFIED-LOCAL** | `tools/bias.py census.csv 0.85`, effect size on closure size, kept minus discarded | Recompute if the bar or the census changes |
| 7 | B06 | Positive means the filter kept the larger cases, negative the smaller | **VERIFIED-LOCAL** | Sign convention is kept-minus-discarded, set in `bias.py` and stated in PART_2_RESULTS.md | — |
| 8 | B08 | Every figure in the project is now reported per repository, with any aggregate an average over repository results | **VERIFIED-LOCAL** | The operating rule recorded in `tools/README.md` and applied in Parts 3 and 4 | — |

## Honesty notes

- **Narration is AI-generated** (Kokoro `am_onyx`), disclosed in B00.
- **Cliff's delta was chosen before the result was known**, because the distributions turned
  out bimodal and a mean would have misled. That choice is recorded in the Part 2 work log,
  not reconstructed afterwards.
- **The reel does not claim the filter is bad.** It claims the pooled summary of it was
  uninterpretable. The filter is still in use, with a second condition added.
