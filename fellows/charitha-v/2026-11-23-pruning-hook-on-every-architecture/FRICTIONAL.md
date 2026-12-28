# FRICTIONAL: Making the pruning hook work on every MoE architecture

## 2026-11-23: covers Nov 23 – 29, 2026 (backfilled Dec 13, 2026, from the repo record)

**Working on:** Confirm the expert-pruning hook works on every MoE router family before any real data is collected (Phase A of the D4 label harness).

**Where it resisted, and what I did:**
- **Silent no-op risk.** Most families would have run 'pruned' evaluations that pruned nothing. The probe exposed it, and `apply_masks` now refuses unsupported routers instead of passing silently (9308e33).
- **Grouped routers.** Uneven pruning across DeepSeek-V3 groups has no physical equivalent. I chose masked routing plus a warning label (3882d90, 6285962).
- **A crashed run was committed.** 6285962 committed router results that had captured an environment crash; 2653b38 restored the real results. The cluster environment had been purged and was rebuilt (cf8bcdc).
- **Platform workaround.** vLLM's FlashInfer sampler needs nvcc, which compute nodes lack: set `VLLM_USE_FLASHINFER_SAMPLER=0` (22c9a83).
- **False alarm.** The glm4 GPU 'failure' was my test mask, not the hook; on rerun glm4 passed (cf8bcdc).

**Claude's contribution, and what I accepted or changed:** Code and notes were written with Claude (every commit carries a Claude co-author trailer). Opus reviewed the grouped-router guard (CONDITIONAL; I kept the guard, then switched to masked routing) and the Phase A hook code (added the mask-semantics label, the pruned-selected guard and the rebuild guard). I made the call on grouped routers.

**Still open:** CPU physical equivalence still failed for DeepSeek-V2, LFM2, JetMoE and PhiMoE at week's end (fixed the next week). No commits after Nov 26 this week.

Evidence: [9308e33](https://github.com/GeneralMing/moe-causal-atlas/commit/9308e33) · [9dabfb2](https://github.com/GeneralMing/moe-causal-atlas/commit/9dabfb2) · [3882d90](https://github.com/GeneralMing/moe-causal-atlas/commit/3882d90) · [cf8bcdc](https://github.com/GeneralMing/moe-causal-atlas/commit/cf8bcdc) · [22c9a83](https://github.com/GeneralMing/moe-causal-atlas/commit/22c9a83) · [6643a9c](https://github.com/GeneralMing/moe-causal-atlas/commit/6643a9c)
