# Every Step Worked

**Track:** educational (STEM / AI) · **Week ending:** 2026-12-11

> Every step in your agent pipeline works ninety-nine percent of the time.
> Run a hundred of them and the pipeline works about a third of the time.
> The per-step number was never the number.

Two cuts delivered separately: a 16:9 master at 3840×2160 and a 9:16 Short at
2160×3840, both 2:27. **No video files are in this repo** — this is the record
of how they were built and why each claim holds.

## The argument

A multi-step pipeline — an agent chain, an ETL run, a retrieval-then-rerank-
then-generate stack — succeeds end to end only if **every** step succeeds. If
the steps are independent and each works with probability *p*, the whole thing
works with probability *p<sup>n</sup>*.

That exponent is the entire story, and 99% is a number people say out loud
with pride.

| Steps at 99% each | End to end |
|---|---|
| 5 | 95.1% |
| 20 | 81.8% |
| 50 | 60.5% |
| **100** | **36.6%** |

A hundred steps that each almost never fail gives you a pipeline that fails
**most of the time**.

### Turn it around: what per-step rate do you actually need?

Fix the end-to-end target at 95% and ask what each step has to hit.

| Steps | Required per step | ≈ one failure in |
|---|---|---|
| 5 | 98.98% | 98 |
| **20** | **99.74%** | **390** |
| 50 | 99.90% | 975 |
| **100** | **99.95%** | **1,950** |

Twenty steps at a 95% target demands about one failure in 390 — a rate you
cannot even *observe* without a few thousand runs, let alone certify from a
demo. This is the number that gets skipped, because nobody quotes reliability
this way.

### Per-step rate is a lever with a brutal gear ratio

Twenty steps, varying only the per-step rate:

| Per step | End to end (20 steps) |
|---|---|
| 90% | 12.2% |
| 95% | 35.8% |
| 99% | 81.8% |
| 99.9% | 98.0% |

From 99% to 99.9% — a tenfold reduction in per-step failure — buys you 81.8% →
98.0%. The leverage is real, which is why the engineering effort goes there.

### Retries are the real answer, and they have a ceiling

Retry each failed step up to three times. Whether that rescues you depends
entirely on **what fraction of failures are permanent** — a malformed input, a
missing record, a genuine refusal — rather than transient.

100 steps, 99% per step, up to 3 retries:

| Permanent share of failures | End to end | No retries |
|---|---|---|
| 0% | **100.0%** | 36.6% |
| 25% | 77.9% | 36.6% |
| 50% | 60.6% | 36.6% |
| 75% | 47.1% | 36.6% |
| 100% | **36.6%** | 36.6% |

If every failure is transient, three retries take you from 36.6% to
essentially 100%. If none are, retries buy you **exactly nothing** — the
left-hand column never moves. Real systems live in the middle, and **which
middle you live in is a measurement you have to make**, not a constant you can
look up.

## Reproduce it

```bash
python reliability_evidence.py
```

Seed `20261211`, **numpy only**. Every figure is computed **twice** — once in
closed form, once by Monte Carlo over 200,000 simulated pipeline runs. The
worst disagreement between the two across the whole results file is
**0.0048**, which is sampling noise at that *n*.

## Beats

| # | Act | Scene | What it does |
|---|---|---|---|
| B00 | ASK | `ClaudeComposerAsk` | 99% per step, 100 steps — what is the pipeline's number? |
| B01 | BLUF | `BrutalistHesitantWriter` | types **succeeded**, deletes it, types **failed** |
| B02 | SETUP | `ClaudeBarChart` | 95.1% → 36.6% as the chain gets longer |
| B03 | BODY | `CardSet` | What each step must hit for a 95% target |
| B04 | BODY | `PairedBars` | Retries vs permanent-failure share |
| B05 | LAND | `StageRail` | Count the steps · measure the split · then pick the lever |
| B06 | HANDOFF | `ClaudeComposerAsk` | Count your own steps before you quote a number |
| B07 | OUTRO | `HaiTitleOutro` | Title restate · @HumanitariansAI |

## Built for this reel

**Nothing.**

## Honesty notes

- **Independence is an assumption, and it is the weak one.** *p<sup>n</sup>*
  requires step failures to be independent. Real pipelines have correlated
  failures — one bad upstream record poisons many steps at once, one API
  outage takes out everything that calls it. Correlation makes the
  **distribution** of outcomes worse-tailed; it does not rescue the mean.
  Stated in `FACTCHECK.md`, and the reel does not claim otherwise.
- **Equal per-step rates are a simplification.** Real steps have different
  rates. The exponent argument holds for any mix — the product of unequal
  terms is just a different number — but the single headline figure "99%"
  assumes a uniform chain.
- **Every figure is closed form, confirmed by simulation.** Nothing here is a
  fit or an estimate. The Monte Carlo exists only to catch an algebra error,
  and the maximum disagreement is 0.0048.
- **"About one in 390" and "about one in 1,950" carry the word *about*
  deliberately.** The first draft rounded them to 400 and 2,000, which
  overstates the demand by about 2.5%. Rounding that flatters the argument is
  still rounding that flatters the argument.
- **100.0% at zero permanent failures is a rounding of 99.9999%**, not a
  guarantee. The reel says this out loud rather than leaving a perfect number
  on screen unexplained.
- **No recommended architecture.** There is no measured basis here for "keep
  pipelines under N steps", so none is offered. The reel's prescription is to
  *measure the permanent/transient split*, which is the thing that decides
  which lever works.
- **Scope.** Synthetic and analytic throughout — no real pipeline was
  instrumented. The arithmetic is general; the specific percentages are this
  construction's.

Full ledger in `FACTCHECK.md`, method and prior work in `SOURCES.md`, build
record in `FRICTIONAL.md`.
