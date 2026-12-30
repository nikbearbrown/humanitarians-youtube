# Friction log — Disaggregated Inference

**Project:** Mycroft — Adaptive Model Routing & Inference Gateway
**Project manager:** Durga Sai Tanmay Sangam
**Week:** 25 December 2026 · STEM topic
**Primary source:** [arXiv:2504.02263](https://arxiv.org/abs/2504.02263) — MegaScale-Infer (v4)
**Report:** [REPORT.md](REPORT.md) · **Slides:** [slides.html](slides.html)
**Drive:** [STEM topic folder](https://drive.google.com/drive/folders/12F0vXfqPSc_DYILYvGHiRd5PCiYwq_N8?usp=sharing) · [weekly progress folder](https://drive.google.com/drive/folders/1lsZbRj89AGCRFOXec6SxIhQNFo0Jt1Ae?usp=sharing)
**Weekly progress:** [REPORT.md](../12252026mycroft-silent-omission/REPORT.md) · [FRICTIONAL.md](../12252026mycroft-silent-omission/FRICTIONAL.md)

---

## 1. The topic overlapped a video I had already made

"Disaggregated Inference" as given would have been roughly eighty percent a repeat of November's *Prefill vs. Decode Disaggregation* — same papers (DistServe, Mooncake), same architecture, same trade.

**What I did instead.** Found the part that was genuinely new and made this the sequel: the second cut, inside the layer, and the reason it had to exist. That reframing is better than the original brief, because it lets the new video *correct* the old one rather than restate it. The first video rested on "the FFN is the compute-bound part." MoE breaks that.

**The lesson that generalises.** When a topic overlaps earlier work, the interesting question is not "what can I add" but "what did the earlier version assume that has since stopped being true."

## 2. Three widely-quoted numbers are not in the paper

Secondary summaries of MegaScale-Infer circulate **6.2×**, **2.56×** and **7.11×** figures. The search result that surfaced the paper flagged one of them itself as coming from an auto-generated summary.

I could not confirm any of the three in the paper's own text. None appears in the report or the slides.

**This is the second time in two STEM topics.** The sparse-attention write-up hit exactly the same thing: the widely-circulated DeepSeek-V3.2 cost figures are third-party readings of a figure's image, not claims the paper makes. Both times the number was plausible, specific, and repeated confidently across several sites.

**The lesson that generalises.** A number's circulation is not evidence of its provenance. The check that works is cheap: open the paper and search for the digits.

## 3. The abstract was not enough, and the PDF would not extract

The first fetch got the abstract only — which gives "up to 1.90× higher per-GPU throughput than state-of-the-art solutions" and names neither the baseline systems, the hardware, nor the models. The PDF returned raw bytes rather than text.

The arXiv HTML rendering had everything: 64 A100s, vLLM and TensorRT-LLM as the baselines, Mixtral 8x22B / DBRX / Scaled-MoE, median input 571 and output 159 tokens, a 150 ms TBT constraint.

**Worth recording because the abstract's version is the one that travels.** "Up to 1.9× over state-of-the-art" sounds general. The paper's actual claim is narrower in every direction, and all of the narrowing is in sections the abstract does not mention.

## 4. The headline figure is decode-only, and I nearly missed it

The 1.9× is measured with prefill excluded. The paper is explicit that this approach does not improve the prefill stage under homogeneous deployment.

That is a reasonable way to evaluate a decode-side technique. It stops being reasonable the moment someone quotes it as an end-to-end speedup, which is exactly what a headline figure invites.

## 5. The 25% utilization figure is arithmetic, not measurement

§2.3 derives it: an A100 needs ~156 tokens to be compute-bound, top-2-of-8 leaves ~39 tokens per expert, so theoretical MFU is 2/8 = 25%. The paper is honest that this is a roofline estimate.

It is also the number most likely to be repeated as though a profiler produced it. The script and the report both say which kind of number it is — that distinction is the thing this channel does that a summary does not.

## Open at the close

- **§7.2, §7.4, §7.3 and §8 were read as summary, not verbatim.** The per-baseline breakdown behind the 1.9×, the ping-pong ablation, and the full M2N results are therefore not confirmed at the same standard as the rest. Anyone putting those on screen should read the tables directly first.
- **The heterogeneous cluster's GPU count is not stated** in any section I read — only that H20 handles attention and L40S handles experts.
- **No analysis of small batches, short sequences or low request rate.** The conditions under which disaggregation stops paying are the obvious next question and the paper does not take it up.
