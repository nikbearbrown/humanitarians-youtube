# Mycroft — Adaptive Model Routing & Inference Gateway

**Fellow:** Simbaremuteuro Chinombe
**Project manager:** Durga Sai Tanmay Sangam
**Sprint:** 17 of 17 — STEM topic
**Topic:** Sparse attention — most of that matrix is zero

| | |
|---|---|
| Weekly progress folder | [Drive](https://drive.google.com/drive/folders/1Gig_HgMelckW8ichDe1VqoIYL-Wi52Kb?usp=sharing) |
| STEM topic folder | [Drive](https://drive.google.com/drive/folders/1q8qv5bCCKaIOVN7ZZCgt50Ro04D7y9Ns?usp=sharing) |
| Video | 16:9, 12 beats — ~3:20 by script estimate; the audio pass sets the real length |
| Series | *Infra with Simblex* — inference mechanics · compute-side companion to the earlier **KV Cache** explainer |
| Commit | [`2aca682`](https://github.com/nikbearbrown/mycroft/commit/2aca68240d415f8961d6f966261300716183938a) |
| Weekly progress | [REPORT.md](../12182026mycroft-answer-key/REPORT.md) |
| Friction log | [FRICTIONAL.md](FRICTIONAL.md) |
| Slides | [slides.html](slides.html) |

**Sources.** Both fetched and read directly; no figure here comes from a secondary source.

- *Native Sparse Attention: Hardware-Aligned and Natively Trainable Sparse Attention* — [arXiv:2502.11089](https://arxiv.org/abs/2502.11089), DeepSeek, 16 February 2025
- *DeepSeek-V3.2: Pushing the Frontier of Open Large Language Models* — [arXiv:2512.02556](https://arxiv.org/abs/2512.02556), 2 December 2025

---

## The one idea

Attention compares every token with every other token, so doubling the context quadruples the work — and almost all of those comparisons score near zero.

The obvious fix is to skip them. The obvious fix does not work. What works is making the model learn *where* to look while it is still being trained, rather than deciding after the fact.

## Why you cannot just drop the small scores

On a model trained with dense attention, **the top 20% of attention scores covers only about 70% of the total attention mass.**

Keep the top fifth and discard the rest and you have not thrown away noise — you have thrown away roughly 30% of the signal. The tail is small everywhere and it is not small in aggregate.

This is the number that killed seven years of bolt-on sparsity. Nearly every earlier method kept a dense pretrained model and sparsified it at inference, which NSA argues forces the model off the exact optimisation trajectory it was trained on.

## What NSA does instead

Three branches, each with its own keys and values, combined by learned gates:

| Branch | What it does |
|---|---|
| **Compress** | Blocks of 32 tokens, stride 16. Each block becomes one key via a learned MLP. A skim of the whole history. |
| **Select** | Uses the compression scores as block importance. Reads the top **16** blocks of 64 tokens at full resolution — 1 initial and 2 local blocks always kept. |
| **Window** | The most recent 512 tokens, always. |

Skim everything, read a little of it closely, never lose the recent past. Each branch gets separate keys and values to prevent shortcut learning between them.

## The surprise

Same backbone — 27B parameters, 3B active — and both versions trained on the same 270B tokens. One dense, one sparse.

| | Full Attention | NSA |
|---|---|---|
| Average over 9 pretraining benchmarks | 0.443 | **0.456** |
| GSM8K (8-shot) | 0.486 | **0.520** |
| DROP (F1, 1-shot) | 0.503 | **0.545** |
| LongBench average | 0.437 | **0.469** |
| AIME 24, 16k generation limit (after SFT) | 0.092 | **0.146** |

**NSA wins 7 of the 9 pretraining benchmarks.** That is not the usual shape of an efficiency result — normally speed is paid for in quality.

## The number to be careful with

| Claim | Status |
|---|---|
| 9.0× forward, 6.0× backward at 64k context | **Timed.** 8× A100, against Triton FlashAttention-2 on the same backend. |
| 11.6× decoding speedup at 64k | **Derived, not timed.** |

The decoding figure comes from memory-access volume: full attention reads 65,536 tokens' worth per decoding step, NSA reads 5,632. The paper's own table labels this *expected* speedup and says it is "approximately linear with the volume of memory access." The prose above that table says only "11.6× speedup."

The table is the more careful of the two. A serving team should plan with the timed numbers and treat the derived one as an upper bound.

## What shipped

DeepSeek-V3.2, December 2025, is a production model built on this. Its version — DSA — splits the job in two:

- a **lightning indexer**, deliberately cheap: few heads, FP8, and a ReLU chosen (in the paper's words) for throughput, which scores every past token;
- **fine-grained selection**, which keeps the top **2,048** key-value tokens per query.

Trained in two stages: a 1,000-step warm-up on 2.1B tokens that trains the indexer alone against a KL loss, then 15,000 steps of sparse training on 943.7B tokens.

## The catch

Core attention drops from `O(L²)` to `O(L·k)`. But something has to score every previous token to decide which `k` to keep — and the paper says plainly that **the indexer is still `O(L²)`.**

Sparse attention does not remove the quadratic work. It moves it out of an expensive kernel and into a very cheap one. That is a real win, and a different win from the one "linear attention" implies.

## What these papers do not say

- **V3.2 reports no speedup ratio at all** — only "a significant end-to-end speedup in long-context scenarios."
- Its cost curves are explicitly **estimates**, "from benchmarking the actual service deployed on H800 GPUs, at a rental price of 2 USD per GPU hour," and the per-token values exist only inside a figure. The specific ratios circulating for this model come from third parties reading that chart.
- Its quality claim is deliberately a **non-result**: "no substantial performance degradation" against the dense predecessor. Not better, not worse — which for a change this size is the claim they wanted.
- NSA's own figures disagree on training scale: the introduction says 260B tokens, Section 4.1 says 270B. The 270B above is from the methods section.

## Why this topic, this sprint

Sprint 17 found a check that passed a report about the wrong company, because `required_keys` asks whether four fields are present and nothing about what is in them. A shape check standing in for a correctness check.

B05 of this script is the same failure in someone else's work, caught before it propagated. A paper says "11.6× speedup" in prose and "expected speedup, from memory access volume" in the table directly beneath. Both are in the same document. One is a measurement and one is an upper bound, and only the table says which is which.

Reading well mostly means noticing which of the two you have been handed. So does measuring well.
