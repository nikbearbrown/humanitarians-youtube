# Frictional log — Retail Investor Anxiety Index, step 3 (validate data shape)

**Date:** 2026-12-23 · **Branch:** `feat/retail-anxiety-index-step3` (rebased on main 6130528; step 2 merged)

## What was tried

Build step 3: check the shape of every ingested listing and promote only usable posts into
`data/verified/`.

## Where the work resisted

- **Plan mode ended before I'd finished planning.** The harness exited it mid-exploration. I
  wrote the plan file anyway and stated the one real design decision before building, so the
  CLAUDE.md rule (plan before touching `data/verified/`) was kept in substance.
- **The obvious withholding rule would have hidden a defect.** Withholding every post with a
  missing required field is the market-sentiment pattern. Here it would remove both id-less
  posts, and step 4 could never catch D06 (they are duplicates of each other). The manifest
  already defines a fallback identity for id-less posts, so the rule became: withhold only what
  nothing downstream can use (no record, no data, no title); report everything else and promote.
- **The defective set makes a full run impossible to complete.** Step 3 halts on an unparseable
  file, as the constitution says it must. That is correct, but it means a "completed full sample
  run" for promotion must use an envelope naming only the clean set. Recorded as a later decision
  rather than softened now.
- **One planted bug was my own bug.** The "trust the declared count" mutation referenced a
  variable before it was assigned, so step 3 crashed instead of misbehaving. Counting it as
  caught would have been the same mistake as last week; rewrote it, then it was caught by name.

## What was done

Step 3, 29 new self-test checks graded against the manifest's own catalogue (80/80), 7/7 planted
bugs caught by name, rerun byte-identical, recipe untouched.

## What was learned

**A rule copied from the last pipeline can be wrong for this one.** The withholding rule was
right for market-sentiment and would have silently broken step 4 here. The defect catalogue is
what showed it: D06 is graded at step 4, so step 3 has to let it through.

**Grade against the catalogue, not a copy of it.** The step-3 checks read the manifest's own
expected detections, so if the corpus or the step changes, the test changes with it.
