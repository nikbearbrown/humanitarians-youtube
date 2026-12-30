# FRICTIONAL — Can AI Find a Market's Hidden Drivers?

_Drafted by Claude (Claude Code) from the build session on 28 Dec 2026, for Boopesh to read, correct and add his
own notes. Nothing here is Boopesh's first-person reflection unless he adds it._

**Backfill.**

- **Week covered:** 20–26 Dec 2026 (week 11)
- **Built:** 28 Dec 2026, New York time

No video was made during 20–26 Dec (Christmas week, by Boopesh's account); this folder was made on 28 Dec to cover
that week.

## 2026-12-28 (New York afternoon and evening; 28–29 Dec in UTC) — code, script, scenes and renders

- **What was being worked on:** a STEM / AI-in-finance explainer on whether principal component analysis (PCA) can
  find the hidden drivers of a market from returns alone, as a 16:9 4K film and a native 9:16 4K Short. Code:
  [`code/hidden_drivers.py`](code/hidden_drivers.py) → [`code/results.json`](code/results.json); beat sheets:
  [16:9](beat_sheet.json), [9:16](short/beat_sheet.json).
- **What was tried, and what was expected:** a synthetic market of 50 stocks pushed by three hidden drivers I chose
  (market, sector, rates) plus noise, 10 years; PCA on the first 5 years; checks on the last 5: share explained,
  correlation of each component with its driver, and a hedge for a one-sector portfolio. The expectation was that
  the strong drivers would be found and the weakest (rates) would be the hardest.
- **Where it resisted, and what was done next:**
  - Neither paper could be read: the publishers, SSRN, the authors' pages and two university hosts of copies were
    refused by the build machine's proxy, and no copy turned up on GitHub. Both are cited for the idea only, and
    marked ⚠️ in FACTCHECK.md. Their authors' surnames are shown on screen but not spoken, because I could not
    confirm how to pronounce them.
  - The first draft's reference line for the hedge ("the portfolio's own noise, as held") was beaten by the PCA
    hedge, so it was not a floor: a projection hedge trims and spreads the holdings too. It was replaced by the
    same hedge done with the true exposures, before any narration was written. The seed and the market recipe were
    not changed.
  - Results that did not fit a clean story were kept: PCA overstates the share it explains (40% vs a true 35%), the
    weakest driver is matched only at 0.71, and with twice the noise it is lost (0.08).
  - Layout gates: text running past the safe area (B20, B30), a headline colliding with a chip (B30) and a caption
    overlapping a value label (B30) were fixed before rendering. Later fixes are in BUILD-LOG.md.
- **What Claude contributed:** Claude designed the synthetic market, wrote the experiment, the beat-sheet generator,
  the scenes, the narration script and the paperwork, and ran the gates and renders. The narrator voice approval
  (Kokoro `am_onyx`) is Boopesh's and is recorded by the coordinator, not by the builder.
- **Boopesh's notes:** _(to be added by Boopesh)_
