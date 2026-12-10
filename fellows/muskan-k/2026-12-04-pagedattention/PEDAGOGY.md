# PEDAGOGY — PagedAttention (claude-hai · AI, Explained · ~2.5min)

**Genre:** concept explainer (framework-first, built to pass PROOF). Topic named by
request. The **data-structure** view — fourth in the serving-infra arc (KV caching
16 Oct → vLLM 6 Nov → continuous batching 20 Nov → this), and deliberately distinct from
each: KV caching is *what the cache is*; the vLLM reel is *system-level* (memory +
batching, PagedAttention as a coda); continuous batching is *scheduling*; **this one is
the mechanism: blocks, a block table, copy-on-write sharing, and the OS analogy made
rigorous.**

**The ONE reusable idea (throughline/verdict):** the KV cache grows live and its final
length is unknowable, so reserving a **contiguous slab** per request wastes most of the
GPU. PagedAttention borrows **OS virtual memory**: split the cache into **fixed-size
blocks**, map them per-sequence through a **block table** (logical→physical), allocate on
demand (waste = at most one partial block/seq) — and because every access is **indirected
through the table**, blocks can be **shared** across sequences with **copy-on-write**. The
transferable lesson the viewer keeps: **allocating a resource whose final size you can't
predict? don't reserve the worst case contiguously — page it (fixed blocks on demand + a
table); indirection also buys sharing.**

**Audience (HAI):** followers of the Fellows' STEM thread; anyone who's heard "vLLM is
fast because of PagedAttention" and wants the actual mechanism.

## Act structure
- B00 HOOK (composer) — wasted GPU memory is the real limit; one 1960s OS trick won it
  back ✓
- B01 FRAMEWORK (grid) — the cache grows live / can't be sized ahead → reserve a slab →
  three wastes (reserved, internal leftover, external gaps) ✓
- B02 THE IDEA (versus) — contiguous slab vs paged; the OS virtual-memory move ✓
- B03 THE MECHANISM (example) — fixed-size blocks (≈16 tokens), per-sequence block table
  (logical→physical), allocate on demand → at most one partial block wasted ✓
- B04 PAYOFF & PRICE (grid, falsifiability) — share a prefix, copy-on-write on divergence;
  the price: per-step lookup + custom kernel; block-size knob ✓
- B05 VERDICT (artifact) · B06 HANDOFF (don't reserve — page it) · B07 OUTRO ✓
- Body B01–B04 = 4K PIL cards; Claude UI only at B00/B05/B06/B07 (ILLUSTRATE LAW).

## Correctness (DOUBLE-CHECK LAW)
Verified against the PagedAttention/vLLM paper (SOSP '23, Kwon et al.).
- **Three wastes:** reserved-but-unused (future tokens), internal fragmentation (last
  slots unused when a sequence ends short), external fragmentation (gaps between per-
  request slabs). Measured baseline KV utilization is low (paper reports ~20–40% effective
  in naive/other systems). "Most holds nothing" is fair. ✓
- **Blocks:** fixed-size KV blocks; **16 tokens/block** is the paper's typical setting.
  Blocks are non-contiguous in physical GPU memory. ✓
- **Block table:** per-sequence map from logical block → physical block (the OS page-table
  analogy); allocate a new block only when the current fills. Internal fragmentation is
  bounded to **at most one partial block per sequence**. ✓
- **Sharing + COW:** because access is indirected, blocks are shareable — a common prompt
  prefix stored once for many requests; parallel sampling / beam search share the prompt's
  blocks and **copy-on-write** a block only when sequences diverge (block-granularity COW,
  like OS fork). The contiguous approach cannot do this. ✓
- **The costs (honest boundary):** a block-table lookup on every attention step and a
  **custom PagedAttention kernel** to gather non-contiguous blocks; **block size is a
  tradeoff** — larger blocks mean fewer lookups but more internal fragmentation. Waste is
  near-zero, not literally zero. ✓

## PROOF note (framework-first)
Teaching rubric: one transferable framework (unknown size → page it + a table; indirection
buys sharing) with a falsifiable boundary (B04's real costs) and a diagnostic the viewer
keeps (B06). Production gate: cards legible; no brittle exact figure (utilization kept
qualitative); Pragmatist register. Distinctness from the three prior serving reels is the
design constraint — this is the mechanism, not the system.

## Narration review (GATE P)
Listen for: are the *three* wastes all named (B01)? Is the OS virtual-memory analogy made
exact, not loose (B02/B03)? Is "at most one partial block per sequence" stated as the win
(B03)? Is sharing framed as the thing indirection *uniquely* enables, with COW concrete
(B04)? Is the cost a real cost, not a footnote (lookup + kernel + block-size knob)?

VERDICT: PASS
