# Mycroft — Adaptive Model Routing & Inference Gateway

**Fellow:** Simbaremuteuro Chinombe
**Project manager:** Durga Sai Tanmay Sangam
**Sprint:** 18 of 18 — *The check that could not see what was missing*
**Repository:** [nikbearbrown/mycroft](https://github.com/nikbearbrown/mycroft) · pushed to `chinombesimbaremuteuro/adaptive-model-routing`, 27 December 2026

| | |
|---|---|
| Weekly progress folder | [Drive](https://drive.google.com/drive/folders/1lsZbRj89AGCRFOXec6SxIhQNFo0Jt1Ae?usp=sharing) |
| STEM topic folder | [Drive](https://drive.google.com/drive/folders/12F0vXfqPSc_DYILYvGHiRd5PCiYwq_N8?usp=sharing) |
| Commit | [`5dc6d28`](https://github.com/nikbearbrown/mycroft/commit/5dc6d282f2c7de3e183a310997bba1759c6a33a2) · 8 files, +183 / −38 |
| Status | **On the branch, not yet on `main`.** No pull request open at the time of writing |
| The grader | [grading.py](https://github.com/nikbearbrown/mycroft/blob/main/scripts/gateway/bench/grading.py) |
| The fixture contract | [fixtures.py](https://github.com/nikbearbrown/mycroft/blob/main/scripts/gateway/bench/fixtures.py) |
| The tests | [test_report_fixtures.py](https://github.com/nikbearbrown/mycroft/blob/main/scripts/gateway/tests/test_report_fixtures.py) — 304 total |
| Run log | [RUN_LOG.md](https://github.com/nikbearbrown/mycroft/blob/main/logs/RUN_LOG.md) |
| STEM topic write-up | *Disaggregated inference — the second cut* — [REPORT.md](../12252026disaggregated-inference/REPORT.md) · [FRICTIONAL.md](../12252026disaggregated-inference/FRICTIONAL.md) |
| Friction log | [FRICTIONAL.md](FRICTIONAL.md) |
| Slides | [slides.html](slides.html) |

---

## What I set out to do

Sprint 17 built an answer key for `contradiction_report`, the one task type that serves Mycroft's real traffic. It shipped with a known hole, and I held the hole open with a test rather than fixing it.

This sprint closed it — deliberately before the fixture set is frozen, because changing a fixture after freezing means bumping and re-freezing a locked set.

## The defect, in one line

**A list of synonyms and a list of requirements look identical in the answer key, and the grader could only read it one way.**

`grading.value_matches` passed when **any** accepted value appeared. Two of the eleven real requests flag two contradictions each. A report could answer the first fluently, say nothing about the second, and be graded correct.

A wrong value argues with the key. A missing one is silent. That is why it survived a sprint.

## Demonstrated, with no model call

On `report-002` (request FXC, two flagged contradictions), a report that answers only the first:

| check | verdict |
|---|---|
| `required_keys` (shape) | **passed** |
| answer key, any-of (old) | **correct** |
| answer key, all-of (new) | **wrong** — on `flags` |

A report answering both is correct under either key.

## What I did

- `value_matches` now also accepts `{"all": [...]}`, where every entry must appear. A plain list is unchanged any-of.
- `_check_values` validates the new shape and rejects an object carrying any key but `all`.
- The generator emits all-of for `flags`; the 11 fixtures were regenerated.
- Replaced Sprint 17's "the hole exists" test with one asserting it is closed.
- Added the regression test described below.

## The decision worth recording

The clean fix is one line — make the matcher require everything. **That would have been wrong.**

`value_matches` serves two fixture files. `extract-001` lists seven synonyms for `direction` — *up, above, higher, raise, raised, increase, increased* — and a model says exactly one of them. Any-of is not a bug there; it is the point.

Flipping it globally would have started failing all four frozen extraction fixtures and **re-graded Sprint 5's published pass rates in silence**, under a commit message about contradiction reports.

So all-of is opt-in, per field. A new test answers each of the four frozen fixtures with one accepted value per field and asserts all four still grade correct. That test exists specifically to fail if someone has the same clean idea next year.

I audited the other ten multi-entry lists in the fixture set. All are genuine synonym sets. The defect was specific to `flags`, not systemic.

## A test that caught its own blind spot

Changing `flags` from an array to an object broke a test I had not touched — the one checking that difficulty tracks flag count. It read `len(values["flags"])` and silently got **1** for a two-flag fixture, then demanded the fixture be labelled easy.

A true positive: the test was right and the shape moved under it. Shape-reading now lives in one helper.

## Checks run

| | |
|---|---|
| `pytest scripts/gateway/tests -q` | **304 passed** (302 before — one removed, three added) |
| `node scripts/conformance.mjs scripts/gateway` | **88 files, all conform** |
| `bench/run.py --dry-run` | **24 fixtures, frozen 2026-11-09** — unaffected |
| Model calls | **none**; $0.00 |

## What this did not do

All 11 fixtures are still `labeled_by: UNREVIEWED` with no `expected_tier`, unchanged since 20 December. Nothing measures correctness until a named human sets them, and the set cannot be frozen until then.

**This sprint made the answer key stricter. It did not make it usable.**

## Still open

- The 11 labels — the human gate.
- `contra-003` and `extract-004` rulings; `FINDINGS.md` records that **Sprint 8 cannot be decided until these are ruled on**.
- `FINDINGS.md` carries section 16 twice (lines 666 and 707); the first copy's $0.60 contradicts `prices.json`.
- Run log has no entries for sprints **5, 7 and 11**.
- `check_manifest` still has no vocabulary for "being drafted" — logged as a defect, not fixed.
- The Groq API key has not been rotated. Open since 10 September 2026.
