# Mycroft — Adaptive Model Routing & Inference Gateway

**Fellow:** Simbaremuteuro Chinombe
**Project manager:** Durga Sai Tanmay Sangam
**Sprint:** 15 of 15 — STEM topic
**Topic:** KV-cache-aware routing — which server already has what you need?

| | |
|---|---|
| STEM topic folder | [Drive](https://drive.google.com/drive/folders/1naOmOsL_kwtQpsDaTTSRxujVto2Xjq1x?usp=sharing) |
| Video | 16:9, 11 beats — ~3:05 by script estimate; the audio pass sets the real length |
| Series | *Infra with Simblex* — inference mechanics · follow-up to the earlier **KV Cache** explainer |
| Commit | [`fb391af`](https://github.com/nikbearbrown/mycroft/commit/fb391af123cb78f6cfff2c7526e4849bceffcb95) |
| Weekly progress | [REPORT.md](../12042026mycroft-recipe-adoption/REPORT.md) |
| Friction log | [FRICTIONAL.md](FRICTIONAL.md) |
| Slides | [slides.html](slides.html) |

**Sources.**

- [KV Cache Routing — NVIDIA Dynamo documentation](https://docs.nvidia.com/dynamo/latest/router/kv_cache_routing.html) (fetched and verified directly for this topic)
- *Mooncake: A KVCache-centric Disaggregated Architecture for LLM Serving* — [arXiv:2407.00079](https://arxiv.org/pdf/2407.00079) (for the Conductor scheduler)

---

## The one idea

Every GPU replica behind a load balancer keeps its **own local KV cache**. Round robin and least-connections both ignore that completely.

KV-cache-aware routing tokenizes the incoming request, hashes it into fixed-size blocks, and checks which worker already holds the most of those blocks — then routes there instead. It trades a pure load-balancing guarantee for a locality one, and that trade has a dial on it: push too hard toward cache locality and a popular prefix can overload the one worker that has it.

## What round robin actually does

Worker B already holds 2,000 tokens of this prefix, cached from an earlier request. Round robin sends the next matching request to Worker A, purely because it is Worker A's turn. Worker A has none of it. The full 2,000-token prefill runs again, for work that already happened one machine over.

## What a hit saves

| | Cost |
|---|---|
| A cached block | a lookup — no forward pass |
| A fresh block | a forward pass over it — full prefill cost |

Every matched block is prefill work the request does not have to pay for twice. That is the whole payoff, and it is why the idea is worth the complexity it adds.

## How a real router scores it

```
tokenize request -> fixed-size blocks -> hash each block
check each worker's cache (a radix tree) -> matched_blocks

cost(worker) = overlap_weight * prefill_blocks + decode_blocks
  prefill_blocks = uncached tokens / block size
  decode_blocks  = that worker's current active-sequence load

route to: the lowest cost        # or softmax-sampled, if temperature > 0
```

Lowest cost wins. Raising the temperature trades a little certainty for better balance.

## The dial

This is not a switch. One weight trades two things against each other:

| Turn the overlap weight **up** | Turn it **toward zero** |
|---|---|
| More requests land where their prefix is cached | Requests spread evenly across every worker |
| Time to first token drops | Inter-token latency stays smooth |
| Inter-token latency rises — more load packed onto fewer workers | Time to first token gets worse — more cold prefills |

## The catch

Score every request toward whichever worker has the best cache match, and a widely shared prompt — a system prompt, a popular template, a long shared document — pulls *every one* of those requests onto the same replica.

A little randomness in the routing spreads load, but it only partially guards against this. The core trade stands: the more precisely you chase cache hits, the easier it is to create a hotspot.

## The systems that do this

| System | Approach |
|---|---|
| NVIDIA Dynamo | radix-tree KV router, tunable overlap weight |
| Mooncake | Moonshot AI's *Conductor* — schedules cache and compute together |
| vLLM / SGLang | prefix-hash and radix-cache aware routing variants |

Different implementations, same bet: locality beats blind balance.

## The verdict, stated plainly

- **Delivered** — a request matching a cached prefix skips that much prefill work entirely.
- **Proven** — enough production routers converged on hashing plus locality scoring that it is clearly the right bet.
- **Not free** — chase cache hits too hard and the one worker holding a popular prefix becomes the one you overloaded.

**No numbers, deliberately.** The Dynamo documentation gives no throughput or latency figures and explicitly tells users to benchmark on their own workload. So the verdict claims convergence, not a measurement. There is no borrowed number in this topic because there was no verified one to borrow.

## Why this topic, this sprint

Sprint 15 was about adoption — finding the interface the users you actually have can use, rather than the one that is cleanest to design. This topic is a routing decision with the same shape. Round robin is the clean, defensible, obviously-fair policy; it is also the one that ignores the single most useful fact available about the request. The better policy is messier, needs a tunable weight, and can create a hotspot if you trust it too far — and it is still the right one, because it is built around what the system actually knows.
