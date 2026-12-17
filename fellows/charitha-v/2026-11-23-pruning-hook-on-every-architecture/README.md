# Making the pruning hook work on every MoE architecture

**Week:** Nov 23 – 29, 2026  
**Status:** Backfilled on Dec 13, 2026, from the repo record  
**Project:** MoE Causal Atlas (Medhavy)  
**Fellow:** Charitha Sree Veluru

**Goal:** Confirm the expert-pruning hook works on every MoE router family before any real data is collected (Phase A of the D4 label harness).

## Done

- A probe on tiny random-init models across 14 router families found only 1 (qwen3_moe) re-selected experts under a pruning mask. ([9308e33](https://github.com/GeneralMing/moe-causal-atlas/commit/9308e33))
- Re-selection branches added for 7 families; tiny-model physical-drop tests passed for 8 families. ([9dabfb2](https://github.com/GeneralMing/moe-causal-atlas/commit/9dabfb2))
- Grouped-router guard (DeepSeek-V3 style): uneven pruning across groups now runs with masked-routing semantics and a warning. ([3882d90](https://github.com/GeneralMing/moe-causal-atlas/commit/3882d90), [6285962](https://github.com/GeneralMing/moe-causal-atlas/commit/6285962))
- Cluster environment rebuilt (torch 2.13.0+cu130, transformers 5.23.0, vllm 0.29.0, lm_eval 0.4.13). GPU bf16 hook check 9/9 families; CPU physical equivalence 10/14. ([cf8bcdc](https://github.com/GeneralMing/moe-causal-atlas/commit/cf8bcdc))
- vLLM + lm_eval smoke test passes on a tiny random model (arc_easy acc 0.25, chance level as expected). ([22c9a83](https://github.com/GeneralMing/moe-causal-atlas/commit/22c9a83))
- Review fixes: mask-semantics label in results, a guard that pruned experts are never selected, tolerance and rebuild guard. ([6643a9c](https://github.com/GeneralMing/moe-causal-atlas/commit/6643a9c))

## Videos

- STEM/AI: *Test It on a Tiny Model First* (`atlas-tiny-model-first`), 16:9 and 9:16
- Progress update: *Progress Update: Nov 23 to 29* (`atlas-progress-nov23`), 16:9 and 9:16
- Narration is the Kokoro af_bella AI voice reading my script (disclosed in each video).

## Files

- [slides.html](./slides.html): this week's meeting deck
- [FRICTIONAL.md](./FRICTIONAL.md): where the work resisted

## Next

- Fix the four remaining CPU families
- Load the nine real D4 checkpoints
- Pin every checkpoint's Hub revision
- Record the pre-registration lock decisions
