# Friction log — Sprint 17 STEM topic

**Project:** Mycroft — Adaptive Model Routing & Inference Gateway
**Project manager:** Durga Sai Tanmay Sangam
**Topic:** Sparse attention — most of that matrix is zero
**Report:** [REPORT.md](REPORT.md) · **Slides:** [slides.html](slides.html)
**Drive:** [weekly progress folder](https://drive.google.com/drive/folders/1Gig_HgMelckW8ichDe1VqoIYL-Wi52Kb?usp=sharing) · [STEM topic folder](https://drive.google.com/drive/folders/1q8qv5bCCKaIOVN7ZZCgt50Ro04D7y9Ns?usp=sharing)
**Weekly progress:** [REPORT.md](../12182026mycroft-answer-key/REPORT.md)

---

## 1. The most-quoted numbers about this topic are not in the paper

Search for DeepSeek-V3.2's sparse attention and you get a clean pair of figures: about 3.6× cheaper prefill and 8.6× cheaper decode at 128K context, often with per-million-token dollar amounts attached.

Those numbers are **not in the paper's text.** They are third parties reading values off Figure 3's image. The paper states no speedup ratio anywhere — the strongest thing it says is "a significant end-to-end speedup in long-context scenarios" — and it labels its cost curves as estimates, "from benchmarking the actual service deployed on H800 GPUs, at a rental price of 2 USD per GPU hour."

**What I did.** Checked the paper directly instead of the summaries, then wrote a beat about the gap rather than repeating the figures. Had I worked from search results this script would have led with a number the source does not contain.

**Why it nearly happened.** The figures are plausible, consistent across several write-ups, and attributed to the paper in all of them. Consistency across secondary sources is not corroboration; it is usually one source, copied.

## 2. A paper that contradicts itself between its prose and its own table

NSA's Section 5.2 says it achieves "up to 11.6× speedup at 64k context-length" for decoding. Table 4, immediately below, is titled as memory-access volume per decoding operation, labels the same column **"Expected Speedup,"** and notes that it is "approximately linear with the volume of memory access."

So the 11.6× is arithmetic on token counts — 65,536 read versus 5,632 — not a stopwatch. The forward and backward figures in the same section, 9.0× and 6.0×, *are* timed against a FlashAttention baseline.

**Resolution.** B05 is built entirely on this distinction, and it became the handoff question. It is also the best teaching example I have found for the difference between an upper bound and a result, because both versions are in the same document, four lines apart.

**Not a criticism of the paper.** The table is careful. The prose is the loose one, and the table is what got published alongside it.

## 3. The topic was nearly two years out of date before I checked

NSA is from February 2025. My first outline treated it as the current state of the art.

A check on what had happened since turned up a considerable amount — DSA shipping in DeepSeek-V3.2, and several 2026 designs from other labs. Without that check the script would have ended on a research result rather than on a model you can actually call, which for an infrastructure channel is the wrong ending.

**What I kept out.** The 2026 systems are named in my notes but appear nowhere in the script. I read two papers properly; I did not read theirs, and namechecking work I have not read is how the problem in §1 starts.

## 4. "Linear attention" is the wrong summary and I had written it

My first draft of the verdict said sparse attention makes attention linear in context length. The V3.2 report says, plainly, that the lightning indexer "still has a complexity of O(L²)."

Core attention does drop to `O(L·k)`. But something must score every past token to pick the k, and that something is quadratic. The honest summary is that the quadratic term is demoted to a cheap FP8 kernel, not removed.

**Status.** B07 exists only because I caught this, and it is the beat I would least like to have shipped without.

## 5. The thing that makes this topic worth the week

Sprint 17's own finding was a shape check standing in for a correctness check — `required_keys` passing a report about the wrong company.

B05 is that failure in someone else's work, caught before it propagated into mine: a figure that reads as a measurement and is actually an upper bound, with the distinction stated only in a table caption. Same error class, different direction. I spent the sprint arguing that a number's meaning matters more than its precision, and then nearly quoted 11.6× without checking what it measured.

---

## Open at the close

| Item | Status |
|---|---|
| The 2026 sparse-attention designs from other labs | Named in notes, not read, deliberately absent from the script |
| Figure 3's actual per-token values | Only in the PDF image; not extracted, so not quoted |
| Whether the derived 11.6× holds as wall-clock | Nobody has published a timed decode comparison I could find |
