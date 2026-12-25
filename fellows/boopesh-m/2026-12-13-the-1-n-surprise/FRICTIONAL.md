# FRICTIONAL — The 1/N Surprise

_Drafted by Claude (Claude Code) from the build sessions on 7 and 13 Dec 2026, for Boopesh to read, correct and
add his own notes. Nothing here is Boopesh's first-person reflection unless he adds it._

**Week covered:** 6–12 Dec 2026
**Built:** started 7 Dec 2026 (code, script, narration), finished 12 Dec 2026 (renders; Saturday evening, New York time, which is 13 Dec in UTC), within the week; merged to main on 17 Dec

## 2026-12-07 — code, script and narration (first build session)

- **What was being worked on:** a STEM / AI-in-finance explainer on why a portfolio optimiser that learns its
  weights from data often loses to splitting money equally (1/N), as a 16:9 4K film and a native 9:16 4K Short.
  Code: [`code/one_over_n.py`](code/one_over_n.py) → [`code/results.json`](code/results.json); beat sheets:
  [16:9](beat_sheet.json), [9:16](short/beat_sheet.json).
- **What was tried, and what was expected:** a synthetic market of 10 assets (true means 1%…10% a year, 20% risk,
  correlation 0.5), 1,000 simulated histories per estimation window, the sample tangency portfolio scored with the
  true parameters against 1/N and the true best mix. The expectation (from DeMiguel, Garlappi & Uppal, 2009) was
  that estimation error would wipe out most of the optimiser's edge at realistic window lengths.
- **Where it resisted, and what was done next:**
  - The paper's author pages, the NBER draft and the publisher were blocked from the build machine; a copy of the
    published PDF was found in a public GitHub replication repository and read there (details in FACTCHECK.md).
  - A first one-factor market like the paper's §5.1 gave a best mix barely better than 1/N, so the optimiser never
    won; the market was redesigned (equal risk, equal correlation) before the main run, so the true best mix has
    exactly twice the 1/N Sharpe ratio.
  - The first window grid had a coarse step between 100 and 150 years; four windows were added, and the B50 line
    "a hundred and fifty years" became "more than a hundred years" (the crossing is at 110 years).
  - Layout gates: an asset-1 callout too long for its panel (B30), a tick label past the safe edge (B40) and a long
    source line (B60) were split or shortened.
- **What Claude contributed:** Claude designed the synthetic market, wrote the experiment, the beat-sheet
  generator, the scenes, the narration script and the paperwork, and ran the gates. Boopesh approved the narrator
  voice (Kokoro `am_onyx`) in chat ("Yes, approve am_onyx"); the approval is recorded in both beat sheets. *Boopesh: add what you checked, changed or rejected.*

## 2026-12-13 — finishing the renders (second build session)

- The first session was paused before rendering. On 13 Dec the folder was renamed from
  `2026-12-07-the-1-n-surprise` to `2026-12-13-the-1-n-surprise`, and the two absolute paths in `scenes.py` and
  `short/scenes.py` were updated.
- The code was run twice again: byte-identical, and identical to the 7 Dec outputs.
- **A narration mismatch was found:** the B50 audio from 7 Dec had been generated while the beat sheet still held
  the old sentence ("a hundred and fifty years"); the script change to "more than a hundred years" had landed in
  `make_sheet.py` but not in the sheet the voice was made from. Only B50 was re-voiced (same voice, same settings).
  The 7 Dec note in FACTCHECK.md that said the change came "before any audio was used" was corrected.
- The SHOTLIST, PROMPTS, PROOF, README, BUILD-LOG and description files did not exist yet (GATE F needs the first
  two) and were written before rendering.
- **What is understood now, and what is still open:**
  - Understood: at five years of data the optimiser averages 0.32 against 0.37 for the equal split, wins 44.5% of
    the time, and needs 20 years to win nine times out of ten (110 years if the differences are halved).
  - Open: nobody has listened to the narration in either session; Boopesh has not reviewed the claims.

## 2026-12-18 — date note (New York time)

- Dates written as "13 Dec" in this folder are UTC dates. In New York time the renders and the commit were on
  Saturday 12 Dec (commits d303bb61 at 21:31 EST and 6b12acaf at 21:33 EST), inside the week of 6–12 Dec. The folder
  name keeps its UTC date. The work reached main on Thu 17 Dec, 15:47 EST (pull request #605).
