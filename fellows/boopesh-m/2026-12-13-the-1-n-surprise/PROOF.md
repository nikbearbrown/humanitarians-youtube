# PROOF — honest 12-point self-review (0–2 each)

**Week covered:** 6–12 Dec 2026
**Built:** started 7 Dec 2026 (code, script, narration), finished 12 Dec 2026 (renders; Saturday evening, New York time, which is 13 Dec in UTC), within the week; merged to main on 17 Dec

Scored against what is in this folder, not against intent.

| Criterion | Score | Why |
|---|---|---|
| Explicit framework | 2 | One idea, named on screen and in the narration: estimation error eats the optimiser's edge; one formula (Sharpe ratio = average return / risk) |
| Reusable rubric | 1 | "Beat the simple rule out of sample before you trust it" works for any learned model; stated as a rule, not spelled out as a checklist |
| Worked example | 2 | One typical (median) history worked through: estimates off by about 7 points, asset 1 estimated at 20%, bought at +52% where the true best mix shorts it; then 1,000 histories scored (0.74 / 0.37 / 0.32) |
| Falsifiability / edge | 2 | True parameters known, so every score is checked against the truth; a realised-returns check with 120 new months; a second scenario (differences halved); the paper's own Proposition 1 re-run; the generous calibration and the synthetic market said aloud |
| Active task | 2 | B80 asks for a guess before running code (50 assets: more data or less?); the answer is in results.json (Proposition 1: 6,470 vs 3,239 months) |
| Friction | 1 | FRICTIONAL.md logs the blocked paper hosts, the market redesign, the grid refinement and the B50 audio mismatch found on 13 Dec; the film itself shows the method's limits, not the build's friction |
| **Total** | **10 / 12** | |
