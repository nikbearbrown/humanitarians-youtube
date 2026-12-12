# SHOTLIST — The Alert That Trusted the Wrong Score
## Total: ~179.93s measured Kokoro audio (B00 silent) · 9 beats · all Manim, no pantry/toolkit assets

| Beat | Act | Lane | Medium | Source/Pattern | Duration | Notes |
|---|---|---|---|---|---|---|
| B00 | TITLE | manim | GRAPHIC | B00_TitleCard (scenes.py) | 4.10s | Silent title card: "The Alert That Trusted the Wrong Score" + @HumanitariansAI, no narration |
| B01 | EXEC-SUMMARY | manim | GRAPHIC | B01_ExecSummary (scenes.py) | 22.06s | Personal-intro card: name + role + required verbatim intro line + one-line plain-language summary, spoken |
| B02 | HOOK | manim | GRAPHIC | B02_WrongFieldHook (scenes.py) | 26.95s | The real `High Priority Filter` IF node gate: reads `urgency_score > 6`, never reads `impact_level`, single downstream path to `Generate Email` |
| B03 | SETUP | manim | GRAPHIC | B03_KeywordMismatch (scenes.py) | 28.44s | The real `determineImpactLevel()`/`calculateBasicUrgency()`/`keywordCategories.fraud` from the scorer node's `jsCode`, verbatim — the 6-word Critical-trigger list vs. the narrower 2-word score-bump check |
| B04 | DISCOVERY-FIX | manim | GRAPHIC | B04_TheGateDiff (scenes.py) | 26.02s | The real diff: `number` condition (`urgency_score > 6`) replaced by `string`/`regex` condition (`impact_level`, `^(Critical\|High)$`); `llm_downgrade` boolean and `combineOperation: "all"` unchanged |
| B05 | VERIFICATION | manim | GRAPHIC | B05_LiveGateComparison (scenes.py) | 29.93s | This session's own live query against `mycroft_intelligence` (411 rows): old gate 119, new gate 131, 12 newly included / 0 newly excluded, plus 2 real newly-included Critical row titles |
| B06 | HONEST-LIMITS | manim | GRAPHIC | B06_HonestLimits (scenes.py) | 28.34s | 2 honest-limit cards, full weight: (1) scoring/keyword lists themselves untouched (G1/D1's domain); (2) committed locally as `ea887d4`, NOT yet pushed to the fork remote |
| B07 | TAKEAWAY | manim | GRAPHIC | B07_Statement (scenes.py) | 12.58s | Statement card: a gate is only as good as the field it reads |
| B08 | SIGN-OFF | manim | GRAPHIC | B08_BrandOutro (scenes.py) | 1.51s | @HumanitariansAI brand card, "explained with Claude Code", "in for Sai Pranavi J." — very short beat |

## Lane summary
- MANIM: all 9 beats, self-contained in this reel's own `scenes.py` (landscape) and
  `vertical/scenes.py` (native-portrait companion). No pantry stills, no Remotion components, no
  `brutalist/` toolkit changes.
- Library-first check (GATE L): ran `./art scenes "severity gate diff: before/after code
  comparison, IF node condition check, verification table with counts 119 to 131"` before
  authoring. No genuine hit — every candidate returned belongs to a different channel/persona's
  Remotion component library (cwc-workshops, hai-brutalist-series, claude-liam figures, Codex
  templates), not this fellow's own house convention of self-contained Manim scenes used across all
  18 prior episodes (D1/F1/G1 and this reel's own template). Treated as a confirmed miss, not a
  license to slate — authored directly in Manim per this fellow's established series convention,
  same as every sibling reel.
- Style/palette/helpers (PALETTE, `T()`, `fit()`, `panel()`, `box_around()`) copied from this
  fellow's closest siblings — the G1 reel (`2026-11-24-the-chat-that-remembered-what-you-forgot`,
  this build's direct template), F1, and D1 (same fellow, same voice, same series, same toolkit
  version) — for house-style consistency.
- Every quoted code line (B02/B03's real node condition and scorer `jsCode`, B04's real diff) and
  every count/result (B05's live-DB comparison table) is verbatim from the real source files cited
  in `SOURCES.md`. Nothing paraphrased except the B01/B02/B06/B07 on-screen summary/statement cards,
  which are intentionally shorter restatements of their own spoken narration (same convention as
  every sibling reel); the spoken VO itself paraphrases code identifiers into plain English (see
  `FACTCHECK.md`) while the on-screen code/diff/table text stays verbatim throughout.
- B05 shows the full real before/after comparison table together, per `FACTCHECK.md` item #8 and the
  Legibility Contract — this session's own live `psql` query against `localhost:5431/
  mycroft_intelligence`, matching `H1-VERIFICATION.md`'s own reported narrative exactly (119 -> 131,
  12 newly included, 0 newly excluded).
- B06's two honest limits are stated at full weight, neither softened, per `FACTCHECK.md` items
  #11/#12 and house style — including the explicit "committed locally, not yet pushed" status (no
  invented pushed/merged/deployed claim anywhere in this video).

## Vertical companion
`vertical/scenes.py` holds the native-portrait redesign of all 9 beats, built for `./art vertical`
— see that file's module docstring for the per-beat side-by-side -> stacked notes.

## QC status
See `BUILD-LOG.md` for GATE A/B/V results and per-beat visual-inspection findings from the render
pipeline.
