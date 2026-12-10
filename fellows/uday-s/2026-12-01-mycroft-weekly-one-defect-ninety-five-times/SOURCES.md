# SOURCES — One Defect, Ninety-Five Times

Three places: the repository at a named commit, the repository's own read-only
checker, and a scratch folder outside it.

## Primary — the repository (read-only)

| # | Source | Access | Used for |
|---|---|---|---|
| 1 | `D:\Projects\mycroft` @ `3afab8c`, branch `feat/check-gate-tests-that-cannot-fail` | local, read-only (`git show`, `git ls-tree`) | the whole reel |
| 2 | `scripts/snickerdoodle.mjs` @ `3afab8c` | `git show` | B04 the four shapes verbatim; establishing that both writes live in `cmdGate` |
| 3 | the commit message of `3afab8c` | `git log -1` | B01, B06, B07, and the claim B08 corrects |
| 4 | all 97 recipes' `## Phase Gates` sections @ `3afab8c` | `git show` per file | the independent recount |
| 5 | `package.json` @ `3afab8c` | `git show` | B09 — `npm run verify` contents and the `\|\| true` script |
| 6 | RUN_LOG entries for both promotions | `git show` | B07 — why the statuses stand |

## The repository's own checker — run, because it only reads

| # | What | Why it was safe |
|---|---|---|
| 7 | `node scripts/snickerdoodle.mjs check --all` | its only `mkdirSync`/`writeFileSync` calls are inside `cmdGate`; `check` reads and prints. Source read before running. |
| 8 | `snickerdoodle check <recipe>` per recipe | same, used for the per-kind defect tally |

## Independent reimplementation

| # | What | Used for |
|---|---|---|
| 9 | the four shapes rewritten **in Python from the commit's prose**, run over the same 97 recipes read out of git | **B08** — the 473 figure and its 95 / 95 / 188 / 95 split, arrived at without running their detector |

## Reproduction — a scratch folder, outside the repository

| # | What | Used for |
|---|---|---|
| 10 | `find … -exec python -m json.tool {} \;` versus `{} +` over a folder with one deliberately invalid JSON file | B05 — exit 0 versus exit 1 |
| 11 | `test -f agent-[DATE].json` unquoted, beside a real dated file, then with `agent-D.json` created | B05 — the one-character class |
| 12 | the detector's 7 "left alone" cases and 4 broken shapes, plus two boundary probes of my own | FACTCHECK — the latent `[TODO]` trap |

Fixtures were written to the session scratchpad. Nothing was written into
`D:\Projects\mycroft`.

## Not run, on purpose

- `npm run verify` — conformance compiles Python and leaves `__pycache__`. The
  commit's claim that it passes is attributed, not reproduced, and is not shown
  as a figure.
- `snickerdoodle gate` and `snickerdoodle run` — both write.

## Not used

No external source. This is a work report about one commit in one repository.
