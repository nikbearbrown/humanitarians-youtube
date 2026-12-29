# PEDAGOGY — FlashAttention (claude-hai · AI, Explained · ~2.5min)

**Genre:** concept explainer (framework-first, built to pass PROOF). Topic named by
request, dated 2026-12-25. The **IO-aware kernel** view — fifth in the serving-infra arc
(KV caching 16 Oct → vLLM 6 Nov → continuous batching 20 Nov → PagedAttention 4 Dec →
this), but deliberately **one level down** from all four. KV caching, vLLM, continuous
batching and PagedAttention all live at the serving/memory/scheduling tier; **this one is
inside the exact `softmax(QKᵀ)V` computation itself — the attention kernel and its
memory-IO cost.** Distinctness from PagedAttention is the key constraint: PagedAttention
is about *where the KV cache lives* (fragmentation); FlashAttention is about *how the
attention math is executed* (data movement). Different bottleneck, different fix.

**The ONE reusable idea (throughline/verdict):** attention is **memory-bound, not
compute-bound**. The matmuls finish fast, but standard attention materializes an **N×N
score matrix** in **slow HBM** and shuttles it back and forth (write scores → read for
softmax → write → read for ×V); that data movement, plus the quadratic footprint, is the
wall. FlashAttention is **IO-aware**: **tile** Q, K, V into blocks that fit the GPU's
tiny-but-fast **SRAM**, **fuse** the whole attention into one kernel, and use an **online
softmax** (running max + running sum, rescaling the partial output per tile) so the full
matrix **is never written to HBM**. The transferable lesson the viewer keeps: **when a
step is slow, check whether it's bound by *data movement*, not arithmetic — if so,
restructure so hot data stays in fast memory: fuse the stages, tile to fit, and recompute
cheap things rather than store-and-reload.**

**Audience (HAI):** followers of the Fellows' STEM thread; anyone who's heard
"FlashAttention makes transformers faster" and wants the actual mechanism — and why it's
*exact*, not an approximation.

## Act structure
- B00 HOOK (composer) — the math isn't the cost; a giant intermediate matrix shoved to
  slow memory and back is ✓
- B01 FRAMEWORK (grid) — N×N scores / matmuls fast / round-trips to slow memory /
  memory-bound, not compute-bound ✓
- B02 THE IDEA (versus) — materialize in HBM vs fuse-and-stream in SRAM; know the memory
  hierarchy ✓
- B03 THE MECHANISM (example) — tile Q/K/V for SRAM, walk K/V tiles, online softmax
  (running max + sum, rescale) → the full matrix never exists at once ✓
- B04 PAYOFF & PRICE (grid, falsifiability) — exact / linear memory / wall-clock speedup;
  the price: a custom fused kernel + recompute scores in the backward pass ✓
- B05 VERDICT (artifact) · B06 HANDOFF (find the memory wall) · B07 OUTRO ✓
- Body B01–B04 = 4K PIL cards; Claude UI only at B00/B05/B06/B07 (ILLUSTRATE LAW).

## Correctness (DOUBLE-CHECK LAW)
Verified against FlashAttention (Dao et al. 2022, "Fast and Memory-Efficient Exact
Attention with IO-Awareness").
- **Memory-bound claim:** on modern GPUs, attention is dominated by HBM reads/writes of
  the large N×N intermediate (scores + softmax probabilities), not by the matmul FLOPs.
  The matmuls are fast; the bottleneck is bandwidth. ✓
- **Memory hierarchy:** SRAM is small but very fast (on-chip); HBM is large but much
  slower. Standard attention builds S = QKᵀ and P = softmax(S) in HBM. Sizes kept
  qualitative to avoid dating. ✓
- **The fix — tiling + fusion:** split Q, K, V into blocks sized to fit SRAM; compute
  attention block-by-block in one fused kernel so the full N×N matrix is never written to
  HBM. ✓
- **Online softmax:** maintain a running max and running normalizer (sum) and rescale the
  accumulated output as each K/V tile arrives — the standard numerically-stable streaming
  softmax. This is what makes tile-by-tile attention give the *exact* result. ✓
- **Exact, not approximate:** same output as standard attention, just computed in a
  different order with a different memory-access pattern. Not a sparse/low-rank
  approximation. ✓
- **Memory footprint:** intermediate memory is **O(N)** instead of **O(N²)** — the full
  score matrix is never materialized — which is what lets much longer contexts fit. ✓
- **The costs (honest boundary):** it's a **hand-written fused CUDA kernel** (not something
  you get for free from a framework), and the **backward pass recomputes** the attention
  scores from stored softmax statistics rather than storing the N×N matrix — recomputation
  is cheaper than the HBM round-trip. Speedups kept qualitative ("real wall-clock
  speedup") rather than a brittle figure. ✓

## PROOF note (framework-first)
Teaching rubric: one transferable framework (slow? check data movement → fuse + tile to
fast memory + recompute over reload) with a falsifiable boundary (B04's real costs: custom
kernel, recomputation) and a diagnostic the viewer keeps (B06). Production gate: cards
legible; no brittle exact figure (SRAM/HBM sizes and speedups kept qualitative);
Pragmatist register. Distinctness from PagedAttention (the adjacent reel) is the design
constraint — this is the *kernel/IO* view, not the *cache-layout* view.

## Narration review (GATE P)
Listen for: is "memory-bound, not compute-bound" stated plainly and early (B00/B01)? Are
the round-trips to slow memory concrete, not hand-waved (B01)? Is the SRAM/HBM hierarchy
the pivot of the idea, not decoration (B02)? Is the online softmax named as the thing that
keeps it *exact* while tiling (B03)? Is "exact" said out loud so viewers don't hear
"approximation" (B04/B05)? Is the price a real price — custom kernel + recompute in
backward — not a footnote (B04)?

VERDICT: PASS
