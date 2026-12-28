# FRICTIONAL: Harness verified, G1 pilot run, design fixed before the lock

## 2026-11-30: covers Nov 30 – Dec 6, 2026 (backfilled Dec 13, 2026, from the repo record)

**Working on:** Finish Phase A, build the D4 evaluator, run the G1 pilot and settle the lock decisions.

**Where it resisted, and what I did:**
- **A loose tolerance hid a bug.** The hook returned fp32 weights for some routers and a 1e-2 no-op threshold passed it. Fixed with native-dtype weights and an exact-zero check (314bdf4, 611daba).
- **Real models differ from tiny ones.** 3 of 9 real checkpoints routed slightly differently from physical slicing, traced to torch's bf16 reduction. I kept the default and disclosed it (824591e, a4a8272).
- **Mislabelled base model.** The local 'Qwen3-30B-A3B base' was the post-trained model; the true base is Qwen3-30B-A3B-Base. Caught in review before G1 ran (e2e4ad4).
- **The registered margin was unworkable.** With 5 random seeds 1.0 pp is unreachable; more seeds would cost about 300–1,180 GPU-h per Qwen3 cell against about 120 GPU-h of headroom. This forced the post-G1 amendments.
- **Code sandbox could be faked.** `sys.exit(0)` could fake a pass; fixed with a nonce printed after the tests, and the sandbox moved to bubblewrap (77042be).
- **Gap.** No commits from Nov 26 to Dec 4; all of this week's 38 commits are dated Dec 4–6.

**Claude's contribution, and what I accepted or changed:** Code and documents were written with Claude. Opus reviews this week: Phase A weight-dtype fix (CONDITIONAL), D4 evaluator (CONDITIONAL), G1 harness (FAIL, then GO), boundary cell design (FAIL, then PASS), code benchmarks (FAIL, then fixed). Several G1 choices and the first G1 write-up were made by Claude under my standing instruction; I ruled on every lock decision and chose option 1 for blocker G.

**Still open:** Pre-registration v0.8 drafted but not yet locked. WildBench and LiveCodeBench were cut from scope.

Evidence: [611daba](https://github.com/GeneralMing/moe-causal-atlas/commit/611daba) · [2368bf9](https://github.com/GeneralMing/moe-causal-atlas/commit/2368bf9) · [ad2fd1a](https://github.com/GeneralMing/moe-causal-atlas/commit/ad2fd1a) · [824591e](https://github.com/GeneralMing/moe-causal-atlas/commit/824591e) · [f84b610](https://github.com/GeneralMing/moe-causal-atlas/commit/f84b610) · [99e0e89](https://github.com/GeneralMing/moe-causal-atlas/commit/99e0e89) · [d780fac](https://github.com/GeneralMing/moe-causal-atlas/commit/d780fac)
