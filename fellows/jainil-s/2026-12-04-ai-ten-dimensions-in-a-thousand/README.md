# Ten Dimensions In A Thousand

**Track:** educational (STEM / AI) · **Week ending:** 2026-12-04

> Your vectors have a thousand columns. How many dimensions they actually
> occupy is a different number — usually a much smaller one — and that is the
> number that decides whether similarity search still works.

Two cuts delivered separately: a 16:9 master at 3840×2160 and a 9:16 Short at
2160×3840, both 2:21. **No video files are in this repo** — this is the record
of how they were built and why each claim holds.

## The argument

Everybody quotes the curse of dimensionality: past a few hundred dimensions,
every point sits about the same distance from every other, so nearest-neighbour
search stops meaning anything.

It is true. Measured on 2,000 uniformly random points, using
`nearest / farthest` — how close a query's nearest neighbour is to being its
farthest:

| Columns | nearest / farthest |
|---|---|
| 2 | **1.1%** |
| 10 | 24.2% |
| 50 | 57.6% |
| 100 | 68.2% |
| 500 | 84.3% |
| 1000 | **88.7%** |

At 89%, your best match and your worst match have nearly converged.

**But uniformly random is the worst thing data can be**, and an encoder does
not produce it. Real embeddings sit on a far thinner surface inside the space.

So: fix the storage at **512 columns**, keep the index and the query identical,
and vary only how many dimensions the data *actually* occupies.

| True dimensions (all in 512 columns) | nearest / farthest |
|---|---|
| 2 | 31.7% |
| 5 | 39.1% |
| **10** | **45.3%** |
| 25 | 60.8% |
| 50 | 69.3% |
| 200 | 80.0% |
| **512** | **83.2%** |

Same schema. Same index. Same query. The column count never moved. What moved
is how much of the space the data uses.

**So measure that number instead.** The two-NN estimator recovers it from the
vectors alone, with no labels: take each point's first two neighbours, take
the ratio of those distances, and the slope of that distribution is the
dimension. Ten lines of numpy.

| True | Estimate |
|---|---|
| 5 | 5.1 |
| 10 | **9.8** |
| 25 | 21.3 |
| 50 | 31.8 |
| 200 | 72.1 |

It drifts low as the true dimension climbs, and inflates at the very bottom
(a true 2 returns 3.4, because the noise floor is itself dimensions). Treat it
as an order of magnitude — which is exactly the decision being made.

## Reproduce it

```bash
python dimension_evidence.py
```

Seed `20261204`, **numpy only** — distances, the random-subspace embedding and
the estimator are about forty lines between them. Seconds to run.

## Beats

| # | Act | Scene | What it does |
|---|---|---|---|
| B00 | ASK | `ClaudeComposerAsk` | 1536 is the column count, not the dimension count |
| B01 | BLUF | `BrutalistHesitantWriter` | types **dimensions**, deletes it, types **columns** |
| B02 | SETUP | `ClaudeBarChart` | The famous result, measured: 1.1% → 88.7% |
| B03 | BODY | `CardSet` | Two datasets, both 512 columns, different truths |
| B04 | BODY | `ClaudeBarChart` | 31.7% → 83.2% at identical storage |
| B05 | LAND | `StageRail` | The estimator, and what it is good for |
| B06 | HANDOFF | `ClaudeComposerAsk` | Measure your own vectors |
| B07 | OUTRO | `HaiTitleOutro` | Title restate · @HumanitariansAI |

## Built for this reel

**Nothing.**

## Honesty notes

- **The metric was swapped for legibility, and the reel says which one it is.**
  The literature's contrast ratio spans 136 down to 0.13 over this sweep and
  cannot be drawn on one linear axis. `nearest / farthest` is the same
  measurement bounded 0–1. Not a flattering choice — a rearrangement.
- **Two candidate "what it costs you" beats were built and thrown away.**
  Query-perturbation stability came back non-monotonic (92% / 97% / 86%), and
  int8 quantisation barely moved recall (99.1% → 98.3%). I expected one to be
  there. Neither was, so the reel claims no practical cost it could not
  measure. Both are in `FACTCHECK.md`.
- **The estimator's limits are on screen, not in a footnote.** It drifts low
  above about 25 dimensions and inflates below about 5. The reel says so and
  calls it an order of magnitude.
- **The curse is confirmed, not debunked.** B02 measures it honestly on the
  worst-case data. The reel's job is to put the result back in its box, not to
  deny it.
- **No recommended threshold.** There is no measured basis here for "below X
  you are fine", so none is offered.
- **Scope.** Linear subspaces with a small noise floor, not curved manifolds;
  synthetic data, not a real encoder. The mechanism is general; the exact
  percentages are this construction's.

Full ledger in `FACTCHECK.md`, method and prior work in `SOURCES.md`, build
record in `FRICTIONAL.md`.
