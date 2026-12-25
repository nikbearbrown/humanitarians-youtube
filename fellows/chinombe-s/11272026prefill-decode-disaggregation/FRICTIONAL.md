# Friction log — Sprint 14 STEM topic

**Project:** Mycroft — Adaptive Model Routing & Inference Gateway
**Project manager:** Durga Sai Tanmay Sangam
**Topic:** Prefill-decode disaggregation — why split one job onto two pools of GPUs?
**Commit:** [`5fa83a5`](https://github.com/nikbearbrown/mycroft/commit/5fa83a5a7553da8ae1c63e934ff07f356039ea0d)
**Report:** [REPORT.md](REPORT.md) · **Slides:** [slides.html](slides.html)

---

## 1. Two DistServe figures presented as one result, and I cannot confirm they are

The numbers in play are 7.4× more requests served and a 12.6× tighter SLO, hit on over 90% of requests. They are carried over unchanged from the earlier **Prefill vs. Decode** explainer's sourcing rather than re-fetched for this one.

Presented side by side, they read as a single configuration doing both at once. That is a strong claim and I did not verify it. A paper reporting "N× more requests **or** M× tighter latency" is describing two operating points on a curve, not one win — and I have seen the pair quoted both ways.

**Status.** Flagged in the report, not silently smoothed over. Neither figure should be reused in a slide, a report, or a conversation until someone has the abstract open.

**Root cause.** Reusing a figure from an earlier video felt like reusing something already paid for. It is not — the earlier video's framing was verified for the earlier video's sentence, and this one puts the two numbers in a new grammatical relationship that the source may not support.

## 2. "525% more throughput" and "five times the throughput" are not the same number

The on-screen text says **up to 525% more throughput**. The narration says **up to five times the throughput**.

Those disagree. 525% *more* is 6.25× the baseline; 525% *of* the baseline is 5.25×. "Five times" matches neither cleanly, and a viewer who reads the card and hears the line gets two different claims about the same measurement.

**Fix direction.** Say "up to 5.25× the baseline" in both places, or quote the source's own phrasing verbatim in both places — but do not let a card and a voice track paraphrase the same percentage independently. This is the same class of defect as the spoken cost figures in [Sprint 13's log](../11202026ai-overthinking/FRICTIONAL.md) §1: percentages and fractions-of-a-unit are where a narration quietly drifts from its own screen.

**Status.** Open. Both the card and the line need one wording, chosen once.

## 3. Numbers left out because the fetch could not confirm them

A secondary summary of the Mooncake paper mentioned 20%/40% throughput gains over vLLM in a later section, and a note that a 2-prefill/2-decode configuration had *worse* time-to-first-token from pool-ratio imbalance.

Neither could be verified against the paper's own text in the fetch used here, so neither appears.

**What it cost.** The second one is the more painful omission, because it is the only concrete evidence that getting the pool ratio wrong actively hurts — which is the most useful warning the topic could have carried. The report says the magnitude depends on your pool ratio; it cannot show what happens when that ratio is wrong. Verifying that against the paper's Section 8 is the obvious next action.

## 4. A sequel has to re-teach its own premise, and there is no good length for that

This topic only makes sense after the prefill/decode distinction and the shared-GPU collision. The earlier explainer covers both, and the audience for this one has mostly not watched it.

Too short a recap and the rest is noise. Too long and the video is a worse version of a video that already exists. The compromise — one beat that restates the collision as a fact and immediately names the two fixes, so the recap is also the setup — is the best I found, and it still spends roughly a fifth of a three-minute runtime on ground already covered.

**Carried forward.** Sequels in this series should assume the premise in one sentence and put the recap on screen rather than in the narration, where a returning viewer can skip what they already know.

## 5. This project has nowhere to apply any of it, and the topic nearly pretended otherwise

Mycroft calls a hosted provider. There are no pools, no KV cache under our control, no network between phases, and no scheduler to write. The gateway's entire routing decision is which *tier* to buy, not which machine to land on.

The first draft of the closing beat reached for a "and this is why the gateway's routing matters" line. It does not follow — tier routing and phase disaggregation are decisions at different layers, by different parties, and claiming kinship between them would be exactly the kind of unearned connection this project is supposed to catch.

**What the closing beat says instead.** Measure the collision on one GPU before splitting the pools. That is advice for someone who runs their own serving stack, and the honest position is that we are not that someone.
