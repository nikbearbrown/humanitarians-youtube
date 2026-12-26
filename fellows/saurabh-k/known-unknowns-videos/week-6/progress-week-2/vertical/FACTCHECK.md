# FACTCHECK — hai-ku-week-two

Status: **GATE F — drafted 2026-12-05. 3 rows VERIFIED-LOCAL, 1 ARGUMENT.**

**VERIFIED-LOCAL** — checked against first-party evidence from my own run, reproducible by
re-running the named script. **ARGUMENT** — reasoning, not a measurement; never narrated as
a cited fact.

| # | Beat | Claim (as spoken / shown) | Verdict | Source / derivation |
|---|---|---|---|---|
| 1 | B02 | A census of every definition in five repositories, not a sample | **VERIFIED-LOCAL** | `tools/census.py`; 3,263 non-trivial closures |
| 2 | B04 | One CSV row per definition carrying coverage, size and depth | **VERIFIED-LOCAL** | The literal writerow call in `census.py` |
| 3 | B05 | Cliff's delta on closure size: click +0.616, flask +0.189, jinja +0.065, black −0.321, requests −0.549, pooled +0.115 | **VERIFIED-LOCAL** | `tools/bias.py census.csv 0.85`, signed kept-minus-discarded |
| 4 | B06 | A bias in one direction is correctable; one that changes sign is not correctable by a single adjustment | ARGUMENT | Reasoning about what a correction can do |

## Honesty notes

- **Narration is AI-generated** (Kokoro `am_onyx`), disclosed in metadata and spoken in B00.
- **Every figure is first-party.** Nothing is quoted from a paper or reconstructed; the
  underlying run data is committed so each number can be recomputed.
- **Scope is spoken, not buried.** Where a figure rests on one model and one prompt, the
  reel says so.
