# Frictional log — teaching check to see gates that cannot fail

**Date:** 2026-12-01 · **Branch:** `feat/check-gate-tests-that-cannot-fail`

## What was tried

Add a rule to `snickerdoodle check` that reports gate tests which cannot do their job.

## Where the work resisted

- **"Cannot fail" turned out to be two problems.** Three shapes always pass; `[DATE]`
  always fails, because the shell reads it as a one-character pattern. Lumping them
  together would have described gate 6 backwards. Two finding kinds.
- **My own test expectation was wrong, and the detector was right.** I wrote a case
  expecting a fallback search for `approved_for_live_action` in its own recipe to be fine.
  It is not: any fixed string a gate test searches its own recipe for matches the test's
  own line. Every fixed-string self-search can't fail. Only a regex that cannot match its
  own command text (anchored with `^`) escapes. Corrected the case and wrote it into the
  code comment.
- **The jump from 15 to 494 defects could read as alarming.** It is one defect copied 95
  times, and `check` already reports a finding in nearly every recipe as "one template-wide
  defect". The number is honest; the reading is in the table.
- **It flagged my own promoted recipe.** market-sentiment gates 1, 3 and 6 were never fixed;
  in October I only rewrote 4 and 5. The detector passing over those two real tests is the
  best evidence it distinguishes real from fake.

## What was done

One function, one call site, no recipe edited. 15/15 detector cases; verify passes; nothing
automated runs `check`, so no build can break.

## What was learned

**Test the negative cases harder than the positive ones.** Catching the four shapes was
easy. What makes the rule trustworthy is the eight correct tests it leaves alone.
