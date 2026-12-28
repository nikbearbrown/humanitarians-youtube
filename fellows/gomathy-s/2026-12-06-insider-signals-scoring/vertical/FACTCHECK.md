# FACTCHECK — From 50,000 Insider Buys to 518 Strong Signals

| # | Beat | Claim | Verdict | Source |
|---|---|---|---|---|
| 1 | B00 | Opening line "Hi, I am Gomathy, and this video is about …" | ✓ PASS: exact required form (FELLOWS-SUBMISSION.md); AI voice disclosed on screen for all of B00 | docs/FELLOWS-SUBMISSION.md |
| 2 | B00, B02 | 50,446 eligible buys | ✓ PASS | PRE_REGISTRATION l.275; RUN_LOG; status.md |
| 3 | B02 | 78,495 − 15,449 = 63,046; 63,046 − 12,600 = 50,446 | ✓ PASS: chain asserted in `scenes.py`; 15,449 derived from the RUN_LOG funnel | RUN_LOG l.193–194; PRE_REGISTRATION l.274–275 |
| 4 | B02 | 508 of 4,005 issuers are funds; 0 unknown | ✓ PASS | fund_lookup_summary.json; PRE_REGISTRATION l.273 |
| 5 | B03 | Cluster = ≥ 2 distinct insiders in a 30-day window from the anchor filing; second insider sets the signal date; joint filers count once | ✓ PASS (simplified; timeline is an illustration) | PRE_REGISTRATION Rule 13 l.283–296 |
| 6 | B04 | Score = Σ role weight × size factor; weights 3/3/2/1.5/1/0.5; size factors 0/1/2/3 | ✓ PASS | PRE_REGISTRATION l.303–327 |
| 7 | B04 | Example 3×2 + 2×1 = 8 | ✓ PASS as arithmetic; labelled "Illustration, not a real cluster" | — |
| 8 | B05 | T_strong = 12 = 90th percentile (nearest rank) of scores; computed from scores only | ✓ PASS | PRE_REGISTRATION l.329–332; RUN_LOG l.192 |
| 9 | B05 | ⌈0.9 × 4,341⌉ = 3,907 | ✓ PASS: 0.9 × 4,341 = 3,906.9 → 3,907 (asserted) | derived |
| 10 | B06 | STRONG also needs ≥ 3 insiders or ≥ 2 incl. CEO/CFO, and no 10b5-1 plan/unknown member | ✓ PASS | PRE_REGISTRATION l.336–337 |
| 11 | B07 | 4,341 clusters = 518 STRONG + 3,823 WATCH; SKIP 23,303 (46.19%); 160 + 358 by period | ✓ PASS (sums asserted) | RUN_LOG l.185–190 |
| 12 | B08 | G4 28 of 28 PASS; G5 25 of 25 links resolve; no returns read | ✓ PASS | RUN_LOG l.10, l.29, l.115; status.md l.17 |
| 13 | B09 | Backtest hasn't been run | ✓ PASS | RUN_LOG (838dde3) "Rule 14 not run"; status.md l.55 |
| 14 | all | No result about returns stated or implied | ✓ PASS: none stated; B01 shows "is a sign the stock will rise." only as the misconception, deleted on screen and replaced; B09 says "STRONG = a label / Not a result" | — |

Algebra checked separately from typography (MATH-TYPESETTING.md): B02
subtraction chain exact; B04 3·2 + 2·1 = 8; B05 ⌈3,906.9⌉ = 3,907; B07
518 + 3,823 = 4,341 and 23,303 / 50,446 = 0.46194 → 46.19%. All asserted in
`scenes.py` (both orientations); a failed assert stops the render.
