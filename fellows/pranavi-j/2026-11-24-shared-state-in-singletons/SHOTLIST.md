# SHOTLIST — Shared Mutable State in Singletons: Reused Isn't Reset
## Total: 285.382s measured (Kokoro audio + real silent B00 track) · 10 beats · all Manim, no
## pantry/toolkit assets

| Beat | Act | Lane | Medium | Source/Pattern | Duration | Notes |
|---|---|---|---|---|---|---|
| B00 | TITLE | manim | GRAPHIC | B00_TitleCard (scenes.py) | 4.152s | Silent title card: "Shared Mutable State in Singletons: Reused Isn't Reset" + @HumanitariansAI, no narration |
| B01 | EXEC-SUMMARY | manim | GRAPHIC | B01_ExecSummary (scenes.py) | 21.74s | Personal-intro card: name + role + one-line plain-language summary, spoken |
| B02 | HOOK | manim | GRAPHIC | B02_LooksFreshHook (scenes.py) | 32.52s | "One singleton, many requests" panel, then an overlay: "Reused. Was it actually reset?" |
| B03 | FRAMEWORK | manim | GRAPHIC | B03_ThreeQuestionsFramework (scenes.py) | 45.24s | All 3 tests shown together, before any example (Trace the Constructor / Name the Boundary / Watch for Silence) |
| B04 | WORKED-EXAMPLE | manim | GRAPHIC | B04_SilentContamination (scenes.py) | 44.42s | A naive singleton's rebuild() contaminates across two requests (collection count 1 -> 2, stale doc leaks into query) — tagged LOOKS FRESH — ISN'T |
| B05 | FALSIFIABILITY | manim | GRAPHIC | B05_ExplicitResetHolds (scenes.py) | 35.5s | Identical scenario, one explicit reset step added — count stays 1, no leak — tagged EXPLICIT RESET — NOTHING LEAKS |
| B06 | REAL-WORLD-NOTE | manim | GRAPHIC | B06_MycroftRealWorldNote (scenes.py) | 45.65s | Verbatim-quoted lines from mycroft's real, ALREADY-FIXED rag.py (G1), framed as a resolved example from this week, not a live bug |
| B07 | SCAFFOLDED-TASK | manim | GRAPHIC | B07_AuditChecklist (scenes.py) | 33.79s | The 3-question rubric restated as a concrete, actionable checklist, distinct from B03's framework card |
| B08 | TAKEAWAY | manim | GRAPHIC | B08_Statement (scenes.py) | 20.86s | Statement card: a singleton being reused and a singleton being reset are two different properties |
| B09 | SIGN-OFF | manim | GRAPHIC | B09_BrandOutro (scenes.py) | 1.51s | @HumanitariansAI brand card, "explained with Claude Code", "in for Sai Pranavi J." |

## Lane summary
- MANIM: all 10 beats, self-contained in this reel's own `scenes.py`. No pantry stills, no
  Remotion components, no `brutalist/` toolkit changes.
- Style/palette/helpers (PALETTE, `T()`, `fit()`, `panel()`, `box_around()`, `stat_row()`,
  `metric_panel()`) copied from this fellow's sibling reels
  `2026-11-19-embedding-model-staleness` and `2026-11-13-context-window-limits` for house-style
  consistency. The "LABEL : VALUE" stat-row idiom fits this reel's mechanism directly (a
  request/collection-count fact shown as a label + its current value), reused across B02/B04/B05.
- This is a general AI/ML/software-reliability topic explainer. The worked example (B04) and its
  falsifiability case (B05) are both backed by ONE real, reproducible local demo
  (`verification/singleton_leak_demo.py`, real `chromadb` library, output captured verbatim in
  `verification/demo_output.txt`) — reported as a single real run, not a benchmark claim.
- B03 is this reel's most legibility-critical beat: all 3 tests must read as a real, checklist-
  shaped rubric (not just asserted in narration) before any example appears.
- B04/B05 share the exact same two-request scenario (Feed Set A then Feed Set B) and the exact
  same underlying library (`chromadb`), so the worked example and its falsifiability resolution
  are visually comparable at a glance — only whether an explicit reset happened before rebuilding
  (and the resulting collection count / query result) differs, isolating precisely the variable
  the rubric's own test #2 (Name the Boundary) names.
- B06 names a real, already-fixed bug (G1, this week) in a reference project's retrieval backend
  (`mycroft`'s `rag.py`), framed strictly as a resolved, historical illustration — confirmed by
  direct source read, never implying a live bug (see FACTCHECK.md #3).
- B07's checklist is a concrete action (3 checkbox rows, distinct composition), not a second copy
  of B03's framework card.

## Vertical companion
`vertical/scenes.py` holds the native-portrait redesign of all 10 beats, built for `./art vertical`
— see that file's module docstring for the per-beat side-by-side -> stacked notes.

## QC status
See `BUILD-LOG.md` for GATE A/V results and per-beat visual-inspection findings from the render
pipeline.
