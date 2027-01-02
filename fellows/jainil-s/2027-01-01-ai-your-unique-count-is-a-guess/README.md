# Your Unique Count Is A Guess

**Track:** educational (STEM / AI) · **Week ending:** 2027-01-01 ·
**first of three explainers**

> The estimate is under one percent off. That is not the problem. The problem
> is that it is the *same* wrong number every time you run the query, and that
> a growth figure built from two of them is noise.

Two cuts: 16:9 master at 3840×2160 and 9:16 Short at 2160×3840, both 2:54.5.
**No video files are in this repo.**

## The argument

**1. The estimate is good.** Most warehouses answer `COUNT(DISTINCT)` with
HyperLogLog above a few thousand rows, because exact means holding every
distinct value in memory.

| True | Estimate | Error |
|---|---|---|
| 1,000 | 1,000 | −0.01% |
| 10,000 | 10,082 | +0.81% |
| 100,000 | 100,712 | +0.71% |
| 1,000,000 | 994,566 | −0.54% |

**2. It is the same wrong number every time.** 250,000 true distinct returns
**246,669** — and returns it on all five runs. The estimate is a
deterministic function of the rows, so the error is not a noisy reading that
averages out across a quarter of reporting. It is one fixed answer attached
to that day.

**3. Differences inherit both errors.** A true **+1.00%** day-over-day move,
measured 240 times:

| | |
|---|---|
| mean reported | +0.93% |
| spread | **−1.00% to +3.59%** |
| standard deviation | 0.87% |
| **reported as a decline** | **13.8% of the time** |
| reported as more than double | 9.6% |

Your error bar on the level is under one percent. Your error bar on the
change is the same size as the change.

## Reproduce it

```bash
python distinct_evidence.py
```

Seed `20270101`, numpy only. HyperLogLog is implemented in the file — about
thirty lines — so the estimator can be checked rather than trusted.

## Honesty notes

- **This is the pessimistic case.** The growth experiment uses independent
  user sets per day. Real consecutive days overlap heavily, which correlates
  the errors and would make the real spread narrower.
- **One narration line was corrected before delivery**, from "bigger than the
  change" to "the same size as the change". Recorded in `FACTCHECK.md`.
- **No engine, vendor or default is named**, because none were verified.
- **HyperLogLog++** — sparse mode and empirical bias correction, which most
  production engines use — is not implemented and not claimed.
- **Sketch merging is out of scope.** It is the one operation where the error
  genuinely does partly cancel.
- The 8 MB exact-storage figure is the cheapest possible representation, so
  it **understates** the saving rather than flattering it.

Full ledger in `FACTCHECK.md`, method in `SOURCES.md`, build record in
`FRICTIONAL.md`.
