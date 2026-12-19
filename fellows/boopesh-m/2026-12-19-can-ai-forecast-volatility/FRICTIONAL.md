# FRICTIONAL — Can AI Forecast Volatility?

_Drafted by Claude (Claude Code) from the build session on 18–19 Dec 2026, for Boopesh to read, correct and add his
own notes. Nothing here is Boopesh's first-person reflection unless he adds it._

**Week covered:** 13–19 Dec 2026
**Built:** 18–19 Dec 2026

## 2026-12-18 (New York evening; 19 Dec in UTC) — code, script, scenes and renders

- **What was being worked on:** a STEM / AI-in-finance explainer on whether a model can forecast tomorrow's
  volatility, as a 16:9 4K film and a native 9:16 4K Short. Code: [`code/volatility.py`](code/volatility.py) →
  [`code/results.json`](code/results.json); beat sheets: [16:9](beat_sheet.json), [9:16](short/beat_sheet.json).
- **What was tried, and what was expected:** a synthetic GARCH(1,1) market (20 years, true volatility known), with
  three forecasts of tomorrow's volatility (20-day average, fitted GARCH, ridge regression on lagged squared
  returns) and three ways of calling direction. The expectation was that direction would be a coin flip and that
  every volatility forecast would beat the long-run average, with GARCH best because it built the market.
- **Where it resisted, and what was done next:**
  - Neither paper could be read: JSTOR, the Econometric Society, RePEc and the free EERI working-paper host were
    refused by the build machine's proxy, and no copy turned up on GitHub. Both are cited for the idea only, and
    marked ⚠️ in FACTCHECK.md.
  - A first draft of the ridge model looked back 60 days; on 20 test markets it did worse than with 20 days.
    The look-back was set to 20 days (the same days the 20-day average sees) before the script was written.
  - The result that did not fit the hoped-for story was kept: on the main market the learned model (35% error
    cut) did worse than the plain 20-day average (54%), and across 200 markets it never beat GARCH. The
    narration says so.
  - Layout gates: a too-long headline that wrapped (B50), labels crossing the safe area (B20, B50), overlapping
    labels (B30, B40, B70) and a "shapes never change" flag (B70) were fixed before rendering.
- **What Claude contributed:** Claude designed the synthetic market, wrote the experiment, the beat-sheet
  generator, the scenes, the narration script and the paperwork, and ran the gates and renders. Boopesh approved
  the narrator voice (Kokoro `am_onyx`) on 18 Dec; the approval was recorded by the coordinator, not by the builder.
- **Boopesh's notes:** _(to be added by Boopesh)_
