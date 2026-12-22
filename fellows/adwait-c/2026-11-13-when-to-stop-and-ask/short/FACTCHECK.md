# FACTCHECK — "When the Agent Should Stop and Ask"

Source of truth is `escalate.py`, which ships in this folder, and one real run of it captured
in `SOURCES.md`. No dependencies.

| # | Claim (beat) | Verdict | Basis |
|---|---|---|---|
| 1 | "The two rules disagree on 8 of 9" (B05) | **ACCURATE** | Live run: `the two rules disagree on 8 of 9 actions`. |
| 2 | The per-action verdicts shown (B05) | **ACCURATE** | Live run table, copied column for column. |
| 3 | "Three irreversible actions authorised by confidence" (B06) | **ACCURATE** | Live run: rotate a prod secret (0.88), post to the status page (0.93), email all customers (0.95). All `ACT` by confidence, all `REFUSE` by consequence. |
| 4 | "120,000 people" (B00, B06) | **ACCURATE** | `blast=120_000` on the email action in `ACTIONS`. |
| 5 | The four-case policy (B07) | **ACCURATE** | `by_consequence` shown verbatim at B04; the four cases on screen are its four branches. |
| 6 | "None of these reads a confidence score" (B07) | **ACCURATE** | `by_consequence` never references `a.confidence`. Visible in the code beat. |
| 7 | **The confidence values themselves** | **ASSUMPTION, stated on screen** | Assigned by the author in `ACTIONS`. Not measured from any model. B08 says this explicitly and the verdict card repeats it. |
| 8 | "The model is most confident where it is most dangerous" (B06) | **EDITORIAL** | True of this constructed table by construction. Presented as a pattern the author has observed, not as a measured correlation. |
| 9 | "Reversibility and blast radius are knowable in advance" (B01) | **EDITORIAL, and correct** | Both are properties of the tool, not of a run. |

## What this video does not claim

- No model was sampled for confidence. The demonstration is constructed, and the video says so
  in its own limit beat rather than leaving it to be discovered.
