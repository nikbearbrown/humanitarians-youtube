# SOURCES — It Arrives Still Wrong

Three places: the repository at a named commit, the repository's own read-only
tooling, and nothing else. No external source.

## Primary — the repository (read-only)

| # | Source | Access | Used for |
|---|---|---|---|
| 1 | `D:\Projects\mycroft` @ `fc94c49`, branch `feat/retail-anxiety-index-step2` | local, read-only (`git show`, `git ls-tree`) | the whole reel |
| 2 | `data/raw/retail-investor-anxiety-index/runs/sample-001-{clean,defective}/*.json` | `git show` | **B04, B05** the carried listings and the recount fields |
| 3 | `data/raw/retail-investor-anxiety-index/sample/{clean,defective}/*` | `git show` | B05 the fixtures, for the comparison |
| 4 | `.../runs/sample-001-defective/source-check.json` | `git show` | **B06** the ledger; **B07** the credential finding |
| 5 | the original n8n workflow's `Insert to Supabase` node, in quarantined `data/mycroft-main/` | `git show` | **B07** the two header lines, confirmed at source |
| 6 | `recipes/retail-investor-anxiety-index.md` — Step Commands, Script Locations | `git show` | the declared flags, and 2 of 6 steps built |
| 7 | `scripts/ingest/retail-investor-anxiety-index-ingest-inputs.py` | `git show` | B09 — the argparse flags |
| 8 | `scripts/snickerdoodle.mjs` @ `fc94c49` | `git show` | B09 — the `PLUMBING` set at line 555 |
| 9 | `logs/RUN_LOG.md` entry for 2026-12-15 | `git show` | B01, B06, B08 |

The workflow in `data/mycroft-main/` is quarantined contributor material. This
reel only reads it; nothing in it was edited or executed.

## Executed — both checked first

| # | What | Why it was safe |
|---|---|---|
| 10 | `python scripts/tools/retail-investor-anxiety-index-self-test.py` | its docstring states it works in a temp directory outside the repository; `git status` checked clean afterwards. **51/51.** |
| 11 | `node scripts/snickerdoodle.mjs check retail-investor-anxiety-index` | read-only; both of the CLI's writes live in `cmdGate`, established in episode 15 |

## Computed here

| # | What | Used for |
|---|---|---|
| 12 | SHA-256 of the fixture and ingested copies of the truncated D01 file | B05 |
| 13 | a field-level comparison of each ingested `records` against its fixture body | B05 |

## Not run, on purpose

- `npm run verify` — conformance compiles Python and leaves `__pycache__`. The
  commit's claim that it passes is attributed and not shown as a figure.
- `snickerdoodle run` and `snickerdoodle gate` — both write.
- The commit's mutation run — reproducing it would mean writing a mutated copy
  of the step. Not done; FACTCHECK records that.

## Not used

No external source. This is a work report about one commit in one repository.
Every post in the corpus is invented and its tickers are fictional (FAKEA–FAKEE);
no claim is made about Reddit, any real ticker, or any investor sentiment.
