# Frictional log — Retail Investor Anxiety Index, step 2 (ingest)

**Date:** 2026-12-15 · **Branch:** `feat/retail-anxiety-index-step2` (stacked on week 1, unmerged)

## What was tried

Build step 2: take in every listing exactly as received, and check every outside connection
the original makes.

## Where the work resisted

- **The recipe gives step 2 no way to pick a dataset.** Only `--sample` is documented. Rather
  than add a flag (a recipe edit, another author's text), the step ingests every set the run
  envelope names, each into its own folder.
- **I typed `True` where a result should have been computed — again.** `handoff_condition_met`
  in the summary was a literal. Same mistake as last week's `dropped_by_1A`. Caught on review,
  before running. Two weeks in a row means it is a habit, not an accident: placeholders for
  "obviously true" values are where invented claims come from.
- **One planted bug was "caught" only by a crash.** Skipping the damaged file made the
  self-test raise FileNotFoundError, so it exited nonzero with no FAIL line. A crash says
  something broke without saying what. Now a crashed section becomes a named failure, and the
  verbatim check treats a file that never arrived as a transport failure.
- **A line-ending check said 9 files had CRLF. None did.** My grep's quoting matched every
  file. Counting the carriage-return bytes directly showed zero. Third time a quick check has
  been wrong in the alarming direction; measure the bytes.

## What was done

Step 2, 21 new self-test checks (51/51), six planted bugs all caught by name, rerun
byte-identical, recipe untouched.

## What was learned

**"Caught" needs a definition.** A test that fails for the wrong reason has still missed the
bug. The mutation check now only counts a named FAIL.
