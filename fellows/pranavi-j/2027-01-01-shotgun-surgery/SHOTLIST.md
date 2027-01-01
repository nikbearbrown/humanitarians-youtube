# SHOTLIST — Shotgun Surgery: When One Concept Hides in Two Places
## Total: ~188s measured (Kokoro af_bella audio + real silent B00 track) · 10 beats · all Manim,
## no pantry/toolkit assets

| Beat | Act | Lane | Medium | Source/Pattern | Duration | Notes |
|---|---|---|---|---|---|---|
| B00 | TITLE | manim | GRAPHIC | B00_TitleCard (scenes.py) | 4.06s | Silent title card: "Shotgun Surgery: When One Concept Hides in Two Places" + @HumanitariansAI, no narration |
| B01 | EXEC-SUMMARY | manim | GRAPHIC | B01_ExecSummary (scenes.py) | 21.02s | Personal-intro card: name badge + role + one-line plain-language summary of shotgun surgery, spoken |
| B02 | HOOK | manim | GRAPHIC | B02_TwoListsDisagree (scenes.py) | 24.22s | Broad keyword list (7 enforcement/6 fraud words, sets tags) vs. narrow list (3/2 words, sets score only), 9 of 408 real rows flagged as silently disagreeing, overlay teases the named concept |
| B03 | FRAMEWORK | manim | GRAPHIC | B03_ShotgunDivergentDefined (scenes.py) | 25.66s | SHOTGUN SURGERY and DIVERGENT CHANGE named and defined, sourced to Fowler's 1999 catalog, before any example |
| B04 | WORKED-EXAMPLE | manim | GRAPHIC | B04_SameConceptTwoPlaces (scenes.py) | 24.05s | The real L1 code: `extractKeywords()`'s broad enforcement array vs. `calculateBasicUrgency()`'s own narrower inline check — tagged SAME CONCEPT, TWO PLACES |
| B05 | FALSIFIABILITY | manim | GRAPHIC | B05_SameConceptVsCoincidence (scenes.py) | 28.51s | Real demo results: shotgun-surgery scenario (tag flips 200/200, score silently diverges 200/200, 0 crashes) vs. coincidental-sharing scenario (0/200 required propagation) |
| B06 | REAL-WORLD-NOTE | manim | GRAPHIC | B06_RealWorldNote (scenes.py) | 29.28s | Three cited references: Fowler's 1999 catalog + Move Method/Move Field remedy, an empirical maintenance-impact study (Olbrich et al., ESEM 2009), an automated history-based detection study (Palomba et al., IEEE TSE 2015) |
| B07 | SCAFFOLDED-TASK | manim | GRAPHIC | B07_AuditChecklist (scenes.py) | 18.67s | Concrete 3-step shotgun-surgery audit checklist, checked off one at a time |
| B08 | TAKEAWAY | manim | GRAPHIC | B08_Statement (scenes.py) | 11.50s | Statement card: a concept that takes five edits to change isn't five features, it's one, scattered |
| B09 | SIGN-OFF | manim | GRAPHIC | B09_BrandOutro (scenes.py) | 1.51s | @HumanitariansAI brand card, "explained with Claude Code", "in for Sai Pranavi J." |

Kokoro `af_bella` narration was generated this session via `generate_audio_kokoro.py` (no gate
refusal — `beat_sheet.json`'s `metadata.kind`/`metadata.approvals` are confirmed absent). Durations
above are the real, ffprobe-measured `actual_duration_s` values from the generated mp3s (B00's
silent track was synthesized directly via `ffmpeg -f lavfi -i anullsrc`, since the Kokoro generator
correctly skips `audio_policy: "silence"` beats).

## Lane summary
- MANIM: all 10 beats, self-contained in this reel's own `scenes.py`. No pantry stills, no
  Remotion components, no `brutalist/` toolkit changes. `./art scenes` was run before authoring
  (GATE L) — the closest hits (`HaiBrutalistE08Voices`, `HaiBrutalistE02Reach`, `FluencyDivergence`,
  `BrutalistCommentCTA`) are other reels'/books' two-lane comparison and CTA components, not a fit
  for this reel's bespoke two-list/code-collision/demo-result panels (logged as a miss), so custom
  Manim was built, matching this fellow's established series convention (every prior video in this
  series is also pure Manim).
- Style/palette/helpers (PALETTE, `T()`, `fit()`, `panel()`, `box_around()`, `stat_row()`,
  `metric_panel()`, `code_block()`) copied verbatim from this fellow's sibling reel
  `2026-12-23-floor-effects` for house-style consistency across the series.
- This is a named software-engineering code-smell explainer. The falsifiability claim (B05) is
  backed by ONE real, reproducible local demo (`verification/shotgun_surgery_demo.py`, a
  from-scratch synthetic keyword scorer, output captured verbatim in
  `verification/demo_output.txt`) — reported as a single real run, not a benchmark claim, and
  explicitly NOT a re-run of the real L1 data.
- B03 is this reel's framework beat: shotgun surgery and divergent change are shown as established
  refactoring-literature vocabulary (sourced to Wikipedia / Refactoring.Guru / SourceMaking — see
  FACTCHECK.md #2/#3), not invented by this video.
- B02/B04 use the real, already-fixed L1 bug (mycroft's regulatory-intelligence pipeline) as the
  video's honest hook and worked example, confirmed by direct source read, framed strictly as
  resolved/historical — never a live bug. This is the SAME underlying bug a separate sibling Work
  video this week covers in full engineering detail; this build never opened that sibling video's
  folder as content.
- B06 cites two independently-verified academic references plus the catalog's own remedy — kept to
  real, named, dated sources with DOIs/venues, no invented statistics (see FACTCHECK.md #6 for the
  honest caveat on which sources' full PDFs could/could not be directly re-fetched this session).
- B07's checklist is a concrete action (3 checkbox rows), distinct composition from B03's framework
  card.

## Vertical companion
`vertical/scenes.py` holds the native-portrait redesign of all 10 beats, built for `./art vertical`
— see that file's module docstring for the per-beat layout notes.

## QC status
GATE V run directly against the real landscape deliverable
(`deliverables/landscape/ShotgunSurgery_SaiPranaviJ.mp4`), never a review slate: see `BUILD-LOG.md`
for the full numbers (the review-slate GATE V pass shows a documented burn-in-overlay false
positive, distinguished explicitly from the true final master's real result). The vertical
companion's own GATE V (`deliverables/vertical/ShotgunSurgery_SaiPranaviJ.mp4`) is reported the same
way — see `vertical/SHOTLIST.md`. Full account, including the portrait `config.frame_width` fix
applied proactively in `vertical/scenes.py` (checked for explicitly before rendering, per this
project's house rule), in `BUILD-LOG.md`.
