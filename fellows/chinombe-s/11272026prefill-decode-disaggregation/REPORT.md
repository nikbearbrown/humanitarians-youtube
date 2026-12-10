# Mycroft — Adaptive Model Routing & Inference Gateway

**Fellow:** Simbaremuteuro Chinombe
**Project manager:** Durga Sai Tanmay Sangam
**Sprint:** 14 of 15 — STEM topic
**Topic:** Prefill-decode disaggregation — why split one job onto two pools of GPUs?

| | |
|---|---|
| STEM topic folder | [Drive](https://drive.google.com/drive/folders/1hxE7eCjpL--WWqy2w-KaODqCS9BWDnJX?usp=sharing) |
| Video | 16:9, 11 beats — ~3:15 by script estimate; the audio pass sets the real length |
| Series | *Infra with Simblex* — inference mechanics · direct sequel to the earlier **Prefill vs. Decode** explainer |
| Commit | [`5fa83a5`](https://github.com/nikbearbrown/mycroft/commit/5fa83a5a7553da8ae1c63e934ff07f356039ea0d) |
| Weekly progress | [REPORT.md](../11272026mycroft-real-traffic/REPORT.md) |
| Friction log | [FRICTIONAL.md](FRICTIONAL.md) |
| Slides | [slides.html](slides.html) |

**Sources.**

- Zhong et al., *DistServe: Disaggregating Prefill and Decoding for Goodput-optimized LLM Serving*, OSDI 2024 — [arXiv:2401.09670](https://arxiv.org/abs/2401.09670)
- *Mooncake: A KVCache-centric Disaggregated Architecture for LLM Serving* — [arXiv:2407.00079](https://arxiv.org/pdf/2407.00079) (fetched and verified directly for this topic)

---

## The one idea

Prefill is **compute-bound** — one big parallel pass over the whole prompt. Decode is **memory-bound** — one token at a time, rereading every weight and the whole growing KV cache to produce it.

Put both jobs on the same GPU and they compete for the same resource at the same moment. Disaggregation puts them on two separate pools of hardware, each tuned to the bottleneck it actually has — at the cost of moving the KV cache itself, fast, from wherever it was computed to wherever it is needed next.

## The collision this is a fix for

The earlier explainer in this series ended on the problem. On one shared GPU with naive scheduling, a big prefill batch arrives, holds the GPU until it finishes, and every decode step queued behind it stalls.

That video gave two fixes and spent its time on the first:

| Fix | What it does |
|---|---|
| Sarathi-Serve | Chunk the prefill and interleave it, so it never holds the GPU that long |
| Disaggregation | Do not let the two phases share a GPU in the first place |

This topic is the whole video on the second one.

## The architecture

Two pools, two different jobs:

- a **prefill pool** — compute-heavy, short-lived work per request
- a **decode pool** — memory-heavy, long-lived work per request

Neither pool is a compromise built for both jobs at once. Each is built for the one job it does.

## The catch it creates

Splitting the hardware does not make the dependency disappear. **Decode cannot start until the KV cache that prefill just computed arrives on the decode machine.** That transfer has to be fast enough that it does not eat the latency separating the pools just bought — which means serious network bandwidth between them, not merely two sets of GPUs.

## The mechanism, in one real system

Mooncake's answer is to stream the cache rather than wait for it:

- the prefill node computes the KV cache one layer at a time and sends each layer to the decode node's memory as soon as it is done, over RDMA, overlapped with its own ongoing computation
- a scheduler it calls the **Conductor** pairs a prefill instance and a decode instance per request, and moves hot cache blocks around to balance load

The transfer therefore starts before prefill finishes. The dependency is still there; the waiting is mostly engineered away.

## Coupled vs. disaggregated

| Coupled — one pool | Disaggregated — two pools |
|---|---|
| Simpler to run, one fewer network hop, nothing to synchronise | Each pool tuned to its own bottleneck |
| Prefill and decode compete for the same GPU, moment to moment | Needs a fast network between pools, and a scheduler to pair them |

## What separating the pools bought

| System | Reported |
|---|---|
| DistServe vs. a coupled baseline | 7.4× more requests served · 12.6× tighter SLO, hit on over 90% of them |
| Mooncake, in simulation | up to 525% more throughput |
| Mooncake, in Kimi's production traffic | 75% more requests handled |

Two research groups, two systems, same direction both times.

**One caveat on those first two numbers.** The DistServe pair is carried over from the earlier explainer's sourcing. Whether 7.4× and 12.6× describe one configuration achieving both, or two alternative operating points, needs a check against the paper's own abstract before either figure is quoted anywhere else. See [FRICTIONAL.md](FRICTIONAL.md) §1.

## The verdict, stated plainly

- **Delivered** — each phase gets hardware tuned to its own bottleneck, and neither stalls waiting on the other.
- **Proven** — two separate real systems measured real gains from doing it.
- **Not free** — the KV cache now crosses a network for every single request, fast enough that the transfer does not eat the savings.

And the practical order of operations: before splitting prefill and decode onto separate hardware, measure what the collision is actually costing on one GPU. Chunking the prefill closes a lot of that gap for a fraction of the complexity.

## Why this topic, this sprint

Sprint 14 was a week spent discovering that a benchmark got the *size* of a gap wrong while getting its direction right. This topic is the serving-infrastructure version of the same lesson: the direction here is unambiguous — splitting the pools helps — and the magnitude is entirely a property of your own network, your own pool ratio, and your own traffic. Both sources say so outright. Neither offers a number you can adopt without measuring.
