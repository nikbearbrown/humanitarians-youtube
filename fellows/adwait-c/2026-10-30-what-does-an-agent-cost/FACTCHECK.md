# FACTCHECK — "What Does an Agent Cost?"

Source of truth is `cost.py`, which ships in this folder, and one real run of it captured in
`SOURCES.md`. It has no dependencies and reproduces with `python3 cost.py`. Nothing on screen
was retyped.

| # | Claim (beat) | Verdict | Basis |
|---|---|---|---|
| 1 | "$0.0044 for the one-shot estimate" (B02) | **ACCURATE** | Live run: `what the price list implies 1,020 in 90 out $0.0044`. |
| 2 | "3 steps 4.1x, 6 steps 11.5x, 12 steps 36.2x" (B05) | **ACCURATE** | Live run, the three ratio columns, computed against the one-shot baseline in the same run. |
| 3 | "One retry at step 4 takes 11.5x to 14.7x" (B06) | **ACCURATE** | Live run: `6 steps, one retry at step 4 ... 14.7x`, against `a 6 step agent loop ... 11.5x`. |
| 4 | "That retry alone cost $0.0141, 3.2x the whole one-shot estimate" (B06) | **ACCURATE** | Live run final line, computed as `retried - clean` over `base`. |
| 5 | "Every step re-sends the whole history" (B01, B04) | **ACCURATE** | `agent_run`: `tokens_in += SYSTEM + TASK + history`, inside the per-step loop. Shown verbatim at B04. |
| 6 | "Changing model moves the unit price, not the multiplier" (B07) | **ACCURATE, by construction** | `PRICE_IN`/`PRICE_OUT` are scalars applied after token counting; the step/history arithmetic is independent of them. Re-run with any prices to confirm. |
| 7 | Prices of $3 and $15 per million (B02) | **ASSUMPTION, labelled** | `PRICE_IN`/`PRICE_OUT` at the top of `cost.py`. Representative, not quoted from any vendor's current price list, and the video never names a vendor. |
| 8 | 900 / 120 / 90 / 450 token constants (B02, B08) | **ASSUMPTION, labelled** | `SYSTEM`, `TASK`, `THOUGHT`, `OBSERVATION` in `cost.py`. B08 states on screen that every figure depends on them. |
| 9 | "12 steps is an ordinary research task" (B05) | **EDITORIAL** | A judgement about typical agent runs, phrased as one. Nothing in the run measures it. |
| 10 | "A success log hides every retry" (B09) | **EDITORIAL** | A claim about logging practice, not about this code. |

## What this video does not claim

- No vendor, model or current price is named. The prices are illustrative constants.
- No measurement of real-world step counts or retry rates is offered; the viewer is explicitly
  asked to supply their own in BHTF.
