# It Only Happens At Scale

**Track:** educational (STEM / AI) · **Week ending:** 2026-12-25

> The bug did not start happening at scale. It was always there at the same
> rate, and your test was never big enough to meet it. A clean run on a
> thousand rows is compatible with about twelve hundred failures a week.

Two cuts delivered separately: a 16:9 master at 3840×2160 (2:46.6) and a 9:16
Short at 2160×3840 (2:51.1). **No video files are in this repo** — this is the
record of how they were built and why each claim holds.

## The argument

### 1. Can the test even meet the defect?

A defect firing once in 10,000 rows. `P(at least one) = 1 - (1-p)^n`:

| Test rows | Chance you see it at all | Expected count |
|---|---|---|
| 100 | 1.0% | 0.01 |
| **1,000** | **9.5%** | 0.10 |
| 5,000 | 39.3% | 0.50 |
| 10,000 | 63.2% | 1.00 |
| 30,000 | 95.0% | 3.00 |

Ten thousand rows is a coin flip. Thirty thousand before you are 95% likely
to meet it once.

### 2. Why it reads as "only at scale"

Same code, same rate, counted at two volumes:

| Test rows | Expected in test | Expected in one week (400,000 rows) |
|---|---|---|
| 100 | 0.01 | 40 |
| 1,000 | 0.10 | 40 |
| 30,000 | 3.00 | 40 |

Nothing about the defect changes between those columns. Only how many rows
walk past it.

### 3. What a clean run actually rules out

This is the part almost nobody computes. After *n* trials with **zero**
observed failures, the 95% upper bound on the rate is `1 - 0.05^(1/n)` — the
familiar `3/n` is its approximation.

| Clean rows | Rate still possible | Failures/week at 400,000 rows |
|---|---|---|
| 100 | 1 in 34 | **11,805** |
| **1,000** | **1 in 334** | **1,196** |
| 5,000 | 1 in 1,670 | 240 |
| 10,000 | 1 in 3,339 | 120 |
| 30,000 | 1 in 10,015 | 40 |

**A thousand clean test rows is compatible with twelve hundred failures a
week.** Not one in a thousand — one in 334, because zero out of a thousand is
a perfectly ordinary outcome for a defect that common.

### 4. So size the test, or stop claiming absence

Rows needed for 95% confidence of one sighting, which is roughly `3/p`:

| Defect rate | Rows |
|---|---|
| 1 in 100 | 298 |
| 1 in 1,000 | 2,994 |
| 1 in 10,000 | 29,956 |
| 1 in 100,000 | 299,572 |

If you cannot run a test that big, report the **bound** rather than the clean
run. "We have ruled out anything worse than 1 in 334" is a result. A green
tick is not.

## Reproduce it

```bash
python rare_event_evidence.py
```

Seed `20261225`, **numpy only**. Every figure is computed in closed form and
confirmed by **200,000 simulated runs**; worst disagreement **0.0006**.
Re-running reproduces `rare_event_results.json` byte-for-byte.

## Beats

| # | Act | Scene | What it does |
|---|---|---|---|
| B00 | ASK | `ClaudeComposerAsk` | Clean on 1,000 rows, down in production the same afternoon |
| B01 | BLUF | `BrutalistHesitantWriter` | types **fine**, deletes it, types **untested** |
| B02 | SETUP | `ClaudeBarChart` | Can the test meet it: 1.0% → 95.0% |
| B03 | BODY | `PairedBars` | 0.01 against a constant 40. The phrase, explained |
| B04 | BODY | `CardSet` | The rule of three. The reel exists for this beat |
| B05 | LAND | `StageRail` | Name the rate · size the test · or report the bound |
| B06 | HANDOFF | `ClaudeComposerAsk` | Divide three by your last test's row count |
| B07 | OUTRO | `HaiTitleOutro` | Title restate · @HumanitariansAI |

## Built for this reel

**Nothing.** `RareEventGrid` was a GATE L hit and was **declined** — its
`truePositives`/`falsePositives` props carry the base-rate framing of the
2026-09-18 reel, which this one is deliberately staying clear of.

## Not the 2026-09-18 reel

`ai-accuracy-is-lying-to-you` was precision and recall on a rare **positive
class** — a classifier evaluation problem. This is **detection by sampling**:
whether a test of *n* rows meets a defect of rate *p* at all. No classifier
appears here and nothing is trained. The adjacency was identified before
authoring and kept clear on purpose.

## Honesty notes

- **Failures are assumed independent.** Real defects cluster — one bad shard,
  one malformed upstream batch. Clustering makes a small sample **less**
  representative, so these numbers are the optimistic case.
- **The test rows are assumed drawn like production.** A curated happy-path
  fixture detects less than anything in this table.
- **400,000 rows a week is stipulated**, not measured from any real system.
  Every per-week figure scales linearly with it.
- **"Most test fixtures are a few hundred rows" is an assertion about
  practice**, not a measurement, and no number depends on it.
- **No recommended test size.** The reel's position is that the number
  follows from a rate you have to name first.
- **Nothing here is about fixing the bug.** It is a measurement argument.
- **Coverage is a different argument** and is not conflated with this one.

Full ledger in `FACTCHECK.md`, method and prior work in `SOURCES.md`, build
record in `FRICTIONAL.md`.
