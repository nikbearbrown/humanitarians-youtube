# Pre-registration locked and the first confirmatory results

**Week:** Dec 7 – 13, 2026  
**Project:** MoE Causal Atlas (Medhavy)  
**Fellow:** Charitha Sree Veluru

**Goal:** Lock the pre-registration, then run E3, the D4 labels, PREDICTOR-WORKS and H5.

## Done

- PC-wiring re-registered on the 8 benchmarks the harness runs, closing blocker G. ([af467ac](https://github.com/GeneralMing/moe-causal-atlas/commit/af467ac))
- Pre-registration locked: PREREG_REGISTRY v0.9, Dec 7, after three reviews (FAIL, FAIL, LOCK-OK). ([213b219](https://github.com/GeneralMing/moe-causal-atlas/commit/213b219))
- E3 complete, 6 checkpoints / 81 arms: MAN−REAP BOUNDARY-UNTESTABLE (null 2/3 EQUIVALENT, divergence 1/6 DIVERGENT); PC-wiring PASS on all 3 cells. ([74d77a6](https://github.com/GeneralMing/moe-causal-atlas/commit/74d77a6), [b8d6b0e](https://github.com/GeneralMing/moe-causal-atlas/commit/b8d6b0e))
- E3x (report-only) MMLU/CMMLU on 6 checkpoints: the sign of MAN−REAP depends on checkpoint, ratio and benchmark. ([8a3dbf1](https://github.com/GeneralMing/moe-causal-atlas/commit/8a3dbf1), [b7e4eed](https://github.com/GeneralMing/moe-causal-atlas/commit/b7e4eed))
- D4 recovery labels for 9 base models (7 families) with the locked code: reliability 0.985 at 50%, recovery 0.154 to 0.752. ([575002b](https://github.com/GeneralMing/moe-causal-atlas/commit/575002b), [34687df](https://github.com/GeneralMing/moe-causal-atlas/commit/34687df))
- PREDICTOR-WORKS: SUPPORTED at 50% (rho −0.667, p 0.0294), NOT-SUPPORTED at 25%; audit found it tracks model size (partial rho +0.04). ([ddafc45](https://github.com/GeneralMing/moe-causal-atlas/commit/ddafc45), [7245a7c](https://github.com/GeneralMing/moe-causal-atlas/commit/7245a7c))
- H5: registered ratio shown biased by construction (null median 0.46 for pairs); amended to signed non-additivity, code hashed before data, confirmatory jobs submitted (~190 GPU-h). ([e0bd283](https://github.com/GeneralMing/moe-causal-atlas/commit/e0bd283), [e608b33](https://github.com/GeneralMing/moe-causal-atlas/commit/e608b33), [58bc6e6](https://github.com/GeneralMing/moe-causal-atlas/commit/58bc6e6), [731d8ad](https://github.com/GeneralMing/moe-causal-atlas/commit/731d8ad))

## Videos

- STEM/AI: *Simulate the Null Before You Trust the Statistic* (`atlas-simulate-the-null`), 16:9 and 9:16
- Progress update: *Progress Update: Dec 7 to 13* (`atlas-progress-dec7`), 16:9 and 9:16
- Narration is the Kokoro af_bella AI voice reading my script (disclosed in each video).

## Files

- [slides.html](./slides.html): this week's meeting deck
- [FRICTIONAL.md](./FRICTIONAL.md): where the work resisted

## Next

- Finish H5 runs (~190 GPU-h)
- Pin the remaining G0(c) checkpoint revisions
- Start the arXiv note draft
- Then H6 and the Bayesian comparison
