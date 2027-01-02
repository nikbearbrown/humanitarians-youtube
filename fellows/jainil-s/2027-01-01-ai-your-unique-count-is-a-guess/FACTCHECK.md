# FACTCHECK — Your Unique Count Is A Guess

Every claim that reaches the screen or the narration, with its verdict and
its source. A claim that cannot be sourced is cut, not softened.

Primary source: `distinct_evidence.py`, seed `20270101`, numpy only, no
database. HyperLogLog is implemented in the file — splitmix64 hash, register
array, bias-corrected harmonic mean, small-range correction — at precision
p=14, which is 16,384 registers and a theoretical relative error of **0.81%**.
Re-running reproduces `distinct_results.json` byte-for-byte.

---

## The estimate is good. That is the setup, not the argument.

| True distinct | Estimate | Relative error |
|---|---|---|
| 1,000 | 1,000 | −0.01% |
| 10,000 | 10,082 | +0.81% |
| 100,000 | 100,712 | +0.71% |
| 1,000,000 | 994,566 | −0.54% |

| Claim | Verdict |
|---|---|
| Under one percent at every scale tested | **Measured** |
| That is acceptable for most reporting | **Opinion, stated as such** in the narration ("for most reporting is completely acceptable") |

## The error is deterministic

| Claim | Verdict | Source |
|---|---|---|
| 250,000 true distinct returns 246,669 | **Measured** | `determinism.true_distinct`, `five_runs` |
| Five runs return that same number five times | **Measured** | `determinism.all_identical` = true |
| The estimate is a deterministic function of the data | **True by construction** — the registers depend only on the hashed values, and the hash has no random state |
| Therefore the error does not average out over repeated reporting | **Follows from determinism**, and is the reel's central claim |

## Differences inherit both errors

A true **+1.00%** day-over-day move (50,000 → 50,500), measured **240** times
with independently generated user sets:

| Quantity | Value |
|---|---|
| mean reported growth | +0.93% |
| standard deviation | 0.87% |
| range | −1.00% to +3.59% |
| reported a **decline** | **13.8%** of the time |
| reported **more than double** the true move | 9.6% of the time |

| Claim | Verdict |
|---|---|
| The errors on two days do not cancel | **Measured** — the spread above is what a cancelling error would not produce |
| A true growth reads as a decline 13.8% of the time | **Measured** |
| "Your error bar on the change is the same size as the change" | **Measured** — sd 0.87% against a true move of 1.00% |

### One phrase that overstated, and was fixed before delivery

An earlier cut of B04 ended *"your error bar on the change is bigger than
the change."* The measured standard deviation is **0.87%** against a true
move of **1.00%**, so the spread is the *same size as* the change, not bigger
than it.

It was arguable on the full range — the observed spread is 4.6 percentage
points wide around a 1-point signal — but as spoken it invites the reading
"sd is greater than signal", which is not what was measured. The line now
reads **"is the same size as the change"**, the beat was re-recorded and
re-rendered, and the overstatement never reached a delivered cut.

## What the estimate buys

| Claim | Verdict |
|---|---|
| 16,384 registers is 16 KB | **Measured** (one byte per register) |
| Holding a million keys exactly is 8 MB | **Stated** — 8 bytes per 64-bit key, which is a floor, not a real engine's overhead |
| ~488× | **Computed from the two above** |

The 8 MB figure is deliberately the *cheapest possible* exact
representation. A real hash set costs considerably more, so this understates
the saving rather than flattering it.

## What was deliberately cut

- **Any named engine or vendor default.** The reel says "most warehouses"
  and "check your engine's documentation" rather than naming products and
  thresholds it has not verified.
- **HyperLogLog++ and sparse representations.** Real implementations add bias
  correction tables and a sparse mode at low cardinality. Not modelled, not
  claimed.
- **Any recommended precision setting.** No measured basis.
- **Merging sketches across days**, which is the one operation where the
  error genuinely does partly cancel. Out of scope and therefore not claimed
  either way.

## Assumptions stated rather than hidden

- **One precision setting (p=14)** throughout. Engines differ.
- **Independent user sets per day** in the growth experiment. Real
  consecutive days share most of their users, which would *reduce* the
  variance of the difference. **This makes the growth result the pessimistic
  case**, and that is stated here rather than on screen.
- The generated IDs are uniform random in a 2^40 space; real IDs are not.

### The second of those deserves emphasis

Real daily actives overlap heavily day to day. Two overlapping sets share
registers, so their errors are correlated and partly cancel — the real-world
spread on a day-over-day delta would be **narrower** than the 0.87% measured
here. The mechanism and the direction of the argument hold; the magnitude in
a real warehouse would be smaller. The reel does not say this and it should
be read alongside it.

## Scope

Synthetic throughout, one hash, one precision. The mechanism is general; the
percentages are this construction's.
