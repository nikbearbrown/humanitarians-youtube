# Mycroft — Adaptive Model Routing & Inference Gateway

**Fellow:** Simbaremuteuro Chinombe
**Project manager:** Durga Sai Tanmay Sangam
**Sprint:** 17 of 17 — *The check that said yes to the wrong company*
**Repository:** [nikbearbrown/mycroft](https://github.com/nikbearbrown/mycroft) · merged to `main` in [PR #118](https://github.com/nikbearbrown/mycroft/pull/118), 20 December 2026

| | |
|---|---|
| Weekly progress folder | [Drive](https://drive.google.com/drive/folders/1Gig_HgMelckW8ichDe1VqoIYL-Wi52Kb?usp=sharing) |
| STEM topic folder | [Drive](https://drive.google.com/drive/folders/1q8qv5bCCKaIOVN7ZZCgt50Ro04D7y9Ns?usp=sharing) |
| Pull request | [#118](https://github.com/nikbearbrown/mycroft/pull/118) · 5 files, +411 / −8 · three checks green |
| Commit | [`2aca682`](https://github.com/nikbearbrown/mycroft/commit/2aca68240d415f8961d6f966261300716183938a) |
| The fixtures | [contradiction_report.jsonl](https://github.com/nikbearbrown/mycroft/blob/main/scripts/gateway/bench/fixtures/pending/contradiction_report.jsonl) — 11, derived |
| How they were derived | [make_report_fixtures.py](https://github.com/nikbearbrown/mycroft/blob/main/scripts/gateway/bench/make_report_fixtures.py) |
| The tests | [test_report_fixtures.py](https://github.com/nikbearbrown/mycroft/blob/main/scripts/gateway/tests/test_report_fixtures.py) — 12 added, 302 total |
| Run log | [RUN_LOG.md](https://github.com/nikbearbrown/mycroft/blob/main/logs/RUN_LOG.md) |
| STEM topic write-up | *Sparse attention — most of that matrix is zero* — [REPORT.md](../12182026sparse-attention/REPORT.md) · [FRICTIONAL.md](../12182026sparse-attention/FRICTIONAL.md) |
| Friction log | [FRICTIONAL.md](FRICTIONAL.md) |
| Slides | [slides.html](slides.html) |

---

## What I set out to do

Sprint 16 ended with the tier recommendation suspended, waiting on repeats — 66 more calls, about three cents. Before spending them I checked what the pass rate those repeats would sharpen actually measures.

It passes a report about the wrong company.

## What I did

- Proved the gap with a test, no model call: a well-formed report carrying FXD's ticker, company and resolve id, answering FXA's request, **passes** `required_keys`. The new answer key marks it wrong on three fields.
- Wrote `make_report_fixtures.py`, which derives 11 fixtures from the 11 non-empty handoff requests rather than my typing them, so the key can be re-checked against its sources.
- Added 12 tests, including one that re-reads every source file and re-derives every identity value, and one that holds a known hole open so it cannot be quietly closed.
- Gave `label.py` a `--dir` option so a draft set can be labelled outside the frozen directory.
- Wrote the run-log entry and the design gap it uncovered.

## The finding

Seven task types. Six carry four hand-labelled fixtures each — an answer key, frozen before any model ran on them. The seventh, `contradiction_report`, carried **none**, and it is the only one that serves Mycroft's own real traffic.

So for that task type, "passed" meant four fields were present: `ticker`, `company`, `resolve_id`, `flags`. Not that any value in them was right.

Every pass rate Sprints 14 and 16 compared came from that check. The break-even rule the recommendation turns on — start cheap only if `p_cheap > 56.0%`, against an observed 45.5% — was built on it.

| | `required_keys` | the new answer key |
|---|---|---|
| Right report for FXA | passed | correct |
| Well-formed report about **FXD**, answering FXA | **passed** | **wrong: company, resolve_id, ticker** |

The repeats would have measured the same shape check three more times and reported it to two decimal places.

## What the key checks

11 fixtures, one per non-empty request — 9 with a single flag, 2 with a pair. Of the 16 handoff files on disk, 5 carry no flags and the recipe skips them.

`ticker`, `company` and `resolve_id` are lifted out of each request header by the generator. A test re-reads all 11 source files and re-derives them, so the key is checkable against the thing it came from rather than trusted. No model output was consulted, though runs from 29 November and 14 December exist for all eleven.

## What it still cannot see

`grading.value_matches` passes when **any** accepted value appears. For FXC and FXP — the two requests carrying two flags — the key can confirm the report mentions one flag and cannot require both. A report that answers the first contradiction and drops the second is graded correct.

That is probably the likeliest real failure on this task. It is held open by a test that fails the day someone tightens the grader, so the fix cannot land without these two fixtures being tightened with it.

## The one that nearly went wrong

Putting the drafts in the frozen `fixtures/` directory registered as drift — and `run.py`, `baseline.py` and `judge_run.py` all exit on drift, while `freeze()` refuses to re-lock while labels are unreviewed. Drafting fixtures stopped the whole benchmark with no way out.

My first instinct was to loosen the drift check. That would have been worse: `run.py` scores routing agreement as `routed_tier == expected_tier`, and an unreviewed fixture's `expected_tier` is null. Eleven drafts would have joined the next benchmark run as eleven silent disagreements.

The deadlock was the safe failure. The convenient fix was the dangerous one. The drafts live in `fixtures/pending/`, which `load()` cannot see, and a test pins that.

## Where it stands

- 302 tests pass, up from 290. Conformance clean on 88 files. `run.py --dry-run` still reports its 24 frozen fixtures, unaffected.
- **Nothing measures correctness yet.** All 11 fixtures are `labeled_by: UNREVIEWED` with no `expected_tier`. An answer sheet is generated and waiting.
- A machine derived these. A machine may not label them, and none did.

## Next

Set the 11 labels — the cheapest tier expected to get each right, and which requests are thin enough to deserve `INSUFFICIENT_EVIDENCE`. Then promote the file, re-freeze the set, and run the repeats, which at that point measure correctness instead of shape. Still about three cents.

## Still open

| Item | Since |
|---|---|
| Rotate the Groq API key | 10 Sep 2026 |
| Label the 11 fixtures | 20 Dec 2026 |
| `FINDINGS.md` carries section 16 twice, with conflicting prices | 14 Dec 2026 |
| The two disputed fixtures (`contra-003`, `extract-004`) | 10 Sep 2026 |
| Sprint 5 and Sprint 7 run-log backfill | Sep / Oct 2026 |
