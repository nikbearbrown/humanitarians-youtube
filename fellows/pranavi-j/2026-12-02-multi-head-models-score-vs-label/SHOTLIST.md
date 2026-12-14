# SHOTLIST — Multi-Head Models: When the Score and the Label Disagree
## Total: 235.652s measured (Kokoro audio + real silent B00 track) · 10 beats · all Manim, no
## pantry/toolkit assets

| Beat | Act | Lane | Medium | Source/Pattern | Duration | Notes |
|---|---|---|---|---|---|---|
| B00 | TITLE | manim | GRAPHIC | B00_TitleCard (scenes.py) | 4.152s | Silent title card: "Multi-Head Models: When the Score and the Label Disagree" + @HumanitariansAI, no narration |
| B01 | EXEC-SUMMARY | manim | GRAPHIC | B01_ExecSummary (scenes.py) | 25.8s | Personal-intro card: name + role + one-line plain-language summary, spoken, opens with the required intro line verbatim |
| B02 | HOOK | manim | GRAPHIC | B02_TwoHeadsHook (scenes.py) | 30.19s | "One input, two heads" panel, then an overlay: "Correlated. Was it actually constrained?" plus a disambiguation tag against calibration/Goodhart's Law |
| B03 | FRAMEWORK | manim | GRAPHIC | B03_ThreeQuestionsFramework (scenes.py) | 40.01s | All 3 tests shown together, before any example (Name the Constraint / Trace the Logic / Gate on Both) |
| B04 | WORKED-EXAMPLE | manim | GRAPHIC | B04_ScoreOnlyGateMisses (scenes.py) | 27.53s | A numeric-only gate (score>6) silently misses all 6 constructed edge-case items (score stuck at 5, category Critical/High) — tagged LOOKS CORRELATED — ISN'T CONSTRAINED |
| B05 | FALSIFIABILITY | manim | GRAPHIC | B05_GateOnBothHolds (scenes.py) | 27.38s | Identical toy set, gate now checks both signals — all 6 edge cases now alert, 0 newly excluded — tagged GATED ON BOTH — NOTHING MISSED |
| B06 | REAL-WORLD-NOTE | manim | GRAPHIC | B06_RegIntelRealWorldNote (scenes.py) | 33.48s | Verbatim-quoted JSON condition lines from mycroft's real, ALREADY-FIXED workflow.dev.json (H1), framed as a resolved example from this week, not a live bug, with the real 411/119/131/12/0 numbers |
| B07 | SCAFFOLDED-TASK | manim | GRAPHIC | B07_AuditChecklist (scenes.py) | 27.0s | The 3-question rubric restated as a concrete, actionable checklist, distinct from B03's framework card |
| B08 | TAKEAWAY | manim | GRAPHIC | B08_Statement (scenes.py) | 18.6s | Statement card: correlated is not constrained |
| B09 | SIGN-OFF | manim | GRAPHIC | B09_BrandOutro (scenes.py) | 1.51s | @HumanitariansAI brand card, "explained with Claude Code", "in for Sai Pranavi J." |

## Lane summary
- MANIM: all 10 beats, self-contained in this reel's own `scenes.py`. No pantry stills, no
  Remotion components, no `brutalist/` toolkit changes.
- Style/palette/helpers (PALETTE, `T()`, `fit()`, `panel()`, `box_around()`, `stat_row()`,
  `metric_panel()`, `code_block()`) copied from this fellow's sibling reels
  `2026-11-24-shared-state-in-singletons` and `2026-11-19-embedding-model-staleness` for
  house-style consistency. The "LABEL : VALUE" stat-row idiom fits this reel's mechanism directly
  (a signal/gate/count fact shown as a label + its current value), reused across B02/B04/B05/B06.
- This is a general AI/ML topic explainer. The worked example (B04) and its falsifiability case
  (B05) are both backed by ONE real, reproducible local demo
  (`verification/multihead_disagreement_demo.py`, a from-scratch toy dataset, output captured
  verbatim in `verification/demo_output.txt`) — reported as a single real run, not a benchmark claim.
- B03 is this reel's most legibility-critical beat: all 3 tests must read as a real,
  checklist-shaped rubric (not just asserted in narration) before any example appears.
- B04/B05 share the exact same 20-item toy dataset and the exact same two independent signals, so
  the worked example and its falsifiability resolution are visually comparable at a glance — only
  whether the gate checks one signal or both (and the resulting miss/catch count) differs,
  isolating precisely the variable the rubric's own test #3 (Gate on Both) names.
- B06 names a real, already-fixed bug (H1, this week) in a reference project's regulatory alert
  pipeline (`mycroft`'s `workflow.dev.json`), framed strictly as a resolved, historical illustration
  — confirmed by direct source read, never implying a live bug (see FACTCHECK.md #3). This is the
  SAME underlying bug a separate sibling "work" video this week covers in full engineering detail;
  this build never touched that sibling video's folder.
- B07's checklist is a concrete action (3 checkbox rows, distinct composition), not a second copy
  of B03's framework card.
- B02 carries an explicit, on-screen disambiguation tag distinguishing this video's mechanism from
  the two most topically-adjacent prior videos (calibration; Goodhart's Law / proxy metrics), per
  FACTCHECK.md #5.

## Vertical companion
`vertical/scenes.py` holds the native-portrait redesign of all 10 beats, built for `./art vertical`
— see that file's module docstring for the per-beat side-by-side -> stacked notes.

## QC status
See `BUILD-LOG.md` for GATE B/V results and per-beat visual-inspection findings from the render
pipeline.
