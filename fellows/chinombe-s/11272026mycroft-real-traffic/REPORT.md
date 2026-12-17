# Mycroft — Adaptive Model Routing & Inference Gateway

**Fellow:** Simbaremuteuro Chinombe
**Project manager:** Durga Sai Tanmay Sangam
**Sprint:** 14 of 15 — *The recommendation meets real traffic*
**Repository:** [nikbearbrown/mycroft](https://github.com/nikbearbrown/mycroft) · branch `chinombesimbaremuteuro/adaptive-model-routing`

| | |
|---|---|
| Weekly progress folder | [Drive](https://drive.google.com/drive/folders/11fBdKUO2n7DwqVTKqLPcbNH3OJBUewcx?usp=sharing) |
| STEM topic folder | [Drive](https://drive.google.com/drive/folders/1hxE7eCjpL--WWqy2w-KaODqCS9BWDnJX?usp=sharing) |
| STEM topic write-up | *Prefill-decode disaggregation — why split one job onto two pools of GPUs?* — [REPORT.md](../11272026prefill-decode-disaggregation/REPORT.md) · [FRICTIONAL.md](../11272026prefill-decode-disaggregation/FRICTIONAL.md) |
| Sprint report video | 16:9 — 2:39 · 9:16 — 1:16 |
| Commit | [`5fa83a5`](https://github.com/nikbearbrown/mycroft/commit/5fa83a5a7553da8ae1c63e934ff07f356039ea0d) |
| Findings | [FINDINGS.md §18](https://github.com/nikbearbrown/mycroft/blob/chinombesimbaremuteuro/adaptive-model-routing/scripts/gateway/FINDINGS.md) |
| Run log | [RUN_LOG.md](https://github.com/nikbearbrown/mycroft/blob/chinombesimbaremuteuro/adaptive-model-routing/logs/RUN_LOG.md) |
| Friction log | [FRICTIONAL.md](FRICTIONAL.md) |
| Slides | [slides.html](slides.html) |

---

## What I set out to do

Test my own recommendation against work I did not write.

In Sprint 8 I compared six routing policies, fitted on two benchmark runs and tested on a third held back, and shipped the winner: **always start on the cheap tier**. It came out 31% cheaper and 31% faster at the same accuracy. That result was measured entirely on 24 synthetic fixtures.

This sprint ran all eleven servable requests from `contradiction-detection-agent` once on cheap and once on mid — one attempt each, no retries, so the two tiers are compared on the same work rather than mixed into a single number.

## What the numbers say

| | cheap | mid |
|---|---|---|
| served | 10 (1 rate-limited) | 11 |
| **check passed** | **4/10 (40%)** | **7/11 (64%)** |
| total cost | $0.002686 | $0.006023 |
| mean per request | $0.000269 | $0.000548 |
| mean output tokens | 792 | 809 |
| p50 latency | 1,237 ms | 2,110 ms |

On the benchmark the two tiers were 92% against 98% — six points apart. On real work the gap is **24 points**. It runs the same direction and is four times wider.

## The comparison is contaminated, and I said so

Four of the twenty-one calls stopped at exactly 1,024 output tokens and were recorded as truncated: FXF and FXR on cheap, FXC and FXP on mid.

That 1,024 is the budget I set last sprint, from three observations. Section 17 of the findings noted that 963 of 1,024 left 61 tokens of headroom and was worth watching. It was exceeded within one sprint.

The recipe had asked for 2,000 output tokens. Sprint 11 called that figure inherited rather than needed; Sprint 13 overruled it with a measurement. Twenty-one observations say the recipe was closer to right than the measurement that overruled it.

**The two failure modes are different things and should not be pooled:**

| failure | cheap | mid |
|---|---|---|
| `missing_keys` — did not follow the output contract | 4 | 2 |
| `truncated` — hit our budget | 2 | 2 |

Excluding truncation, which is this project's defect rather than the model's: cheap 4/8 (50%), mid 7/9 (78%).

## The break-even rule lands on a knife edge

Starting cheap pays only when `c_cheap + (1 − p_cheap) · c_mid < c_mid`:

- at the observed pass rates — **$0.000597** against **$0.000548** → *mid wins*
- excluding truncated calls — **$0.000542** against **$0.000548** → *cheap wins, by $0.000006*

A rule that reduced to a hand-written table on synthetic fixtures produces a genuinely close call on real work. Which side it falls on depends entirely on a budget now known to be set too low, so **neither answer can be quoted yet**.

## The verdict, stated exactly

"Always cheap" was measured on six synthetic task types and holds there. On the one real task type that can be tested, cheap passes its free check 40% of the time against mid's 64%, and the comparison is corrupted by a token budget that truncated calls on both tiers.

**The recommendation is suspended for `contradiction_report`**, pending a re-measurement at a corrected budget. It is **not withdrawn** for the six benchmark task types, where nothing new has been measured.

## What this cannot say

- These are **check-pass rates, not correctness**. No answer key exists for real requests, and `contradiction_report` has no fixtures, so nothing here says whether a passing answer was *right* — only that it had the required shape.
- One task type, one recipe, 21 calls, one provider.
- Both tiers show large latency tails (cheap to 9.9 s, mid to 11.5 s) consistent with rate-limit pacing on a free plan. The latency figures describe this account, not the models.

## Also this sprint

The project's first live rate limit. FXL returned a 429 on the cheap tier. In serving mode the retry rule would have caught it as a retryable provider error; in measuring mode it was correctly left to fail, because a retry would have put two tiers in one row.

## Verification

271 tests pass, none touching the network. Every figure above comes from the gateway's logbook with cost frozen at log time against a versioned price table.
