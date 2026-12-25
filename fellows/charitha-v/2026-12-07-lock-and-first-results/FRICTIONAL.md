# FRICTIONAL: Pre-registration locked and the first confirmatory results

## 2026-12-07: covers Dec 7 – 13, 2026 (written Dec 13, 2026 from the repo record)

**Working on:** Lock the pre-registration, then run E3, the D4 labels, PREDICTOR-WORKS and H5.

**Where it resisted, and what I did:**
- **Two failed pre-lock reviews.** A registry syntax error, a precision gate that blocked DIVERGENT where gaps were largest, a drop rule that biased the null region, and opposite-sign divergences adding up. All fixed before LOCK-OK (b8798f8, 2598ee3).
- **Code scores falsely zero.** An audit found HumanEval+/MBPP+ flags falsely zero. I flagged the verdicts as not citable, then rescored all 43,497 code items twice on an isolated node; the primary decision did not change (6cbd73d, b8d6b0e).
- **Compute.** Jobs hit the 24 h limit and were resumed; the batch queue stalled about 17 h, so the rest ran as 4 h chained jobs.
- **Lock-sequence deviation.** The D4 labels were seen before the PREDICTOR-WORKS analysis code was hashed. Disclosed in D4_RESULTS, the PW addendum and PW_RESULTS (34687df).
- **Confound found after the result.** PREDICTOR-WORKS is explained by model size (partial rho +0.04). Reported as a limit, not hidden (7245a7c).
- **H5 statistic biased.** The triangle inequality keeps the registered ratio below 1 even with no effect. Amended before any H5 data and reported as post-lock (e0bd283, e608b33).

**Claude's contribution, and what I accepted or changed:** Code and documents were written with Claude. Opus ran the three pre-lock reviews (FAIL, FAIL, LOCK-OK); the lock itself waited for my go-ahead. Post-lock audits (reviewer model not named in the repo) found the code-scoring defect, a false 'mixed signs' claim, the E3x letter-collapse problem and the size confound. I approved the H5 amendment.

**Still open:** H5 confirmatory runs in progress before the Dec 14 capacity cut. H6 and the Bayesian comparison not started. G0(c) Hub pins: 4 of 11 by revision. arXiv note not started.

Evidence: [af467ac](https://github.com/GeneralMing/moe-causal-atlas/commit/af467ac) · [213b219](https://github.com/GeneralMing/moe-causal-atlas/commit/213b219) · [74d77a6](https://github.com/GeneralMing/moe-causal-atlas/commit/74d77a6) · [8a3dbf1](https://github.com/GeneralMing/moe-causal-atlas/commit/8a3dbf1) · [575002b](https://github.com/GeneralMing/moe-causal-atlas/commit/575002b) · [ddafc45](https://github.com/GeneralMing/moe-causal-atlas/commit/ddafc45) · [e0bd283](https://github.com/GeneralMing/moe-causal-atlas/commit/e0bd283)
