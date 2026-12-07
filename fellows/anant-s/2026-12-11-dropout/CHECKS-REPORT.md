# CHECKS-REPORT — written before the first slate (PROOF GATE)

The 11 beats break down as 9 SHOW, 0 HOLD, 2 CARD and 0 PUNT:
- **SHOW (9):** B00–B07 and BHTF.
- **CARD (2):** BVDT (verdict recap, exempt) and BOUT (locked outro).
- **HOLD and PUNT:** none.

| Beat | Class | On-screen artifact named in `shot.show` |
|---|---|---|
| B00 | SHOW | composer ask plus three result lines (medians 0.0066 / 0.106 vs 0.017 / 0.069; 7 of 10) |
| B01 | SHOW | hesitant writer correcting "makes a network worse" → "helps a network generalize" |
| B02 | SHOW | drawn network, 20 noisy points, the overfit curve, train 0.0063 / test 0.58 |
| B03 | SHOW | six recorded masks switching neurons off step by step |
| B04 | SHOW | typeset out = m·h/(1 − p), worked 1.6-or-0, executed running mean 0.8 |
| B05 | SHOW | the two fits side by side; 10 paired dataset results with medians |
| B06 | SHOW | thinned networks, their average, the full network on it; gap 0.036 vs spread 0.14 |
| B07 | SHOW | executed sweep of dropout rates; p = 0.9 underfits; 3 of 10 losses |
| BVDT | CARD | verdict artifact (recap, exempt) |
| BHTF | SHOW | composer prompt plus three check lines |
| BOUT | CARD | locked title outro |

## Teaching arc

| Item | Status | Where |
|---|---|---|
| FRAMEWORK | ✓ | B02 (the problem: a too-big network memorizes noise) and B03 (the mechanism), before any result |
| WORKED EXAMPLE | ✓ | B04 (one neuron's bookkeeping) and B05 (the same network with dropout, then 10 datasets) |
| FALSIFIABILITY | ✓ | B07: too much dropout underfits, and dropout lost on 3 of 10 datasets |
| SCAFFOLDED TASK | ✓ | BHTF: a paste-ready prompt plus a three-point rubric tied to B04, B05 and B07 |
| BOOKENDS | ✓ | cold open, BVDT, BHTF, BOUT; `bookend_check` PASS |
| NO-SOURCE-NO-VERDICT | ✓ | every verdict line traces to an executed number or a cited source (FACTCHECK #1–16) |
