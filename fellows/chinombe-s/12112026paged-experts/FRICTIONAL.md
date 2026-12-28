# Friction log — Sprint 16 STEM topic

**Project:** Mycroft — Adaptive Model Routing & Inference Gateway
**Project manager:** Durga Sai Tanmay Sangam
**Topic:** Paged experts — a 186 GB model on a 16 GB card
**Report:** [REPORT.md](REPORT.md) · **Slides:** [slides.html](slides.html)
**Drive:** [weekly progress folder](https://drive.google.com/drive/folders/15gKaj_nCWFJynkUCNc8EGvfSx_t9daQX?usp=sharing) · [STEM topic folder](https://drive.google.com/drive/folders/1taFWUDfjol1z2_zRAc9nvzEqWsDLV7rF?usp=sharing)
**Weekly progress:** [REPORT.md](../12112026mycroft-censored-ceiling/REPORT.md)

---

## 1. The topic was twelve days old, and that cut both ways

Paged Experts was published on 2 December 2026. Writing about something that recent means the primary source is a vendor blog post and its own documentation — no independent replication, no peer review, no third party who has tried it and disagreed.

Against that: the post publishes its full benchmark table, its launch flags verbatim, its miss-rate arithmetic, and the configurations behind every row. That is a great deal more than most papers hand you. The honest framing is the one the write-up uses — these are the authors' numbers on the authors' hardware, reported precisely, and nobody has checked them yet.

**What I did about it.** Every figure is attributed to the post or its docs in the sources block, and the "what these numbers cannot say" section states the three limits the post itself states.

## 2. A third-party write-up had a better phrase than the truth

A community post describes the concurrency behaviour as a **"four-request cliff."** It is a memorable phrase and it would have made a better beat.

Neither the blog nor the documentation uses the word *cliff*. The measured series is 241.5, 238.3, 218.3, 183.1 tokens per second across four KV-cache sizes. That is a slope — a 24% decline, with no discontinuity anywhere in it.

**Resolution.** The write-up and the script both say slope, give all four points, and name the disagreement explicitly rather than quietly picking the duller word. The punchy phrase was wrong and the boring one is right.

## 3. The most quotable number in the post is labelled as an illustration

The blog writes that offloading just 6% of a *dense* model's bytes roughly doubles its step time. It is the single clearest way to convey why moving weights is expensive, and the page is explicit that it is an illustration rather than a measured result.

Reading it aloud without that label would have been a borrowed number. The script reads it aloud *as* an illustration — the narration says so in the same sentence.

## 4. I could not quote a recall figure from the 2023 paper

The precursor — Eliseev & Mazur, arXiv:2312.17238 — reports expert recall across cache sizes and lookahead depths. I wanted a number from it, because the arc "2023 research → 2026 server flag" is much stronger with one.

Those values exist only inside the paper's Figure 2. The body states the definition and the experimental setup and gives no numeric recall anywhere in its text.

**Resolution.** No recall percentage appears in the write-up. The paper is cited for its mechanism and for the figure it *does* state in text — that 45.1B of Mixtral-8x7B's 46.7B parameters are expert weights, 96.6% — which is the best one-line case for paging MoE at all.

## 5. The blog and its own documentation disagree

For the same model at the same setting, the blog reports 241.5 tokens per second and the docs report 233. Neither is wrong: the docs runs used a different `--mem-fraction-static`, which the docs state.

It is a small thing that would have been an invisible error if I had built the comparison table by pulling the most convenient row from each page.

**What I did.** Every figure in the write-up comes from the blog's table. The docs are cited for mechanism and per-expert sizes only, and the two tables are never mixed. The discrepancy is recorded here rather than silently resolved.

## 6. The interesting beat was not the one the title promises

The headline is a 186 GB model on a 16 GB card, and that is the right cold open. But the number that actually explains the feature is the miss rate: 0.80% measured against 28.9% predicted by uniform routing.

My first outline spent three beats on the model-size table and one on concentration. That is backwards — the table is the consequence and the concentration is the cause. Without it the whole thing reads as a magic trick instead of an engineering result.

**Fixed.** The 9:16 cut is built around exactly this: the bus is 16× slower, routing is 36× more concentrated than chance, here is what it costs you. Four beats, no model-size table at all.

## 7. The parallel to this sprint was almost too neat, so I checked it

Sprint 16's finding was a budget derived from an assumption dressed as a measurement. This topic's central result is a prediction — uniform routing, 28.9% — that reality beats by a factor of 36.

The temptation was to present these as the same lesson. They are not quite. Mine was a measurement corrupted by the instrument; this one is an honest analytical prediction that a measurement overturned. The shared part is narrower and worth stating exactly: in both cases the number you can derive at a desk and the number the system produces are different, and only one of them is evidence.

The closing section says that, and says which way round each one went.
