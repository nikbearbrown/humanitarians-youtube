# FACTCHECK — hai-ku-week-one

Status: **GATE F — drafted 2026-12-05. 4 rows VERIFIED-LOCAL, 1 ARGUMENT.**

**VERIFIED-LOCAL** — checked against first-party evidence from my own run, reproducible by
re-running the named script. **ARGUMENT** — reasoning, not a measurement; never narrated as
a cited fact.

| # | Beat | Claim (as spoken / shown) | Verdict | Source / derivation |
|---|---|---|---|---|
| 1 | B01 | The first version reported 0.91 in-repo coverage; the honest figure was 0.328 | **VERIFIED-LOCAL** | Recorded in PART_1_RESULTS.md Result 1; the filter discarded 1,098 `self.x` references in Flask |
| 2 | B02 | A dependency closure is the transitive set of in-repo definitions a seed references | **VERIFIED-LOCAL** | Implemented in `tools/closure.py` |
| 3 | B04 | coverage = internal / (internal + unresolved), and a closure below the bar is discarded | **VERIFIED-LOCAL** | The literal expression in `closure.py` |
| 4 | B05 | Coverage per repository, syntax then with inference: flask 0.469/0.790, requests 0.449/0.788, click 0.542/0.920, jinja 0.524/0.852, black 0.555/0.877 | **VERIFIED-LOCAL** | Whole-repo audit across the five pinned repositories; reproduced by the Part 2 census within 0.003 |
| 5 | B06 | A measuring tool that overstates itself is worse than none | ARGUMENT | Reasoning, not a measurement |

## Honesty notes

- **Narration is AI-generated** (Kokoro `am_onyx`), disclosed in metadata and spoken in B00.
- **Every figure is first-party.** Nothing is quoted from a paper or reconstructed; the
  underlying run data is committed so each number can be recomputed.
- **Scope is spoken, not buried.** Where a figure rests on one model and one prompt, the
  reel says so.
