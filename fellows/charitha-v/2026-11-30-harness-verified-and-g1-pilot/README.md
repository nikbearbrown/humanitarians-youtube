# Harness verified, G1 pilot run, design fixed before the lock

**Week:** Nov 30 – Dec 6, 2026  
**Status:** Backfilled on Dec 13, 2026, from the repo record  
**Project:** MoE Causal Atlas (Medhavy)  
**Fellow:** Charitha Sree Veluru

**Goal:** Finish Phase A, build the D4 evaluator, run the G1 pilot and settle the lock decisions.

## Done

- Phase A finished: hooks for DeepSeek-V2, DeepSeek-MoE, Ling, LFM2, PhiMoE, JetMoE and Granite hybrid; 18/18 CPU physical equivalence; GPU checks now require exactly zero no-op difference: 74/74 PASS. ([611daba](https://github.com/GeneralMing/moe-causal-atlas/commit/611daba), [493d931](https://github.com/GeneralMing/moe-causal-atlas/commit/493d931))
- Lock decisions drafted, reviewed and ruled by me: 'Accept all' (Dec 4), section E after G1 (Dec 5, PREREG v0.8 draft), section F (Dec 6). ([2368bf9](https://github.com/GeneralMing/moe-causal-atlas/commit/2368bf9), [665b20d](https://github.com/GeneralMing/moe-causal-atlas/commit/665b20d), [8ed2f0e](https://github.com/GeneralMing/moe-causal-atlas/commit/8ed2f0e))
- D4 evaluator (`d4_eval.py`) matches lm_eval 0.4.13 on every row of ARC-E/C, HellaSwag, PIQA and WinoGrande; Hub revisions pinned with per-shard sha256 downloads. ([ad2fd1a](https://github.com/GeneralMing/moe-causal-atlas/commit/ad2fd1a), [d78d7bf](https://github.com/GeneralMing/moe-causal-atlas/commit/d78d7bf), [1ec7809](https://github.com/GeneralMing/moe-causal-atlas/commit/1ec7809))
- All 9 real D4 checkpoints load; 6/9 match physical slicing exactly, the other 3 traced to bf16 reduced-precision reduction (disclosed). ([824591e](https://github.com/GeneralMing/moe-causal-atlas/commit/824591e), [a4a8272](https://github.com/GeneralMing/moe-causal-atlas/commit/a4a8272))
- G1 pilot on 4 checkpoints (14.1 GPU-h): the 1.0pp margin against random is not reachable (half-widths 2.3–12.4pp); criterion vs criterion gives 0.90–1.69pp. ([f84b610](https://github.com/GeneralMing/moe-causal-atlas/commit/f84b610), [b1d1d35](https://github.com/GeneralMing/moe-causal-atlas/commit/b1d1d35))
- Boundary test redesigned after G1: MAN−REAP is the single primary pair; the redesign is disclosed as post-pilot. ([99e0e89](https://github.com/GeneralMing/moe-causal-atlas/commit/99e0e89), [43008c3](https://github.com/GeneralMing/moe-causal-atlas/commit/43008c3))
- Blocker G (positive control not runnable) resolved by building MATH-500, HumanEval+ and MBPP+ with a sandboxed scorer (gold 163/163 and 374/374). ([d780fac](https://github.com/GeneralMing/moe-causal-atlas/commit/d780fac), [5c19130](https://github.com/GeneralMing/moe-causal-atlas/commit/5c19130), [77042be](https://github.com/GeneralMing/moe-causal-atlas/commit/77042be))

## Videos

- STEM/AI: *Run the Pilot Before You Lock the Plan* (`atlas-pilot-before-lock`), 16:9 and 9:16
- Progress update: *Progress Update: Nov 30 to Dec 6* (`atlas-progress-nov30`), 16:9 and 9:16
- Narration is the Kokoro af_bella AI voice reading my script (disclosed in each video).

## Files

- [slides.html](./slides.html): this week's meeting deck
- [FRICTIONAL.md](./FRICTIONAL.md): where the work resisted

## Next

- Build the E3 runner
- Pass the pre-lock reviews
- Lock the pre-registration
- Run E3 and the D4 recovery labels
