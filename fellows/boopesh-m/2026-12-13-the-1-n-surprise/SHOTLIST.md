# SHOTLIST — The 1/N Surprise (16:9, 3840×2160)

**Week covered:** 6–12 Dec 2026
**Built:** started 7 Dec 2026 (code, script, narration), finished 12 Dec 2026 (renders; Saturday evening, New York time, which is 13 Dec in UTC), within the week; merged to main on 17 Dec

Typed work order. Every slot is generated (Remotion or Manim). There are no pantry or human media slots.
Measured narration (16:9, Kokoro am_onyx, speed 1.0): B00 12.02 s, B10 10.22, B20 16.27, B30 15.94, B40 16.97,
B50 14.59 (re-voiced 13 Dec), B60 17.69, B70 16.37, B80 14.45, B90 6.50. Total 141.02 s.

| Beat | Act | Lane | Source / slot | What the viewer watches |
|---|---|---|---|---|
| B00 | INTRO | Remotion `ClaudeComposerAsk` → media/B00.mp4 | greeting "Hi, Boopesh", topic "Irreducibly Human", folder chip @HumanitariansAI, model "Claude" | the ask types in ("Why does a portfolio optimiser that learns from data often lose to splitting money equally?"), then three result lines land |
| B10 | OVERVIEW | Remotion `BrutalistHesitantWriter` → media/B10.mp4 | one line + one correction: "Smart weights beat equal weights." → "Smart weights often lose to equal weights." | "beat" turns accent and is replaced; three cards (equal split · optimiser · the catch) |
| B20 | THE SETUP | Manim `B20_Setup` → manim/B20.mp4 | results.json params, true_weights | ten teal bars (true 1%…10% a year), risk 20% each; three cards: equal split (flat 10%), knows the truth (−80%…+100% ramp), the optimiser (5 years of data); SYNTHETIC MARKET tag |
| B30 | NOISY ESTIMATES | Manim `B30_Estimates` → manim/B30.mp4 | results.json example_60, mu_error_60 | true bars vs the median history's 5-year estimates (accent dots); chips "7 pts" vs "1 pt"; asset 1 true 1%, estimated at 20%; its weights (+52%) against ghost outlines of the true best mix |
| B40 | THE SCORE | Manim `B40_Score` → manim/B40.mp4 | results.json sharpe_opt, sharpe_ew, windows[60], hist_60; assets/sharpe-fraction-ink.svg | Sharpe ratio = average return / risk; bars 0.74 / 0.37 / 0.32 (accent, average of 1,000 histories); histogram of the 1,000 scores with the equal-split line; "44.5% beat" |
| B50 | MORE DATA | Manim `B50_MoreData` → manim/B50.mp4 | results.json windows, crossover (both scenarios) | share of 1,000 histories beating the equal split vs years of data (log axis 5–500); 9-in-10 line; markers at 20 years (main) and 110 years (differences halved) |
| B60 | REAL DATA | Manim `B60_Paper` → manim/B60.mp4 | DeMiguel, Garlappi & Uppal (RFS 2009); results.json prop1_check | 14 × 7 grid (models × datasets); "None was consistently better than 1/N"; bars 120 months vs about 3,000 months = 250 years; "re-run in code: 3,239 months" |
| B70 | TAKEAWAY (dark) | Manim `B70_Takeaway` → manim/B70.mp4 | results.json | the edge from 0.37 to 0.74 is eaten back to 0.32; caveat card (synthetic market); the rule line |
| B80 | YOUR TURN | Remotion `ClaudeComposerAsk` → media/B80.mp4 | greeting "Your turn." | the suggested prompt types into the composer and holds while it is explained |
| B90 | OUTRO | Manim `B90_Outro` → manim/B90.mp4 | assets/hai-logo-1-ink.png | title, SUBSCRIBE pill, HAI mark + @HumanitariansAI, credits, narration and data/source lines |
