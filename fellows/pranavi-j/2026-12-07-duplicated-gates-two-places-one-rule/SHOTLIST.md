# SHOTLIST — Duplicated Gates: When the Same Rule Lives in Two Places
## Total: 228.77s measured (Kokoro audio + real silent B00 track) · 10 beats · all Manim, no
## pantry/toolkit assets

| Beat | Act | Lane | Medium | Source/Pattern | Duration | Notes |
|---|---|---|---|---|---|---|
| B00 | TITLE | manim | GRAPHIC | B00_TitleCard (scenes.py) | 4.0s | Silent title card: "Duplicated Gates: When the Same Rule Lives in Two Places" + @HumanitariansAI, no narration |
| B01 | EXEC-SUMMARY | manim | GRAPHIC | B01_ExecSummary (scenes.py) | 22.49s | Personal-intro card: name + role + one-line plain-language summary, spoken, opens with the required intro line verbatim |
| B02 | HOOK | manim | GRAPHIC | B02_TwoCopiesHook (scenes.py) | 26.50s | "One rule, two copies" panel, then an overlay: "Same rule. Or just two copies that match today?" plus a disambiguation tag against last week's multi-head-models topic |
| B03 | FRAMEWORK | manim | GRAPHIC | B03_ThreeQuestionsFramework (scenes.py) | 33.02s | All 3 tests shown together, before any example (Name the Rule / Count the Copies / Collapse to One Source) |
| B04 | WORKED-EXAMPLE | manim | GRAPHIC | B04_DuplicatedGatesDrift (scenes.py) | 35.47s | Two gates meant to encode one rule silently diverge on all 6 constructed edge-case items (alert_gate=YES, review_gate_stale=NO) — tagged AGREES TODAY — NOT THE SAME COPY |
| B05 | FALSIFIABILITY | manim | GRAPHIC | B05_SingleSourceHolds (scenes.py) | 29.45s | Identical toy set, both gates now call one shared predicate — all 6 edge cases now agree, 0/20 gap — tagged ONE SOURCE — CANNOT DRIFT |
| B06 | REAL-WORLD-NOTE | manim | GRAPHIC | B06_RegIntelRealWorldNote (scenes.py) | 34.01s | Verbatim-quoted JS condition lines from mycroft's real, ALREADY-FIXED workflow.dev.json (I1), framed as a resolved example from today, not a live bug, with the real 411/119/131/12/0 numbers |
| B07 | SCAFFOLDED-TASK | manim | GRAPHIC | B07_AuditChecklist (scenes.py) | 29.98s | The 3-question rubric restated as a concrete, actionable checklist, distinct from B03's framework card |
| B08 | TAKEAWAY | manim | GRAPHIC | B08_Statement (scenes.py) | 12.34s | Statement card: two copies of the same rule are already broken |
| B09 | SIGN-OFF | manim | GRAPHIC | B09_BrandOutro (scenes.py) | 1.51s | @HumanitariansAI brand card, "explained with Claude Code", "in for Sai Pranavi J." |

## Lane summary
- MANIM: all 10 beats, self-contained in this reel's own `scenes.py`. No pantry stills, no
  Remotion components, no `brutalist/` toolkit changes. `./art scenes` was run before authoring
  (GATE L) — no existing library component fit this reel's bespoke gate/rule-drift panels, so
  custom Manim was built, matching this fellow's established series convention.
- Style/palette/helpers (PALETTE, `T()`, `fit()`, `panel()`, `box_around()`, `stat_row()`,
  `metric_panel()`, `code_block()`) copied from this fellow's sibling reel
  `2026-12-02-multi-head-models-score-vs-label` for house-style consistency. The "LABEL : VALUE"
  stat-row idiom fits this reel's mechanism directly (a gate/condition/count fact shown as a label +
  its current value), reused across B02/B04/B05/B06.
- This is a general software-engineering/AI-pipeline topic explainer. The worked example (B04) and
  its falsifiability case (B05) are both backed by ONE real, reproducible local demo
  (`verification/duplicated_gates_demo.py`, a from-scratch toy dataset, output captured verbatim in
  `verification/demo_output.txt`) — reported as a single real run, not a benchmark claim.
- B03 is this reel's most legibility-critical beat: all 3 tests must read as a real,
  checklist-shaped rubric (not just asserted in narration) before any example appears.
- B04/B05 share the exact same 20-item toy dataset and the exact same two underlying signals
  (urgency_score, impact_level), so the worked example and its falsifiability resolution are
  visually comparable at a glance — only whether both gates share one predicate function or each
  carry their own literal condition (and the resulting drift/no-drift count) differs, isolating
  precisely the variable the rubric's own test #3 (Collapse to One Source) names.
- B06 names a real, already-fixed bug (I1, today) in a reference project's regulatory alert
  pipeline (`mycroft`'s `workflow.dev.json`), framed strictly as a resolved, historical illustration
  — confirmed by direct source read, never implying a live bug (see FACTCHECK.md #3). This is the
  SAME underlying bug a separate sibling "work" video this week covers in full engineering detail;
  this build never touched that sibling video's folder.
- B07's checklist is a concrete action (3 checkbox rows, distinct composition), not a second copy
  of B03's framework card.
- B02 carries an explicit, on-screen disambiguation tag distinguishing this video's mechanism from
  the single most topically-adjacent prior video (last week's multi-head models / score-vs-label),
  per FACTCHECK.md #5.

## Vertical companion
`vertical/scenes.py` holds the native-portrait redesign of all 10 beats, built for `./art vertical`
— see that file's module docstring for the per-beat side-by-side -> stacked notes.

## QC status
See `BUILD-LOG.md` for GATE B/V results and per-beat visual-inspection findings from the render
pipeline.
