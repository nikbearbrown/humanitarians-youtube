# SOURCES — Your Unique Count Is A Guess

## Primary source: this reel's own measurement

`distinct_evidence.py` — seed `20270101`, **numpy only**. No database, no
downloads, no HyperLogLog library.

```bash
python distinct_evidence.py
```

Writes `distinct_results.json`. Every number on screen is read from that file
by `build_sheet.py`; none is typed by hand. Re-running reproduces the file
byte-for-byte.

**HyperLogLog is implemented in the file**, about thirty lines: a splitmix64
mixer used as the hash, a 16,384-register array, the bias-corrected harmonic
mean, and the small-range correction that takes over when too many registers
are still empty. No library is doing the interesting part, so the estimator's
behaviour can be checked rather than trusted.

What it measures:

1. Estimate against exact at four scales.
2. The same set, estimated five times, to establish determinism.
3. A true +1.00% day-over-day move, measured 240 times.
4. Register memory against the cheapest possible exact representation.

## Prior work this re-derives rather than cites

The reel cites nothing on screen.

- **HyperLogLog** is Flajolet, Fusy, Gandouet and Meunier (2007), building on
  Durand and Flajolet's LogLog (2003). The estimator here is the plain
  version from that line of work.
- **HyperLogLog++** (Heule, Nunkesser and Hall, 2013) adds a sparse
  representation and an empirical bias-correction table at low cardinality.
  Most production engines use this rather than the plain form. **Not
  implemented and not claimed** — see `FACTCHECK.md`.
- The **0.81% relative error** figure is the standard `1.04/√m` result for
  m = 16,384 registers.

Nothing above was consulted to produce a number.

## Deliberately not used

`SettlingBar` was a GATE L hit and was **declined**. Its documented purpose is
"ONE measurement, redrawn as it settles" — the same day re-read on later days
— which is the argument of `dae-the-numbers-arent-final-yet` (2026-09-18).
This reel's determinism beat is the opposite claim: the number never moves.
Reusing the component would have imported the wrong argument visually. See
`PROMPTS.md`.

## No vendor claims

The reel says "most warehouses" and "check your engine's documentation". It
names no product, no default threshold and no precision setting, because none
of those were verified here.

## Cost

$0.00. Kokoro `am_onyx` locally, Remotion locally, evidence in numpy.
