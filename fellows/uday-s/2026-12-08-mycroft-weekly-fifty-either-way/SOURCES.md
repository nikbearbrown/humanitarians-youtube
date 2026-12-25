# SOURCES — Fifty Either Way

Three places: the repository at a named commit, the recipe's own self-test
(run, because it works outside the repo), and a scratch file outside it.

## Primary — the repository (read-only)

| # | Source | Access | Used for |
|---|---|---|---|
| 1 | `D:\Projects\mycroft` @ `2aa82a3`, branch `feat/retail-anxiety-index-week1` | local, read-only (`git show`, `git ls-tree`) | the whole reel |
| 2 | the original n8n workflow's `Signal Aggregator` code node, in quarantined `data/mycroft-main/` | `git show` | **B04** the two fallbacks verbatim; the source of B05's reproduction |
| 3 | `data/raw/retail-investor-anxiety-index/sample/fixture-manifest.json` | `git show` | B06 both corpora, B07 the cascade and the quiet type damage, B08 the defect catalogue |
| 4 | `data/raw/retail-investor-anxiety-index/run-envelope.json` | `git show` | the frozen clock and `live_calls_approved: false` |
| 5 | the defective corpus's truncated file | `git show` → parsed locally | B09 — D01 really is unparseable |
| 6 | `recipes/retail-investor-anxiety-index.md`, Script Locations | `git show` | B09 — 1 of 6 declared steps built |
| 7 | all 97 recipes' Script Locations at `2aa82a3` and its parent | `git show` per file | B09 — the 91 bound on the "82" claim |
| 8 | `logs/RUN_LOG.md` entry for 2026-12-08 | `git show` | B01, B07, B08 |

The workflow in `data/mycroft-main/` is quarantined contributor material. The
commit records that it was opened with the maintainer's explicit permission;
this reel only **reads** it, and nothing in it was edited or executed from its
own location.

## Executed — both checked first

| # | What | Why it was safe |
|---|---|---|
| 9 | `python scripts/tools/retail-investor-anxiety-index-self-test.py` | its docstring states it works in a temp directory outside the repository and writes nothing inside it; every write in the source targets that temp copy. `git status` was checked afterwards and the tree was unchanged. **30/30.** |
| 10 | my own `agg.mjs` — the aggregator's two fallback lines, copied verbatim | a scratch file outside the repository; nothing from mycroft ran |

## Not run, on purpose

- `npm run verify` — conformance compiles Python and leaves `__pycache__`. The
  commit's "passed (1,996 files)" is attributed, not reproduced, and is not
  shown as a figure.
- `snickerdoodle run` and `snickerdoodle gate` — both write.

## Not used

No external source. This is a work report about one commit in one repository.
No claim is made about Reddit, about any real ticker, or about any real
investor sentiment: **every post in the corpus is invented**, and its tickers
are the fictional FAKEA–FAKEE.
