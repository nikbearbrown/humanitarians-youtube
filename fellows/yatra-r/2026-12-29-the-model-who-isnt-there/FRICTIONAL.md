# FRICTIONAL — The Model Who Isn't There.

## 2026-12-29

**Tried / expected.** A new 1–3 minute AI explainer (not a variation): fashion brands quietly mixing AI-generated
models into campaigns, and real models pushing for disclosure and pay. Fixed intro, four supplied points (three from
Agile Brand Guide, Dec 21, 2026; one with no source), `@Yatra`, native 4K in 16:9 and 9:16.

**Where it resisted, and what was done next.**
- *An unsourced point.* The agency-demands point came with no source. The scene that carries it has no citation on
  screen rather than borrowing Agile Brand Guide's name; I confirmed keeping it unsourced (FACTCHECK.md, Decision).
- *No numbers.* ASOS's planned real-vs-synthetic test shows sales and returns with no values and says "no results
  reported"; Zalando's "much of" stays words, not a proportion.
- *Layout.* Preview stills caught dead space under undersized figures (B01, B02, B05) and a source line touching the
  quality-control label (B02); fixed in scene source before the 4K render.
- *Portrait render timeouts.* B08, B10 and B11 of the 9:16 cut hit Remotion's 120 s per-frame timeout while the Mac
  was overloaded (load average ~45–60 on 8 cores, ~300 MB free RAM). Re-rendering each beat on its own with nothing
  else running fixed it; B10 failed three times before it went through. No code change.
- *QC sampling.* The first frame-sampling loop silently skipped frames because ffmpeg was reading the loop's input;
  `-nostdin` fixed it, and all 36 frames were re-read.

**Contributed by Claude / accepted, changed, rejected.** Claude drafted the script, the Mdl* scene family and the
paperwork, ran the renders and the frame QC. I chose to keep the agency point unsourced.

**Now understood / still open.** On a loaded machine, render failed portrait beats one at a time instead of re-running
the whole cut. Status is draft — I review both masters before anything is published.
