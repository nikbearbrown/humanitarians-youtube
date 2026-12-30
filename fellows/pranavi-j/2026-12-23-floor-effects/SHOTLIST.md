# SHOTLIST — Floor Effects: When a Measurement's Minimum Erases the Category Below It
## Total: ~173s measured (Kokoro af_bella audio + real silent B00 track) · 10 beats · all Manim,
## no pantry/toolkit assets

| Beat | Act | Lane | Medium | Source/Pattern | Duration | Notes |
|---|---|---|---|---|---|---|
| B00 | TITLE | manim | GRAPHIC | B00_TitleCard (scenes.py) | 4.13s | Silent title card: "Floor Effects: When a Measurement's Minimum Erases the Category Below It" + @HumanitariansAI, no narration |
| B01 | EXEC-SUMMARY | manim | GRAPHIC | B01_ExecSummary (scenes.py) | 20.76s | Personal-intro card: name badge + role + one-line plain-language summary of floor effects, spoken |
| B02 | HOOK | manim | GRAPHIC | B02_TheImpossibleZero (scenes.py) | 22.34s | Four-tier live distribution card (Critical 33/High 98/Medium 280/Low 0 of 411 rows), Low=0 called out as a different kind of broken, overlay teases the named concept |
| B03 | FRAMEWORK | manim | GRAPHIC | B03_FloorCeilingDefined (scenes.py) | 20.59s | FLOOR EFFECT and CEILING EFFECT named and defined, sourced to real psychometrics references, before any example |
| B04 | WORKED-EXAMPLE | manim | GRAPHIC | B04_FloorMeetsBoundary (scenes.py) | 22.22s | The real K1 code: calculateBasicUrgency's baseline (5) collides with determineImpactLevel's Medium threshold (>=5) — tagged FLOOR = BOUNDARY |
| B05 | FALSIFIABILITY | manim | GRAPHIC | B05_RareVsImpossible (scenes.py) | 26.42s | Real demo results: floor-effect scenario (0/100,000, proven for all inputs) vs. merely-rare scenario (387/100,000, reached) |
| B06 | REAL-WORLD-NOTE | manim | GRAPHIC | B06_RealWorldNote (scenes.py) | 25.78s | Three cited real-world examples: standardized-testing ceiling compression (Koedel & Betts), clinical PROM ceiling effect (Duke CEMMT, Cook 2025, 89,205 patients), AI benchmark saturation (Ott et al. 2022) |
| B07 | SCAFFOLDED-TASK | manim | GRAPHIC | B07_AuditChecklist (scenes.py) | 20.18s | Concrete 3-step floor/ceiling audit checklist, checked off one at a time |
| B08 | TAKEAWAY | manim | GRAPHIC | B08_Statement (scenes.py) | 9.07s | Statement card: a category a scorer can never reach isn't rare, it's invisible by construction |
| B09 | SIGN-OFF | manim | GRAPHIC | B09_BrandOutro (scenes.py) | 1.51s | @HumanitariansAI brand card, "explained with Claude Code", "in for Sai Pranavi J." |

Kokoro `af_bella` narration was generated this session via `generate_audio_kokoro.py` (no gate
refusal — `beat_sheet.json`'s `metadata.kind`/`metadata.approvals` are confirmed absent). Durations
above are the real, ffprobe-measured `actual_duration_s` values from the generated mp3s.

## Lane summary
- MANIM: all 10 beats, self-contained in this reel's own `scenes.py`. No pantry stills, no
  Remotion components, no `brutalist/` toolkit changes. `./art scenes` was run before authoring
  (GATE L) — no existing library component fit this reel's bespoke distribution/code-collision/
  demo-result panels (logged to `TEMPLATE-MISSES.md`), so custom Manim was built, matching this
  fellow's established series convention (every prior video in this series is also pure Manim).
- Style/palette/helpers (PALETTE, `T()`, `fit()`, `panel()`, `box_around()`, `stat_row()`,
  `metric_panel()`, `code_block()`) copied verbatim from this fellow's sibling reel
  `2026-12-15-training-serving-skew` for house-style consistency across the series.
- This is a named measurement-science concept explainer. The falsifiability claim (B05) is backed
  by ONE real, reproducible local demo (`verification/floor_effect_demo.py`, a from-scratch
  synthetic scorer, output captured verbatim in `verification/demo_output.txt`) — reported as a
  single real run, not a benchmark claim, and explicitly NOT a re-run of the real K1 data.
- B03 is this reel's framework beat: floor effect and ceiling effect are shown as established
  psychometric vocabulary (sourced to Wikipedia / Utrecht University — see FACTCHECK.md #1), not
  invented by this video.
- B02/B04 use the real, already-fixed K1 bug (mycroft's regulatory-intelligence pipeline) as the
  video's honest hook and worked example, confirmed by direct source read, framed strictly as
  resolved/historical — never a live bug. This is the SAME underlying bug a separate sibling Work
  video this week covers in full engineering detail; this build never opened that sibling video's
  folder as content.
- B06 cites three independently-verified real-world floor/ceiling effect examples across three
  different domains (education, clinical outcomes, AI evaluation) — kept generic/qualitative for
  the ML example per the task's own instruction (no specific real model/vendor benchmarked).
- B07's checklist is a concrete action (3 checkbox rows), distinct composition from B03's framework
  card.

## Vertical companion
`vertical/scenes.py` holds the native-portrait redesign of all 10 beats, built for `./art vertical`
— see that file's module docstring for the per-beat layout notes.

## QC status
GATE V run directly against the real landscape deliverable
(`deliverables/landscape/FloorEffects_SaiPranaviJ.mp4`), never a review slate: see `BUILD-LOG.md`
for the full numbers (the review-slate GATE V pass shows a documented burn-in-overlay false
positive, distinguished explicitly from the true final master's real result). The vertical
companion's own GATE V (`deliverables/vertical/FloorEffects_SaiPranaviJ.mp4`) is reported the same
way — see `vertical/SHOTLIST.md`. Full account, including the portrait `config.frame_width` fix
applied proactively in `vertical/scenes.py` (checked for explicitly before rendering, per this
project's house rule), in `BUILD-LOG.md`.
