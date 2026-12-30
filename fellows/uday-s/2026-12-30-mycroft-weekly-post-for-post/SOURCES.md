# SOURCES — Post For Post

Two places: the repository at a named commit, and its own self-test, run because
it works outside the tree. No external source.

## Primary — the repository (read-only)

| # | Source | Access | Used for |
|---|---|---|---|
| 1 | `D:\Projects\mycroft` @ `faa9a33`, branch `feat/retail-anxiety-index-step4` | local, read-only (`git show`, `git ls-tree`) | the whole reel |
| 2 | `data/verified/retail-investor-anxiety-index/runs/sample-001-{clean,defective}/quality-check.json` | `git show` | **B04, B05** the verified records and `original_fields`; **B07** the eight reported issues |
| 3 | `data/raw/retail-investor-anxiety-index/sample/original-reference.json` | `git show` | **B05** the original's node-1B output; **B06** the recorded hashes |
| 4 | `scripts/tools/retail-investor-anxiety-index-original-reference.mjs` | `git show` | B06 — what the harness runs |
| 5 | the original n8n workflow in quarantined `data/mycroft-main/` | `git show` | B06 — recomputing its SHA-256 |
| 6 | the six fixture files under `sample/{clean,defective}/` | `git show` | B06 — recomputing their SHA-256s |
| 7 | `data/raw/retail-investor-anxiety-index/sample/fixture-manifest.json` | `git show` | B07 — confirming the step-4 defect set |
| 8 | `recipes/retail-investor-anxiety-index.md` — Script Locations | `git show` | 4 of 6 steps built |
| 9 | `logs/RUN_LOG.md` entry for 2026-12-30 | `git show` | B01, B07, B08 |

The workflow in `data/mycroft-main/` is quarantined contributor material. This
reel only reads it; nothing in it was edited or executed.

## Executed — checked first

| # | What | Why it was safe |
|---|---|---|
| 10 | `python scripts/tools/retail-investor-anxiety-index-self-test.py` | its docstring states it works in a temp directory outside the repository; `git status` checked clean afterwards. **114/114.** |

## Computed here

| # | What | Used for |
|---|---|---|
| 11 | a field-for-field comparison of `verified_records` against the reference's `node_1B` output, on `original_fields`, in order | **B05** — 24/24 and 10/10 |
| 12 | SHA-256 of the workflow file and all six fixtures, recomputed from `git show` | **B06** — 7 of 7 match |
| 13 | a tally of the manifest's `expected_detection.step` values | B07 — exactly eight at step 4 |

## Not run, on purpose

- **The mutation run** (eight planted bugs) — would mean writing a mutated copy
  of the step into the tree.
- `npm run verify` — compiles Python, would leave `__pycache__`.
- `snickerdoodle run`, `snickerdoodle gate` — both write.

Both unreproduced claims are attributed on screen in B08 and B09.

## Not used

No external source. This is a work report about one commit in one repository.
Every post in the corpus is invented and its tickers are fictional (FAKEA–FAKEE);
no claim is made about Reddit, any real ticker, or any investor sentiment.
