# Mycroft — Adaptive Model Routing & Inference Gateway

**Fellow:** Simbaremuteuro Chinombe
**Project manager:** Durga Sai Tanmay Sangam
**Sprint:** 13 of 15 — *Serve a real Mycroft request end to end*
**Repository:** [nikbearbrown/mycroft](https://github.com/nikbearbrown/mycroft) · branch `chinombesimbaremuteuro/adaptive-model-routing`

| | |
|---|---|
| Weekly progress folder | [Drive](https://drive.google.com/drive/folders/1QxrAMGqm9PJkhF-gYrWaFUwgBMUwVL0C?usp=sharing) |
| STEM topic folder | [Drive](https://drive.google.com/drive/folders/1YCCzTDUYAD7oMaKjbV11Um6pLdbNCrm5?usp=sharing) |
| STEM topic write-up | *AI overthinking — when should a reasoning model stop?* — [REPORT.md](../11202026ai-overthinking/REPORT.md) · [FRICTIONAL.md](../11202026ai-overthinking/FRICTIONAL.md) |
| Sprint report video | 16:9 — 2:57 · 9:16 — 1:15 |
| Commit | [`5ceae8c`](https://github.com/nikbearbrown/mycroft/commit/5ceae8c18c3ebe8723bb6d9adf5bf86c9d80db49) |
| Findings | [FINDINGS.md §17](https://github.com/nikbearbrown/mycroft/blob/chinombesimbaremuteuro/adaptive-model-routing/scripts/gateway/FINDINGS.md) |
| Run log | [RUN_LOG.md](https://github.com/nikbearbrown/mycroft/blob/chinombesimbaremuteuro/adaptive-model-routing/logs/RUN_LOG.md) |
| Friction log | [FRICTIONAL.md](FRICTIONAL.md) |
| Slides | [slides.html](slides.html) |

---

## What I set out to do

Stop benchmarking and serve one request the project actually wrote.

Everything through Sprint 12 was measured on 24 synthetic fixtures I wrote myself. Sprint 10 had already found that Mycroft has made no live model calls at all — every recipe is gated and in sample mode, and 493 of the 509 model requests in the repository are the gateway's own test traffic. So the gateway had never touched work anybody else authored.

The target was `contradiction-detection-agent`, a recipe that had prepared eleven requests and sent none of them.

## What happened

It took three live calls and two fixes. Both fixes were defects in the gateway, not in the recipe.

**1. The budget override reached the plan and not the call.**
I asked for a measurement at 2,000 output tokens. It ran at policy's 512. The answer truncated on the cheap tier, escalated, truncated again on mid, and came back empty — for $0.000552. The printed plan said 2,000 the entire time, which is why it took three calls to see.

`gateway.handle` now accepts `max_tokens`, and the override follows the request onto the retry. Retrying a truncated answer at the budget that truncated it buys nothing.

**2. The topic matched and the contract did not.**
The request had been mapped onto the `contradiction_detection` task type, whose validator demands a verdict and a supporting quote. The recipe does not produce that. It produces a flag report: `ticker`, `company`, `resolve_id`, `flags`.

So the gateway served the request correctly and then rejected a perfectly good answer against a checker that was never written for it. Twice, at 464 and 803 output tokens.

That mapping was a human judgment, recorded as one, and only a live call could have shown it was wrong. Policy 0.4.0 adds a `contradiction_report` task type for the contract the recipe actually has. I had promised adoption without a rewrite, so the gateway gained the recipe's contract rather than the recipe adopting the gateway's.

**3. A budget set by measurement instead of by judgment.**
Observed output across the three runs: 464 tokens on cheap, 803 on mid, 963 on the run that passed. The task type carries `max_tokens_override: 1024` rather than raising every tier's budget — raising the tier budget would weaken truncation detection for every other task type, because truncation is only detectable against the budget you gave.

## Result

One real request, routed to the cheap tier, 963 output tokens, check passed, **$0.000319**. The recipe's whole eleven-request workload would cost about $0.0035.

Which recipe action maps to which task type now lives in policy (`serves_actions`) instead of a lookup table inside a tool, so the two cannot drift apart.

## What I flagged for the next sprint

963 of 1,024 is 61 tokens of headroom. That is the same shape as the strong tier in Sprint 2 — 245 of 256 — shortly before it started truncating. I wrote in the findings that 1,280 may be the honest number and that it should be watched. It was exceeded in the next sprint.

`contradiction_report` has no benchmark fixtures. `test_fixtures.py` names the gap in a `WITHOUT_FIXTURES` list that **fails the moment the gap closes**, so the exemption cannot rot quietly.

## Verification

271 tests pass, none of them touching the network. Every claim above traces to a logged run — the cost figures come from the gateway's own logbook, not from a price list.
