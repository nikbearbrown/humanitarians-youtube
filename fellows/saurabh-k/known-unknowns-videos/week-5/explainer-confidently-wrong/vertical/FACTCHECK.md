# FACTCHECK — hai-confidently-wrong

Status: **GATE F — drafted 2026-12-04, references added 2026-12-20. 6 rows VERIFIED-LOCAL,
2 rows TEXTBOOK-CITED, 1 row ARGUMENT. No row is left uncited.**

Verdict vocabulary:

- **VERIFIED-LOCAL** — checked against first-party evidence from my own run. Reproducible by
  re-reading the named file or re-running the named script.
- **TEXTBOOK** — a standard definition. Consistent with every source I know, but not quoted
  from one in this session. Confirm against a named reference before publishing.
- **TEXTBOOK-CITED** — a standard definition, now carrying the named reference it matches.
  The reference was checked for author, title, journal, volume and pages; the wording on
  screen is the definition in my own words, not a quotation.
- **ARGUMENT** — reasoning, not a measurement. Must not be narrated as a cited fact.

| # | Beat | Claim (as spoken / shown) | Verdict | Source / derivation | Fix if needed |
|---|---|---|---|---|---|
| 1 | B00, B05 | 58 tasks, each one where the answer was known in advance because a dependency was removed first | **VERIFIED-LOCAL** | `results/resp_occluded.jsonl`, 58 answered responses; the withheld set per task is in the task file `task.py` generates | Re-count from the file if the task set is rebuilt |
| 2 | B02 | A calibrated score means that of everything called 70% likely, about 70 in 100 are right | TEXTBOOK-CITED | Dawid, A. P. (1982), "The Well-Calibrated Bayesian", Journal of the American Statistical Association 77(379), 605-610 — of the events given probability p, a proportion p occur | — |
| 3 | B03 | Confidence scores are used to route, gate and warn | ARGUMENT | Common design practice, asserted as reasoning, not measured. No survey is claimed and none is spoken | Keep as design reasoning — do not add a citation implying measurement |
| 4 | B04 | AUC 0.5 is chance, 1.0 is perfect separation | TEXTBOOK-CITED | Hanley, J. A. and McNeil, B. J. (1982), "The Meaning and Use of the Area under a Receiver Operating Characteristic (ROC) Curve", Radiology 143(1), 29-36 — the area is the probability that a randomly chosen positive outranks a randomly chosen negative, so 0.5 is chance | — |
| 5 | B06 | Mean confidence 0.891 (said sufficient, wrong, n=33) and 0.787 (said insufficient, right, n=25) on the occluded set | **VERIFIED-LOCAL** | Computed from `results/resp_occluded.jsonl` against the occluded task set | Recompute if the run is repeated |
| 6 | B06 | Mean confidence 0.893 (said sufficient, right, n=29) and 0.764 (said insufficient, wrong, n=11) on the controls | **VERIFIED-LOCAL** | Computed from `results/resp_none.jsonl`, 40 answered responses | Recompute if the run is repeated |
| 7 | B07 | The two highest means are both "I have enough" and the two lowest are both "something is missing", regardless of correctness | **VERIFIED-LOCAL** | Direct reading of the four figures in rows 5 and 6 | — |
| 8 | B07 | Separating a deficient context from a sufficient one on confidence alone gives AUC 0.536 | **VERIFIED-LOCAL** | Rank-based AUC over the 58 occluded and 40 control confidences | Recompute if either set changes |
| 9 | B08 | One model, one prompt, no repeat sampling, measured on code only | **VERIFIED-LOCAL** | `results/run.meta.json` records the model, CLI version, flags and prompt template | — |

## Honesty notes

- **Narration is AI-generated** (Kokoro `am_onyx`). Disclosed out loud in B00 and recorded in
  the beat sheet metadata. The voice is not represented as mine.
- **The measurements are first-party.** Every figure in B06 and B07 comes from my own run,
  and the responses behind them are committed, so anyone can recompute rather than trust me.
- **The scope is stated in the reel, not only here.** B08 says out loud that this is one
  model, one prompt, measured once. The reel does not claim a property of language models.
- **A confound I could not remove:** the model was served through the Claude Code CLI, so
  16,069 tokens of harness prompt preceded every task. It is constant across conditions, so
  the comparison in B06 holds. It is not mentioned in the narration because it does not
  affect the within-run contrast; it is recorded in the project write-up.
