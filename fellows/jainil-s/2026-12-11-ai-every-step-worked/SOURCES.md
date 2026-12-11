# SOURCES — Every Step Worked

Week ending 2026-12-11 · `ai-` track.

## Primary evidence — generated here

| File | What it establishes |
|---|---|
| `reliability_evidence.py` | The whole argument: end-to-end success against pipeline length, the per-step reliability a given length demands, and what retries recover once some failures are deterministic |
| `reliability_results.json` | Machine-readable output; the beat sheet is populated **from this file**, never retyped |

**Seed `20261211`**, numpy only, no wall clock.

### Reproduce

```bash
python reliability_evidence.py
```

A few seconds.

## Method, stated plainly

- **Closed form.** `p^n` for n independent steps; `target^(1/n)` for the
  per-step rate a target end-to-end rate demands; and for retries,
  `(1 − q·f)·(1 − (q·(1−f))^(k+1))` where `q = 1−p`, `f` is the share of
  failures permanent for that input, and `k` is retries allowed.
- **Simulation.** Every headline figure is also run as a Monte Carlo — 200,000
  pipelines for the basic curve, 40,000 for the retry grid — and the two are
  printed side by side. Worst disagreement across all of them: 0.0048.

That double computation is the point rather than a flourish. This reel's
argument *is* arithmetic, so a mistake in the algebra would render perfectly,
chart beautifully and be entirely wrong. The simulation is the thing that
would have caught it.

## Prior work this is consistent with

The reel derives everything from first principles; nothing is cited on screen.

- The compounding-reliability result is elementary probability and appears in
  every treatment of series reliability in systems engineering.
- The transient/permanent split is the standard distinction behind retry
  policy design — retries address the first class and are inert against the
  second.

## Not used

No model is called. No real pipeline is instrumented. No published figure for
LLM step reliability is quoted — 99% is a stated assumption on screen, never
a measurement. No latency or cost modelling. See `FACTCHECK.md`, "Claims
considered and cut".
