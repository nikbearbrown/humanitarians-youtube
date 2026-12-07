# CHECKS-REPORT — written before the first slate (PROOF GATE)

The 11 beats break down as 9 SHOW, 0 HOLD, 2 CARD and 0 PUNT:
- **SHOW (9):** B00–B07 and BHTF.
- **CARD (2):** BVDT (verdict recap, exempt) and BOUT (locked outro).
- **HOLD and PUNT:** none.

| Beat | Class | On-screen artifact named in `shot.show` |
|---|---|---|
| B00 | SHOW | composer ask plus three result lines (0.9 → 0.105; 0.01 → 4.605) |
| B01 | SHOW | hesitant writer correcting "on right or wrong" → "on its bet on the truth" |
| B02 | SHOW | three probability bars, right answer tagged, wrong bars dimmed |
| B03 | SHOW | typeset L = −ln p, spotlights, curve, worked −ln 0.7 = 0.357 |
| B04 | SHOW | three answers placed on the curve, executed losses, × 44 comparison |
| B05 | SHOW | bounded vs unbounded curves; executed slope arrows 0.99 vs 0.039 |
| B06 | SHOW | executed training run: loss from ln 3, accuracy plateau at step 24 |
| B07 | SHOW | one relabelled point: 11.2 bar vs 181 typical points, 18% share |
| BVDT | CARD | verdict artifact (recap, exempt) |
| BHTF | SHOW | composer prompt plus three check lines |
| BOUT | CARD | locked title outro |

## Teaching arc

| Item | Status | Where |
|---|---|---|
| FRAMEWORK | ✓ | B02 (one question, the bar that counts) and B03 (the cost), before any example |
| WORKED EXAMPLE | ✓ | B04 runs three answers through the B03 cost; B06 runs a real training run |
| FALSIFIABILITY | ✓ | B07: the property that makes the log good (no ceiling) also lets one wrong label dominate the score |
| SCAFFOLDED TASK | ✓ | BHTF: a paste-ready prompt plus a three-point rubric tied to B06 and B07 |
| BOOKENDS | ✓ | cold open, BVDT, BHTF, BOUT; `bookend_check` PASS |
| NO-SOURCE-NO-VERDICT | ✓ | every verdict line traces to an executed number or a textbook identity (FACTCHECK #1–18) |
