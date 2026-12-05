# SCRIPT — Ten Dimensions In A Thousand

Week ending 2026-12-04 · `ai-` track.

Narration as delivered. Kokoro `am_onyx`; measured durations are the master clock.

**Total 2:20.8** across 8 beats. Master 16:9 3840×2160.

---

### B00 — ASK · 18.94s

*ClaudeComposerAsk* — greeting `Talofa, Jainil` (Samoan)

> Talofa. This is Jainil. Everybody knows the line about high dimensions: past a few hundred, every point sits about the same distance from every other, so nearest-neighbour search stops meaning anything. It is true. I measured it. It is also the worst case, and almost certainly not the case your embeddings are in. Today: which number actually decides that, and how to measure yours.

### B01 — BLUF · 11.16s (+0.8s lead silence)

*BrutalistHesitantWriter* — types **dimensions**, deletes it, types **columns**

> Your vectors have a thousand columns. How many dimensions they actually occupy is a different number — usually a much smaller one — and that is the number that decides whether similarity search still works.

### B02 — SETUP · 18.84s

*ClaudeBarChart*

> First, the famous result, actually measured. Two thousand uniformly random points. At two columns, the nearest point is one percent as far away as the farthest — the ranking is doing real work. At fifty columns it is fifty-eight percent. At a thousand, eighty-nine. Your best match and your worst match have very nearly converged. That is the curse, and it is real.

### B03 — BODY · 20.27s

*CardSet*

> But uniformly random is the worst thing data can possibly be. Real embeddings are not scattered evenly through the whole space — they sit on a much thinner surface inside it. So here are two datasets. Both stored in five hundred and twelve columns, both in the same index, both searched the same way. One of them genuinely occupies ten dimensions. The other occupies all five hundred and twelve.

### B04 — BODY · 18.43s

*ClaudeBarChart* — the same chart as B02, with only the cause changed

> And the difference between them is the whole argument. Ten real dimensions inside five hundred and twelve columns: forty-five percent. Five hundred and twelve real dimensions in the same five hundred and twelve columns: eighty-three. The column count never moved. Nothing about the index changed. What changed is how much of the space the data actually uses.

### B05 — LAND · 30.20s

*StageRail*

> Which means the number worth quoting is not the one in your schema — and you can measure the real one in about ten lines, with no labels. Take each point's first two neighbours, take the ratio of those two distances, and the slope of that distribution is the dimension. Give it data that truly lives in ten dimensions and it answers nine point eight. At twenty-five it says twenty-one. It drifts low as the true dimension climbs, so treat it as an order of magnitude rather than a constant — but an order of magnitude is exactly the decision you are making.

### B06 — HANDOFF · 18.22s

*ClaudeComposerAsk*

> Your turn. Paste this into Claude. Take a sample of your own embedding vectors, implement the two-nearest-neighbour estimator on them, and report the intrinsic dimension next to the column count. Then ask what else could explain your retrieval quality, given that answer. Run it before you spend a sprint on dimensionality reduction you may not actually need.

### B07 — OUTRO · 3.99s

*HaiTitleOutro*

> Ten dimensions in a thousand. This is Jainil. Subscribe.

---

## Register note

Teardown: narrate the mechanism, then judge it. The judgment is B05 — measure
the number that matters, and treat the estimate as an order of magnitude.

**On the BLUF.** `dimensions` → **columns** is the whole thesis. The viewer
arrives believing a 1536-dim embedding has 1536 dimensions; it has 1536
columns. Everything after B01 is the consequence.

**On the metric.** The literature's contrast ratio spans 136 to 0.13 across
this sweep and cannot be drawn on one linear axis. `nearest / farthest` is the
same measurement bounded 0–1. Swapped for legibility, disclosed in
`FACTCHECK.md`, `PROMPTS.md` and the README — the standing line being that a
metric changed for clarity must be declared, and one changed for magnitude is
not allowed at all.

**On what is NOT claimed.** Two practical-cost beats were built and measured:
query-perturbation stability (non-monotonic) and int8 quantisation recall (no
effect). Neither survived, so the reel claims no consequence it could not
measure.
