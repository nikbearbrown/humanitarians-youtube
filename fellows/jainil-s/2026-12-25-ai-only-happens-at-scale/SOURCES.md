# SOURCES — It Only Happens At Scale

## Primary source: this reel's own measurement

`rare_event_evidence.py` — seed `20261225`, numpy only, no downloads.

```bash
python rare_event_evidence.py
```

Writes `rare_event_results.json`. Every number on screen is read from that
file by `build_sheet.py`; none is typed by hand. Re-running reproduces the
file byte-for-byte.

What it computes, each in closed form and confirmed by 200,000 simulated
runs:

1. `P(at least one) = 1 - (1-p)^n` across test sizes.
2. `n = ln(0.05)/ln(1-p)` — rows needed for 95% confidence of one sighting.
3. **The rule of three**: after *n* clean trials, the 95% upper bound on *p*
   is `1 - 0.05^(1/n)`. Confirmed by checking that a run of *n* rows at
   exactly that rate comes back clean 5% of the time.
4. Expected occurrences at test scale against production scale.

## Prior work this re-derives rather than cites

The reel cites nothing on screen. For the record:

- **The rule of three** is standard in clinical statistics; Hanley and
  Lippman-Hand, *"If nothing goes wrong, is everything all right?"*
  (JAMA, 1983) is the canonical statement. The arithmetic is one line and is
  re-derived here rather than quoted.
- **`1 - (1-p)^n`** is the complement of the binomial zero term. Elementary.
- The **`1 - 1/e ≈ 63.2%`** figure at `n = 1/p` is the familiar limit.

Nothing above was consulted to produce a number. They are listed so a viewer
who wants the literature has it, and so the reel's claim to novelty is
correctly zero. The contribution is that it is measured in front of you in
forty lines, not that it is new.

## Deliberately not used

`RareEventGrid` is in the component library and matched the GATE L search. It
was **declined**: its props are `truePositives` and `falsePositives`, which
carry the base-rate framing of the 2026-09-18 reel. Reusing it would have
imported the argument this reel is staying clear of. Recorded in
`PROMPTS.md`.

## Cost

$0.00. Kokoro `am_onyx` locally, Remotion locally, evidence in numpy.
