# FRICTIONAL — Spotting a Market Regime

_Drafted by Claude (Claude Code) from the build session on 7 Dec 2026, for Boopesh to read, correct and
add his own notes. Nothing here is Boopesh's first-person reflection unless he adds it._

## 2026-12-07 — backfill for the week of 29 Nov – 5 Dec 2026 (STEM / AI in finance)

**Backfill for the week of 29 Nov – 5 Dec 2026, made on 7 Dec 2026.** No video was submitted for that
week at the time (Boopesh had an interview, by his own account in his weekly report). Everything in this
folder was made on 7 Dec 2026.

- **What was being worked on:** regime detection with a two-state hidden Markov model, in 16:9 4K and a
  native 9:16 4K Short. Code: [`code/regime_hmm.py`](code/regime_hmm.py) →
  [`code/results.json`](code/results.json); beat sheets: [16:9](beat_sheet.json), [9:16](short/beat_sheet.json).
- **What was tried, and what was expected:** forward–backward plus Baum–Welch in numpy, fitted to a
  synthetic market with known calm and stormy regimes. The expectation was that volatility would be
  recovered well, the drift poorly, and that real-time detection would lag a switch by a few days.
- **Where it resisted, and what was done next:**
  - Hamilton (1989) could not be read: JSTOR, the Econometric Society, RePEc and the author's pages are
    blocked from the build machine and no mirror was found. It is cited for the idea only, marked ⚠️,
    and nothing is quoted.
  - The first run made storms three times as volatile as calm days. Storms were then flagged on their
    first day (median delay 0), so the "delay" question had no content. The stormy volatility was set to
    twice the calm one before any narration was written, and all three settings are kept in a
    sensitivity table in FACTCHECK.md so the choice is visible.
  - The real-time belief flickers inside a storm (54 flag runs for 27 storms). The film shows one storm
    where it wobbles instead of hiding it.
  - Layout gates: lines wider than ~10.5 units wrap in Manim's low-resolution audit, two scenes ran past
    the safe area, and a light storm tint was scored as low-contrast "ink" by the frame check. Fixed by
    shorter lines, moved columns, and a lighter tint with a solid storm strip.
- **What Claude contributed, and what was accepted, changed or rejected:** Claude wrote the simulation,
  scenes, narration script and paperwork, ran every gate and rendered both films. The voice approval for
  am_onyx was given by Boopesh himself and recorded by the coordinator; Claude did not write it.
  *Boopesh: add what you checked, changed or rejected.*
- **What is understood now, and what is still open:**
  - Understood (from the run): volatility, not drift, is what separates the regimes; real time is
    clearly worse than hindsight (89% vs 94%); short storms are mostly missed.
  - Open: the paper itself is unread; the model has not been tried on real returns; the narration has not
    yet been listened to by a person; Drive links are not yet added.
- **Render stage (same evening):** GATE T failed the Short's B20 twice: tiny separate return spikes, then a lone
  "~" glyph, each read as a sub-floor "text run". Fixed by a teal zero line and plain labels; B20 re-rendered.
