# Your Split Isn't Fifty-Fifty

**Track:** educational (STEM / AI) · **Week ending:** 2027-01-01 ·
**second of three explainers**

> Group sizes are the least interesting thing about an A/B split. If the hash
> only ever sees the user id, every experiment you run reuses the same split,
> and that corrupts the next measurement while every health check passes.

Two cuts: 16:9 master at 3840×2160 and 9:16 Short at 2160×3840, both 2:42.3.
**No video files are in this repo.**

## The argument

**1. The check everyone runs.** A perfect hash gives 50/50 plus noise. Over
400 experiments at each size:

| Users | Mean imbalance | Worst | Over 1% |
|---|---|---|---|
| 1,000 | 2.54% | 10.40% | **75.2% of runs** |
| 10,000 | 0.76% | 2.84% | 28.5% |
| 100,000 | 0.24% | 0.97% | **0.0%** |

At low traffic an imbalance is not a bug. It is a hash working correctly.

**2. The check nobody runs.** Across two experiments, what share of users
land in the same arm both times?

| | |
|---|---|
| expected if independent | 50% |
| salted per experiment | **50.0%** |
| **no salt** | **100.0%** |

Exact, not rounded. With no salt the hash input never changes, so neither
does the output.

**3. What that costs.** Experiment one leaves a lasting **+8%** lift on its
treatment group. Experiment two's real effect is **+5%**.

| Measured on | Result |
|---|---|
| a fresh salt | **+5.08%** |
| the same split | **+13.37%** — **2.7× the truth** |

Nothing about the split looks wrong. The sizes still match.

## Reproduce it

```bash
python split_evidence.py
```

Seed `20270102`, numpy only. The bucketing function is four lines and is in
the file, so the bug can be read rather than taken on trust.

## Honesty notes

- **The +8% carryover is stipulated, not measured.** The *direction* of the
  bias follows from the construction; the *size* is whatever yours is. The
  narration says "say experiment one left a lasting eight percent lift"
  rather than presenting it as a finding.
- **Carryover is modelled as a clean multiplicative lift** on exactly the
  users experiment one treated. Real carryover decays and does not respect
  arm boundaries.
- **Not the 2026-11-06 reel.** That was about *when you look* at an
  experiment. This is about *who is in which arm*.
- **Weak hash functions, sample ratio mismatch as a diagnostic, multi-arm
  splits and interference between arms** are all real and all out of scope.
- **No experimentation platform is named**, and no claim is made about which
  ones salt by default.

Full ledger in `FACTCHECK.md`, method in `SOURCES.md`, build record in
`FRICTIONAL.md`.
