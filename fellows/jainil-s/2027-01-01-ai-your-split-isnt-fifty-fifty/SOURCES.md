# SOURCES — Your Split Isn't Fifty-Fifty

## Primary source: this reel's own measurement

`split_evidence.py` — seed `20270102`, **numpy only**, no downloads.

```bash
python split_evidence.py
```

Writes `split_results.json`. Every number on screen is read from that file by
`build_sheet.py`. Re-running reproduces it byte-for-byte.

What it measures:

1. Group-size imbalance across 400 experiments at each of three cohort sizes.
2. Cross-experiment arm overlap, salted and unsalted.
3. The measured effect of a second experiment, on a fresh split and on a
   reused one, when the first experiment left a lasting lift behind.

The bucketing function is four lines and is in the file, so the "bug" can be
read rather than taken on trust:

```python
keyed = user_ids * PRIME + salt
return splitmix64(keyed) & 1
```

With `salt = 0` for every experiment, the input never changes.

## Prior work this re-derives rather than cites

The reel cites nothing on screen.

- **Sample ratio mismatch** as an experiment health check is standard
  practice across the industry literature; this reel's first beat is a
  measurement of why SRM alarms fire at low traffic even when nothing is
  wrong.
- **Carryover and re-randomisation** between sequential experiments is a
  known hazard in online experimentation. Re-randomising per experiment is
  the standard remedy and is what the reel recommends.
- **splitmix64** is a standard 64-bit mixing function, used here only as a
  fast deterministic hash.

Nothing above was consulted to produce a number.

## Not the 2026-11-06 reel

`ai-significant-on-tuesday` was about **when you look** at an experiment —
repeated significance testing and optional stopping. This reel is about
**who is in which arm**, and never touches analysis timing. No overlap beyond
both being about A/B tests.

## Cost

$0.00. Kokoro `am_onyx` locally, Remotion locally, evidence in numpy.
