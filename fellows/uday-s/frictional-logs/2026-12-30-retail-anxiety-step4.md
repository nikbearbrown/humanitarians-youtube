# Frictional log — Retail Investor Anxiety Index, step 4 (transform and quality check)

**Date:** 2026-12-30 · **Branch:** `feat/retail-anxiety-index-step4` (off main cb8c020; step 3 merged)

## What was tried

Rebuild the original's cleaning nodes 1A and 1B exactly, and report every problem they hide.

## Where the work resisted

- **"Exactly" needed something to be exact against.** Describing the original from its code is
  a claim. Asked the maintainer how to keep a reference of the original's own output; they chose
  to commit the generator too. It reads only the one permitted quarantined file and records its
  SHA-256, and the self-test checks that hash against step 1's.
- **Two runs of the original had to agree before either was trusted.** The new generator and the
  week-1 scratch harness were written separately; their counts and scores match exactly.
- **JavaScript and Python disagree in small places.** `typeof x === 'number'` excludes booleans;
  `\b` is ASCII-only; `x || fallback` treats '' like null; a Set keeps insertion order. Each was
  ported deliberately. One remains, `trim` stripping U+FEFF, documented rather than handled because
  no fixture exercises it.
- **The order the forums are merged in matters.** Sorting the files alphabetically would reorder
  every record. Read it from the workflow's own connections (Merge v3, inputs 0/1/2).
- **1B throws away the dates.** The stale and future-timestamp checks had to run on the posts
  before 1B, or there would be nothing to check.
- **The tempting improvement was the wrong one.** Deduplicating the id-less pair would make the
  index better and the port wrong. Kept the original's behaviour and flagged it; what to do with
  flagged posts is step 5's decision, made in the open. The mutation run proved the point: that
  "improvement" fails parity immediately.

## What was done

Step 4 with post-for-post parity on both sets, eight planted defects caught, 34 new self-test
checks (114/114), 8/8 planted bugs caught by name, everything rerun byte-identical.

## What was learned

**Parity is what makes "flag, don't fix" safe.** Without a reference, every judgement call about
the original is invisible. With one, any divergence — well-meant or not — shows up immediately.
