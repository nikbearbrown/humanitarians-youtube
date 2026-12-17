# Physics Engine: one-time TEST checkpoint

**Date:** 13 Dec 2026 · **Repo:** [`jashshah127/humanitariansai`](https://github.com/jashshah127/humanitariansai), `physics-engine/` ·
**Pull request:** [jashshah127/humanitariansai#26](https://github.com/jashshah127/humanitariansai/pull/26) ·
**Full results:** [`eval/test_checkpoint_2026-12-13.md`](https://github.com/parammadan/humanitariansai/blob/param-engine-cards/physics-engine/eval/test_checkpoint_2026-12-13.md)

## Why

The [DEV measurement](../2026-12-13-dev-measurement/) was run on problems the engine had
been tuned on. This is the one run on the 55 held-out TEST problems nobody had opened, with
the engine frozen first (`d35a658`, tag `engine-freeze-2026-12-13`, 62 cards).

## Result

Same model (`gemini-3.1-flash-lite`, free tier) on both sides, same scorer.

| | Engine | Plain model |
|---|---|---|
| Answered | 5 of 55, all Verified | 55 (49 gradable) |
| Matches the key | 2 of 5 | 33 of 49 (67%) |
| Does not match the key | 3 of 5 | 16 of 49 |

Of the engine's three misses:
- **CM-2210:** 3.19 Hz against a key of "3". The key is rounded to one significant figure,
  and the plain model also gave 3.19.
- **CM-1637, wrong:** the parse dropped a ratio ("the damped frequency is √3/2 of the
  undamped one"), and the engine answered with critical damping: 8 instead of 4.
- **CE-93, wrong question:** the problem asks for energy; the parse asked for inductance,
  and the engine answered that correctly but Verified it.

## What it means

- On unseen problems the engine answers very few (5 of 55), and **2 of its 5 Verified
  answers were wrong**. On DEV, after tuning, it had been 0. That gap is the honest finding.
- Both failures are the parse losing part of the question, in two shapes the safety rules
  don't catch yet: a bare ratio, and a question for one quantity read as another. They are
  written up as next rules to build. They have to be tested on DEV and the battery: TEST
  is now used up.
- The plain model is right two times in three and gives no signal for which.

Credit: the engine, battery and DEV/TEST split build on the team's work (Jash Shah, Atharva
Dalvi, Shailly, Maitry Dave, Harsh Gujarati, Dhruv).
