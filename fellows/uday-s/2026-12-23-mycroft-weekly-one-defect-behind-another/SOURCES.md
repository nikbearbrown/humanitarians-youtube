# SOURCES — One Defect Behind Another

Two places: the repository at a named commit, and its own self-test, run
because it works outside the tree. No external source.

## Primary — the repository (read-only)

| # | Source | Access | Used for |
|---|---|---|---|
| 1 | `D:\Projects\mycroft` @ `5cbdda6`, branch `feat/retail-anxiety-index-step3` | local, read-only (`git show`, `git ls-tree`) | the whole reel |
| 2 | `data/raw/retail-investor-anxiety-index/sample/fixture-manifest.json` | `git show` | **B05** — the catalogue, to confirm exactly five defects are assigned to step 3 |
| 3 | `data/verified/retail-investor-anxiety-index/runs/sample-001-defective/*.json` | `git show` | **B04, B06** the `row_withheld` flags; **B05** the locators; **B08** the `"1.2k"` string |
| 4 | `data/verified/.../sample-001-clean/*.json` | `git show` | B07 the clean totals; B08 the verbatim comparison |
| 5 | `data/verified/.../validate-audit.md` (both sets) | `git show` | **B07** "Their absence above is not a finding."; the pass disclaimer |
| 6 | `data/raw/retail-investor-anxiety-index/runs/sample-001-clean/*.json` | `git show` | B08 — the raw side of the verbatim comparison |
| 7 | `recipes/retail-investor-anxiety-index.md` — Script Locations | `git show` | 3 of 6 steps built |
| 8 | `logs/RUN_LOG.md` entry for 2026-12-23 | `git show` | B01, B06, B07 |

## Executed — checked first

| # | What | Why it was safe |
|---|---|---|
| 9 | `python scripts/tools/retail-investor-anxiety-index-self-test.py` | its docstring states it works in a temp directory outside the repository; `git status` checked clean afterwards. **80/80.** |

## Computed here

| # | What | Used for |
|---|---|---|
| 10 | a field-for-field comparison of all 24 promoted clean-set posts against the raw ingested posts | B08 — 0 differences |
| 11 | a tally of the manifest's `expected_detection.step` values | B05 — exactly five at step 3 |

## Not run, on purpose

- `npm run verify` — compiles Python, would leave `__pycache__`.
- **The mutation run** (seven planted bugs, all caught) — would mean writing a
  mutated copy of the step into the tree.
- `snickerdoodle run`, `snickerdoodle gate` — both write.

Both unreproduced claims are attributed on screen in B09.

## Not used

No external source. This is a work report about one commit in one repository.
Every post in the corpus is invented and its tickers are fictional (FAKEA–FAKEE);
no claim is made about Reddit, any real ticker, or any investor sentiment.
