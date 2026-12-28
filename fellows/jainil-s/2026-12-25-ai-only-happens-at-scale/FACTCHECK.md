# FACTCHECK — It Only Happens At Scale

Every claim that reaches the screen or the narration, with its verdict and
its source. A claim that cannot be sourced is cut, not softened.

Primary source: `rare_event_evidence.py`, seed `20261225`, numpy only.
Every figure is computed in **closed form** and confirmed by **200,000
simulated runs**; worst disagreement **0.0006**. Re-running reproduces
`rare_event_results.json` byte-for-byte.

---

## What this reel is, and is not, about

**It is about detection by sampling** — whether a test of *n* rows meets a
defect of rate *p* at all, and what zero observed failures rules out.

**It is not the 2026-09-18 argument** (`ai-accuracy-is-lying-to-you`), which
was precision and recall on a rare *positive class* — a classifier evaluation
problem. **It is not the 2026-10-16 argument** (`ai-the-tails-go-first`),
which was rare subpopulations disappearing under recursive training. The
adjacency was identified before authoring and is deliberately kept clear: no
classifier appears here, and nothing is trained.

## Will the test see it at all?

Defect rate 1 in 10,000. `P(at least one) = 1 - (1-p)^n`.

| Test rows | Closed form | Simulated | Expected count |
|---|---|---|---|
| 100 | 1.0% | 1.0% | 0.01 |
| **1,000** | **9.5%** | 9.6% | 0.10 |
| 5,000 | 39.3% | 39.5% | 0.50 |
| 10,000 | 63.2% | 63.3% | 1.00 |
| 30,000 | 95.0% | 95.0% | 3.00 |

| Claim | Verdict |
|---|---|
| 10,000 rows is "just a coin flip" | **Measured** — 63.2%, which is the familiar `1 - 1/e` |
| 30,000 rows for 95% | **Measured** — 95.0% |
| "Most test fixtures are a few hundred rows" | **Not measured. An assertion about practice**, offered as context rather than evidence, and the reel makes no numeric claim from it |

## Rows needed for 95% confidence

| Defect rate | Rows |
|---|---|
| 1 in 100 | 298 |
| 1 in 1,000 | 2,994 |
| 1 in 10,000 | 29,956 |
| 1 in 100,000 | 299,572 |

This is the basis for B05's prescription, **"roughly three divided by the
rate"** — `ln(0.05)/ln(1-p) ≈ 3/p`. Stated as "roughly" because it is an
approximation; the exact values are above and in the results file.

## The rule of three — what a clean run rules out

After *n* trials with **zero** observed events, the 95% upper bound on *p* is
`1 - 0.05^(1/n)`. The familiar `3/n` is its approximation.

| Clean rows | Rate still possible | Per week at 400,000 rows |
|---|---|---|
| 100 | 1 in 34 | 11,805 |
| **1,000** | **1 in 334** | **1,196** |
| 5,000 | 1 in 1,670 | 240 |
| 10,000 | 1 in 3,339 | 120 |
| 30,000 | 1 in 10,015 | 40 |

| Claim | Verdict |
|---|---|
| 1,000 clean rows permits ~1,200 failures a week | **Measured** — 1,196.5 at 400,000 weekly rows |
| "Not one in a thousand — one in 334" | **Measured**, and the reason is given on screen: zero out of a thousand is an ordinary outcome at that rate |
| The bound itself is correct | **Confirmed by simulation** — at `p` equal to the bound, n rows come back clean 5.0% of the time, which is what a 95% upper bound means |

**400,000 rows a week is a stipulated figure**, not a measurement of any real
system. It is stated as the scenario's premise, and every per-week number
scales linearly with it.

## What was deliberately cut

- **Any claim about real defect rates in real systems.** None measured.
- **Any claim that a particular test size is enough.** The reel's position is
  that the number depends on a rate you have to name first.
- **Clustered or correlated failures.** The whole analysis assumes each row
  fails independently. Real defects cluster — one malformed upstream batch,
  one bad shard — which makes a small sample *even less* representative. The
  assumption is stated in B-notes and not modelled.
- **Anything about fixing the bug.** This is a measurement argument only.
- **Coverage metrics.** Line and branch coverage are a different and much
  older argument, and conflating them with rate-based sizing would be wrong.

## Assumptions stated rather than hidden

- **Independent, identically distributed failures.** Stated above.
- **The test rows are drawn from the same distribution as production.** If
  the fixture is a curated happy-path sample, the real detection probability
  is lower than anything here — the reel's numbers are the optimistic case.
- **One defect, one rate.** Real systems have many, at many rates.

## Scope

Pure arithmetic plus simulation. Nothing is trained, no system is
instrumented. The mechanism is general; the specific per-week counts depend
on the stipulated 400,000 rows.
