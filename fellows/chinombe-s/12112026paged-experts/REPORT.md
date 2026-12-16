# Mycroft — Adaptive Model Routing & Inference Gateway

**Fellow:** Simbaremuteuro Chinombe
**Project manager:** Durga Sai Tanmay Sangam
**Sprint:** 16 of 16 — STEM topic
**Topic:** Paged experts — a 186 GB model on a 16 GB card

| | |
|---|---|
| Weekly progress folder | [Drive](https://drive.google.com/drive/folders/15gKaj_nCWFJynkUCNc8EGvfSx_t9daQX?usp=sharing) |
| STEM topic folder | [Drive](https://drive.google.com/drive/folders/1taFWUDfjol1z2_zRAc9nvzEqWsDLV7rF?usp=sharing) |
| Video | 16:9, 11 beats — ~3:15 by script estimate; the audio pass sets the real length |
| Series | *Infra with Simblex* — inference mechanics · pairs with the earlier **Quantization** and **KV-Cache-Aware Routing** explainers |
| Commit | [`512fe69`](https://github.com/nikbearbrown/mycroft/commit/512fe69a39a58f448b92794931a76d54b586894f) |
| Weekly progress | [REPORT.md](../12112026mycroft-censored-ceiling/REPORT.md) |
| Friction log | [FRICTIONAL.md](FRICTIONAL.md) |
| Slides | [slides.html](slides.html) |

**Sources.**

- [*Paged Experts: Serving MoE Models Larger Than Your GPU in SGLang*](https://www.lmsys.org/blog/2026-12-02-paged-experts) — LMSYS, 2 December 2026, by Jan Schalkamp, Xiaoyu Zhang and the SGLang Team (fetched and read directly)
- [Paged Experts — SGLang documentation](https://lmsysorg.mintlify.app/docs/advanced_features/paged_experts) (fetched and read directly)
- Eliseev & Mazur, *Fast Inference of Mixture-of-Experts Language Models with Offloading* — [arXiv:2312.17238](https://arxiv.org/abs/2312.17238) (the 2023 precursor)

---

## The one idea

A mixture-of-experts model is **mostly cold weight**. Each token touches a handful of experts per layer and does not read one byte of the rest — so an expert is a fixed-size block that is either read whole or not read at all. That is the definition of a page.

Keep `K` of the `E` experts on the GPU, keep all `E` in pinned host RAM, and treat a miss as a page fault. The router still sees every expert; it simply does not know where they live.

This is not a proposal. It shipped as `--enable-paged-experts` on 2 December 2026.

## The shape that makes it work

| Qwen3-30B-A3B (GPTQ-Int4) | |
|---|---|
| MoE layers | 48 |
| Experts per layer | 128 |
| One expert | 2.43 MB |
| One GPU slot, across all layers | 117 MB |

A token routes to a few experts per layer and ignores the other hundred-odd. The model is mostly weight that this token will never read.

## Why it should not work

| | Bandwidth |
|---|---|
| Reading weights from VRAM | 843 GB/s |
| Pulling them over PCIe 5.0 | 52.8 GB/s |

Sixteen times slower. The blog offers an illustration — offload 6% of a *dense* model's bytes and you roughly double its step time. That figure is labelled on the page as an illustration rather than a measurement, and it is repeated here with the same label. The direction is the point: moving weights is catastrophically expensive.

So the question is never whether the bus is slow. It is how rarely you can avoid touching it.

## Why it does work

**Routing is sharply concentrated, and that is the entire trick.**

| Qwen3-30B GPTQ, 91 of 128 experts resident | |
|---|---|
| Miss rate if routing were uniform (`1 − K/E`) | 28.9% |
| Measured miss rate per routed expert | **0.80%** |
| Concentration | 36× |
| Copied per token | 3.06 experts — 7.4 MB |
| Copy time | 0.195 ms of a 4.376 ms step — **4.5%** |

The bus is still sixteen times slower than VRAM. You are just hardly ever on it.

## When the trick gets expensive

The same model at a heavier quantization fits fewer experts, and the economics change fast:

| | GPTQ-Int4 | FP8 |
|---|---|---|
| Model size | 17 GB | 31 GB |
| Experts resident | 91 of 128 | 44 of 128 |
| Uniform would miss | 28.9% | 65.6% |
| Actually misses | 0.80% | 9.9% |
| Concentration | 36× | 6.6× |
| Copied per token | 7.4 MB | 179 MB |
| Copy share of the step | 4.5% | 36% |
| Decode | 241.5 tok/s | 113.0 tok/s |

Routing is still concentrated — 9.9% against a predicted 65.6%. But ten percent of a large number is a large number. The concentration did not disappear; it stopped being enough to hide the bus.

## What you actually get

One request at a time, on an RTX 5070 Ti with 16 GB:

| Model | Size | On GPU | Decode |
|---|---|---|---|
| Qwen3-30B-A3B GPTQ-Int4 | 17 GB | 91 of 128 | 241.5 tok/s |
| gpt-oss-20b MXFP4 | 14 GB | 28 of 32 | 173.5 tok/s |
| Qwen3-Next-80B-A3B NVFP4 | 48 GB | 99 of 512 | 116.2 tok/s |
| Qwen3-30B-A3B FP8 | 31 GB | 44 of 128 | 113.0 tok/s |
| DeepSeek-V4-Flash | 167 GB | 8 of 256 | 13.0 tok/s |
| Qwen3.8-Flash-Next-FP8 | 186 GB | 10 of 512 | 14.9 tok/s |

The bottom two spill past host RAM onto an NVMe drive. And on an 8 GB laptop GPU (RTX 4070 Laptop, PCIe 4.0 ×8), the 48 GB Qwen3-Next runs at 16.2 tok/s with 17 of its 512 experts resident.

## The tension the feature page does not lead with

Experts and the KV cache bid for the same VRAM. Same model, same card, same flag — the only thing changing is how much context you ask for:

| KV cache | Experts resident | Decode |
|---|---|---|
| 10,240 tokens | 91 | 241.5 tok/s |
| 16,384 tokens | 84 | 238.3 tok/s |
| 40,960 tokens | 62 | 218.3 tok/s |
| 65,536 tokens | 44 | 183.1 tok/s |

A 24% decode loss, bought with context. It is a **slope, not a cliff** — a third-party write-up calls it a "four-request cliff," but neither primary source uses that word and all four measured points are given above. This slope is the real design decision the feature hands you.

## The verdict, stated plainly

- **It costs almost nothing when it barely helps.** gpt-oss-20b with 31 of 32 experts resident runs at 176.8 tok/s against 179.4 fully resident — 1.5% slower.
- **Accuracy holds.** GSM8K between 0.938 and 0.954 across the four paged models, measured on all 1,319 questions with thinking off.
- **The cache policy barely matters.** Plain LRU, with LRU-2, a decayed LFU and router-score averaging all landing within 5% of it in simulation.
- **The ideas are from 2023.** Eliseev & Mazur had both: an LRU expert cache, and predicting the next layer's experts by applying its gating function to *this* layer's hidden states, which works because of the residual stream. What is new is that it is a flag on a server.

**What these numbers cannot say.** Every figure above is a single request at a time. The blog states that a batch is a different regime and gives no batch benchmark, and says in its own words that it does not measure CPU offload — so there is no comparison against the obvious alternative. Prefill routes to nearly every expert, which is why the two largest models take 7.40 and 8.88 seconds to first token.

## Why this topic, this sprint

Sprint 16 was about a number that came from an assumption wearing the clothes of a measurement — a token budget set from lengths an earlier budget had already truncated.

This topic is the same shape, with the sign reversed. Uniform routing *predicts* a 28.9% miss rate. That prediction is reasonable, defensible, and wrong by a factor of 36. Had anyone trusted it, paged experts would read as obviously unworkable and nobody would have built it. The feature exists because someone measured the thing the model actually does instead of the thing the arithmetic says it should.

One sprint I got that backwards. It is worth knowing what it looks like when someone gets it right.
