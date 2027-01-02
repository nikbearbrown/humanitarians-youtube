# FACTCHECK — Your Split Isn't Fifty-Fifty

Every claim that reaches the screen or the narration, with its verdict and
its source.

Primary source: `split_evidence.py`, seed `20270102`, numpy only. Bucketing
uses a splitmix64 mixer over the user id combined with an experiment salt.
Re-running reproduces `split_results.json` byte-for-byte.

---

## 1. Size imbalance, 400 experiments at each size

| Users | Mean imbalance | p95 | Worst | Over 1% |
|---|---|---|---|---|
| 1,000 | 2.54% | 6.40% | 10.40% | **75.2%** of runs |
| 10,000 | 0.76% | 1.82% | 2.84% | 28.5% |
| 100,000 | 0.24% | 0.58% | 0.97% | **0.0%** |

| Claim | Verdict |
|---|---|
| Three quarters of runs at 1,000 users exceed 1% imbalance | **Measured** |
| The worst was off by ten percent | **Measured** — 10.40% |
| At 100,000 it essentially never happens | **Measured** — 0.0% of 400 runs |
| The hash is working correctly throughout | **True by construction** — the same mixer produces all three rows |

## 2. An unsalted hash reuses the split

| Claim | Verdict |
|---|---|
| Unsalted: 100.0% of users in the same arm across two experiments | **Measured** |
| Salted: 50.0% | **Measured** |
| Expected if independent: 50% | **Arithmetic** |

**100.0% is exact, not rounded.** With no salt the hash input is identical
across experiments, so the output is identical; every user is in the same arm
by construction. The measurement confirms the implementation rather than
discovering the fact.

## 3. What the reuse costs the next experiment

Simulated: experiment one leaves a lasting **+8%** lift on whoever it
treated. Experiment two's true effect is **+5%**.

| Measured on | Result |
|---|---|
| A fresh salt | **+5.08%** |
| The same split as experiment one | **+13.37%** |
| Overstatement | 8.37 points, **2.7×** the truth |

| Claim | Verdict |
|---|---|
| The same split inflates a real +5% to +13.37% | **Measured, in this simulation** |
| Nothing in the group sizes reveals it | **True by construction** — the arms are the same size either way; only membership is corrupted |

### The honest limits of that number

- **The +8% carryover is stipulated, not measured from anything.** It is a
  plausible magnitude for a lasting product change and nothing more. The
  *direction* of the bias follows from the construction; the *size* is
  whatever the carryover is in your system.
- **The carryover is modelled as a clean multiplicative lift** on exactly the
  users experiment one treated. Real carryover is messier, decays, and does
  not respect arm boundaries perfectly.
- **The reel says "say experiment one left a lasting eight percent lift"**,
  which flags it as a premise rather than a finding. That framing is
  deliberate.

## What was deliberately cut

- **Sample ratio mismatch as a diagnostic.** Real, widely used, and a
  different argument — this reel's point is that SRM passes while the split
  is corrupted.
- **Any named experimentation platform**, and any claim about which ones
  salt by default.
- **Weak hash functions.** A bad hash produces skewed buckets, which is a
  separate and more obvious failure. Not measured here, not claimed.
- **Network effects and interference between arms.** A different topic,
  still on the candidate list.
- **Any recommended minimum sample size.** No measured basis.

## Assumptions stated rather than hidden

- **Sequential integer user ids.** Real ids are often structured, which can
  interact with a weak hash. The mixer used here is not weak, so this reel
  does not exercise that failure.
- **Two arms, 50/50.** Multi-arm splits inherit the same problem.
- **One carryover effect, one experiment pair.**

## Scope

Synthetic throughout. The reuse result is exact and general; the carryover
magnitude is this simulation's.
