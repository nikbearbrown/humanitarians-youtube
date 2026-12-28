# PROOF — Review Results: "Price the Risk." (Expected Monetary Value)

*Reviewed with the PROOF protocol from the rendered 4K frames + narration of both cuts.
Creator: for Sanjana / @HumanitariansAI. Genre: cli-explainer (project management) — full
teaching rubric plus the production gate and no-fabrication rules.*

---

## Verdict

**clear-for-public.** Production gate **PASS**. Teaching rubric **strong**. No fabrication.

> Decision analysis made concrete. The "free" option (accept, $0 upfront) looks cheapest — until
> you price the 30% × −$50k risk in and it becomes the *worst* at −$15k. The film shows the upfront
> ranking winning first, then recomputes the same options by EMV and the order flips, with the real
> `emv.py` running both views and the branch math on every card. It also does the honest thing: it
> warns that expected value is an average and only as good as the probabilities you feed it.

Both the 16:9 and 9:16 cuts earn the same verdict.

## Production gate (binary)

| Check | Result | Note |
|---|---|---|
| Evidence legible at assertion | **PASS** | Option names, branch math, EMV values, BEST flag and code all read as named. GATE T passes on both cuts. |
| Sources on screen | **PASS** | Cards are the exact output of `src/emv.py` (−$10.5k / −$12k / −$15k). See `../FACTCHECK.md`. |
| No fabrication | **PASS** | No invented metrics. EMV is standard decision analysis; the scenario is a labelled worked example. |
| Show over say | **PASS** | The upfront→EMV re-rank is *shown*; the trap option flips from "best" to terracotta "bad". |
| Native 4K | **PASS** | 16:9 = 3840×2160, 9:16 = 2160×3840, H.264 yuv420p +faststart. |

## Teaching rubric

| Criterion | Score | Note |
|---|---|---|
| Framework before examples | **2** | B01 states EMV = upfront + Σ(p × impact) before any option. |
| Show over say | **2** | The card re-rank is the argument. |
| One honest revision | **2** | "cheapest upfront" → "highest EMV" is a single motivated change on the same options. |
| Falsifiability / limits | **2** | B08: EMV is an average over many bets; only as good as the input probabilities. |
| Scaffolded task | **2** | B09 gives Sanjana the exact list-options-and-outcomes prompt + a calibration check. |
| Register / brand | **2** | Claude palette; terracotta marks only the trap option; @HumanitariansAI throughout. |

## The one thing to watch

**Garbage probabilities in, garbage EMV out — and it's an average.** The film says both: a single
−$50k hit still lands even at 30% on a one-shot decision, so weigh what you can absorb, and
sanity-check the probabilities before trusting the ranking. Keep that caveat in.

## What works (keep)

- **The flip:** the "free" option going from best to worst once risk is priced in — the whole point, shown.
- **Branch math on every card**, so the EMV isn't a black box.
- **Honest limits** (average; calibrate inputs) stated plainly.
- **Legible and on-brand** at native 4K in both aspects.

### Scorecard

| | 16:9 | 9:16 |
|---|---|---|
| Production gate | PASS | PASS |
| Teaching rubric | strong | strong |
| Verdict | clear-for-public | clear-for-public |
| Resolution | 3840 × 2160 | 2160 × 3840 |
