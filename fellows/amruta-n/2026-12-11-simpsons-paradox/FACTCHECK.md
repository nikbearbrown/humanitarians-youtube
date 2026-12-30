# FACTCHECK — simpsons-paradox

| # | Claim (beat) | Verdict | Note |
|---|---|---|---|
| 1 | Better in every group, worse overall, in real medical data (B00) | OK | Kidney-stone study below. |
| 2 | Totals are weighted mixes; uneven allocation can reverse the trend (B01) | OK | Definition of Simpson's paradox. |
| 3 | Kidney-stone study: overall B ~83%, A ~78%; A better for small and large stones (B02) | OK | Charig CR, Webb DR, Payne SR, Wickham JE. *Comparison of treatment of renal calculi by open surgery, percutaneous nephrolithotomy, and extracorporeal shockwave lithotripsy.* BMJ 1986;292:879–882. A = open surgery, B = percutaneous nephrolithotomy. |
| 4 | Small 93% vs 87%; large 73% vs 69% (B03) | OK | 81/87, 234/270, 192/263, 55/80 — computed in `evidence/simpsons.py`. |
| 5 | A mostly used on large stones, B on small (B02, B03) | OK | A: 263 large / 87 small; B: 80 large / 270 small. |
| 6 | Dashboards, A/B tests, model evals report totals and can mislead (B04) | OK | Standard caution (e.g. segment imbalance in A/B tests). |
| 7 | "Doctors mostly used A on large stones, which are harder" (B02) | OK, simplified | The 1986 study was not randomised; allocation reflected clinical choice. |

## B03 evidence

`evidence/simpsons.py` (pure Python; stdout `evidence/simpsons.out.txt`): 93 87 · 73 69 · 78 · 83.
The code on screen is the code that ran (prints shown as `# ->` comments). Source cited on screen.

## Copy changes from the supplied sheet

1. **BOUT**: `ClaudeTitleOutro` → `HaiTitleOutro` (props `title`, `slug`), to keep `@HumanitariansAI`.
2. **B03**: comment-only table (renders entirely in grey comment colour; failed Gate V contrast on the
   survivorship-bias reel) → real Python computing the same percentages from the study's counts, with the
   source on screen (EXECUTABLE-EVIDENCE.md). `largeText: true` (GATE T §8.1). Narration unchanged.
3. **BVDT**: `artifactLines` lengthened to full sentences (same four claims, plus the narration's "which
   comparison matches your decision"). Narration unchanged.
