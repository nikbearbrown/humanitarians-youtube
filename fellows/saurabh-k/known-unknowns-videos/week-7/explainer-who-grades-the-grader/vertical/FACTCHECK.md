# FACTCHECK — hai-who-grades-the-grader

Status: **GATE F — drafted 2026-12-04, references added 2026-12-20. 6 rows VERIFIED-LOCAL,
1 row TEXTBOOK-CITED, 2 rows ARGUMENT. No row is left uncited.**

Verdicts: **VERIFIED-LOCAL** — checked against my own run. **TEXTBOOK-CITED** — a standard
definition carrying the named reference it matches, checked for author, title, journal, volume
and pages; the wording on screen is mine, not a quotation. **ARGUMENT** — reasoning, not a
measurement.

| # | Beat | Claim (as spoken / shown) | Verdict | Source / derivation | Fix if needed |
|---|---|---|---|---|---|
| 1 | B01 | The same set of answers scored F1 0.163 at one matching setting and 0.000 at another | **VERIFIED-LOCAL** | `verify.py --baseline B0-lexical` at the `symbol` and `qualified` tiers, direct stratum | Recompute if the task set changes |
| 2 | B02 | A grader must decide whether free-text and an exact identifier refer to the same thing | ARGUMENT | Description of the problem, not a measured claim | Keep as framing |
| 3 | B03 | If the marking rule moves a score more than the systems differ, the result is about the rule | ARGUMENT | Reasoning. No survey of published benchmarks is claimed and none is spoken | Do not attach a citation implying measurement |
| 4 | B04 | Definitions of ground truth, matcher, precision, false positive | TEXTBOOK-CITED | Manning, C. D., Raghavan, P. and Schutze, H. (2008), Introduction to Information Retrieval, Cambridge University Press, ch. 8 — precision is tp/(tp + fp), a false positive being a retrieved item that is not relevant | — |
| 5 | B05 | Test statements were generated mechanically from the repositories, not hand-written | **VERIFIED-LOCAL** | `matcher_eval.py` builds each family from the repository's own definition list | — |
| 6 | B06 | Correct-in-prose: strict 0.000, loose 1.000. Wrong-but-same-name: strict 0.000, loose 1.000. Correct-without-the-name: 0.000 at both. Unrelated control: 0.003 | **VERIFIED-LOCAL** | `matcher_eval.py` acceptance table over 1,149 withheld definitions | Recompute if the families change |
| 7 | B07 | Share of right answers whose short name is not unique: flask 0.253, requests 0.222, click 0.142, black 0.099, jinja 0.066 | **VERIFIED-LOCAL** | Counted over the withheld items in the direct, deep and leaf task sets | — |
| 8 | B07 | `__init__` appears 52 times in one repository; 4,815 definitions counted in total | **VERIFIED-LOCAL** | Collision census in `matcher_eval.py`; jinja is the repository with 52 | — |
| 9 | B08 | Constraining answers to exact identifiers makes the two settings agree to three decimals | **VERIFIED-LOCAL** | Part 4: model results scored at `exact` and `qualified` are identical in every repository and both strata | — |

## Honesty notes

- **Narration is AI-generated** (Kokoro `am_onyx`), disclosed in B00.
- **The unrelated control is in the reel, not just the file.** B06 shows 0.003, which is what
  tells a viewer the matcher is not simply accepting everything.
- **The 0.163 and 0.000 come from a non-reasoning baseline**, not from a model. That makes
  them a property of the grader, which is the point of the reel.
