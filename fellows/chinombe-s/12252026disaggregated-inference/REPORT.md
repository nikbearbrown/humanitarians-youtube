# Disaggregated Inference — the second cut

**Fellow:** Simbaremuteuro Chinombe
**Project manager:** Durga Sai Tanmay Sangam
**Week:** 25 December 2026 · STEM topic
**Companion to:** *Prefill vs. Decode Disaggregation* (27 November 2026) — this is its sequel, and partly its correction

| | |
|---|---|
| STEM topic folder | [Drive](https://drive.google.com/drive/folders/12F0vXfqPSc_DYILYvGHiRd5PCiYwq_N8?usp=sharing) |
| Weekly progress folder | [Drive](https://drive.google.com/drive/folders/1lsZbRj89AGCRFOXec6SxIhQNFo0Jt1Ae?usp=sharing) |
| Weekly progress write-up | *The check that could not see what was missing* — [REPORT.md](../12252026mycroft-silent-omission/REPORT.md) |
| Primary source | Zhu et al., **MegaScale-Infer**, [arXiv:2504.02263](https://arxiv.org/abs/2504.02263) (v4, revised 26 July 2025) |
| Background | [DistServe](https://arxiv.org/abs/2401.09670) (OSDI 2024) · [Mooncake](https://arxiv.org/abs/2407.00079) |
| Friction log | [FRICTIONAL.md](FRICTIONAL.md) |
| Slides | [slides.html](slides.html) |

---

## The one idea

The first cut separated prefill from decode because one is compute-bound and the other is memory-bound, and sharing a GPU made both worse.

Mixture-of-Experts broke the assumption that justified it: when only two experts of eight fire per token, the feed-forward network stops being compute-bound and goes memory-bound too.

So the second cut goes **inside** the layer — attention on one set of GPUs, experts on another, tokens shuttling between them every layer. Each cut buys back utilization and pays for it in network traffic.

## What the first cut assumed

Prefill reads the whole prompt in one wide parallel pass and saturates the arithmetic units. Decode produces one token at a time, rereading every weight and the growing cache, so it starves on memory bandwidth.

Underneath that argument sits an assumption: **the feed-forward network is the compute-bound part.** For a dense model, true.

## What Mixture-of-Experts broke

| | dense | MoE |
|---|---|---|
| utilization | `min(B/F · b, 1)` | `min(topk/#experts · B/F · b, 1)` |

Each token routes to only a few experts — in Mixtral, two of eight. A batch arriving at the feed-forward layer does not arrive together; it splits eight ways. The paper's phrasing (§1): *"fewer tokens—less than a quarter, or even an order of magnitude less—are assigned to each expert."*

A matrix multiply with a small batch is not compute-bound. You haul the expert's weights in to process almost nothing.

**Sparsity, the thing that makes MoE cheap, is what wrecks the utilization.**

## The number to be careful with

§2.3 works out that an A100 needs at least **156 tokens** in a batch to be compute-bound; top-2-of-8 routing leaves 156 × 2/8 = **39 tokens** per expert; so theoretical MFU for the FFN modules is 2/8 = **25%**.

That is a roofline calculation from hardware specifications, **not a profiler reading**. The paper presents it as an estimate and so do I. Quoting it as "MoE serving measured at 25% utilization" upgrades a back-of-envelope into a measurement.

## The second cut

Attention lives on its own GPUs, replicated, holding the KV cache, aggregating requests so the batch is large. Experts live on different GPUs with expert parallelism and hardware suited to them. Tokens are dispatched across the network to whichever experts they routed to, computed, and sent back — **then the next layer does it again.**

For Mixtral 8x22B (56 layers), that is 56 network round trips to produce one token.

## The price, and the preconditions

A ping-pong pipeline splits the batch into *m* micro-batches so both sides stay fed. The conditions (§4.1):

| | |
|---|---|
| (1) | `T_a ≈ T_e` — attention time must roughly equal expert time |
| (2) | `T_c < T_f` where `T_f = max{T_a, T_e}` |
| (3) | `m × T_f ≥ 2 × (T_f + T_c)` |

Which gives `m ≥ 2 · (1 + T_c/T_f)` — at least **3** micro-batches on a fast link, **4** on a slower one. Capped at 4, because too many reduce GEMM efficiency on the expert nodes.

Miss those conditions and the pipeline hides nothing; it just adds hops. **These are infrastructure preconditions, not model ones.**

## When the interconnect becomes the product

Having disaggregated, they found the standard collective library was the bottleneck. For this many-to-many dispatch pattern NCCL was doing intermediate GPU→CPU proxy copies and batching peer-to-peer operations eight at a time.

So they wrote their own. §1, verbatim: *"Compared to NCCL, a widely-used communication library, MegaScale-Infer's M2N communication achieves 4.2× higher throughput and 68.2% lower latency."*

Once you cut a model across machines, the interconnect stops being plumbing and becomes something you build.

## Reading the headline carefully

| claimed | "up to 1.9× per-GPU decoding throughput" |
|---|---|
| against | vLLM and TensorRT-LLM — **no versions given** |
| on | 64 × A100-80GB (8 nodes × 8), 400GB/s NVLink, 8 × 200Gbps IB |
| models | Mixtral 8x22B (141B), DBRX (132B), Scaled-MoE (317B) |
| workload | median input 571 / output 159 tokens, TBT ≤ 150 ms |

Three things the paper does **not** say:

- **No typical or median gain.** "Up to" is a maximum over the configurations tested.
- **The comparison is decode only.** Prefill is excluded.
- The paper states this does not improve the prefill stage under homogeneous deployment.

**Three numbers I deliberately excluded.** Secondary summaries of this paper circulate 6.2×, 2.56× and 7.11× figures. I could not confirm any of them in the paper's own text, so none appears here or in the slides.

## Verdict

Not a general speedup — a specific answer to a specific problem. MoE routing starves the feed-forward layer; disaggregating lets you aggregate enough work to feed it again. You pay a network round trip per layer and inherit balance conditions that only hold at scale.

The figure worth hanging a decision on is the production one (§1, verbatim): **"reduces the serving cost by 1.5–2.0×"** — cost at a fixed workload, rather than throughput at a best case.

## If you operate this

- Measure **tokens actually landing per expert** first. That single number says whether you have this problem.
- If `T_c` is not comfortably below `T_f`, fix the interconnect before reaching for disaggregation.
- Serving a dense model? None of this applies. The first cut still does.
