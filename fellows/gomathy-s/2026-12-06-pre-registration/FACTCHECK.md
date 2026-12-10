# FACTCHECK — Why You Decide the Rules Before You See the Results

| # | Beat | Claim | Verdict | Source |
|---|---|---|---|---|
| 1 | B00 | Required opening "Hi, I am Gomathy, and this video is about …" | ✓ present, first words of B00 | FELLOWS-SUBMISSION.md |
| 2 | B01 | Pre-registration = writing your plan down before you see the data | ✓ PASS (COS: "specifying your research plan in advance of your study and submitting it to a registry"); "before you see the data" ≈ "in advance of your study" (INFERENCE, wording) | COS prereg page |
| 3 | B01 | AI narration disclosed on screen | ✓ footer for the whole beat | — |
| 4 | B02 | One data set allows many analyses; try enough and one works by luck | ✓ PASS as illustration; COS: same data can't generate and test a hypothesis; tree is constructed (INFERENCE) | COS; scenes.py |
| 5 | B03 | 1 − 0.95²⁰ ≈ 0.64 | ✓ PASS: exact 0.641514, simulation 0.6421 (seed 20261206); assumptions on screen | evidence/twenty_tests.py |
| 6 | B04 | Hypothesis, outcome and test written first and submitted to a registry | ✓ PASS: "submitting it to a registry"; the three items are the plan's content (INFERENCE, list) | COS |
| 7 | B05 | Unplanned analyses labeled exploratory | ✓ PASS: COS FAQ | COS |
| 8 | B06 | First rules (1–6) written before any price existed | ✓ PASS: Rules 1–6 (4–5 Nov) state "Not computed: prices, returns …" | PRE_REGISTRATION.md @ 9a21a37 l.12–19, l.51–54, l.90–92, l.103–106 |
| 9 | B06 | Every later rule (7–14, amendment, clarifications) before any return was viewed | ✓ PASS: each entry records its state ("before any returns were computed" for 7–8; "before any returns were viewed" for 9–14); per-buy returns computed 9 Nov, never viewed | l.117–118, l.148–151, l.173, l.217, l.231–234; Amendments; HEAD Rule 13 clarifications |
| 10 | B06/B07 | Rules 12–14 incl. backtest registered 5 Dec (commit 9a21a37), before any return viewed | ✓ PASS | l.229–236; git show 9a21a37 |
| 11 | B07 | Primary outcome 21-day abnormal return; two-sided; Holm-adjusted; frozen once any return is viewed | ✓ PASS; "one test" simplified (INFERENCE) | Rule 14 l.341–356 |
| 12 | B08 | Doesn't stop change; forbid exploring; separates planned/unplanned | ✓ PASS: COS FAQ | COS |
| 13 | B08 | Doesn't guarantee a true result | INFERENCE (COS: "necessary but not sufficient") | COS |
| 14 | B08/B09 | Mycroft: 1 amendment, Rule 8, 2026-11-13, reason logged | ✓ PASS: unchanged at HEAD | Amendments l.360–367 |
| 15 | B09 | Backtest not yet run / result isn't in | ✓ PASS | status.md @ 2c52d54 |
| 16 | all | No Mycroft return, p-value or result stated | ✓ none | — |
| 17 | all | Nosek et al. 2018 | NOT USED (unverifiable in session) | — |

Algebra checked separately from typography (MATH-TYPESETTING.md): 0.95²⁰ =
0.358486; 1 − 0.358486 = 0.641514 → "≈ 0.64" (approximation, hence ≈); 3 × 2 × 2 = 12.
