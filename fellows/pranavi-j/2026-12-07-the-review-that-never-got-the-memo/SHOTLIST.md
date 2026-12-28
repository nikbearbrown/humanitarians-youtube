# SHOTLIST — The Review That Never Got the Memo
## Total: ~167.3s measured Kokoro audio (B00 silent) · 9 beats · all Manim, no pantry/toolkit assets

| Beat | Act | Lane | Medium | Source/Pattern | Duration | Notes |
|---|---|---|---|---|---|---|
| B00 | TITLE | manim | GRAPHIC | B00_TitleCard (scenes.py) | 4.10s | Silent title card: "The Review That Never Got the Memo" + @HumanitariansAI, no narration |
| B01 | EXEC-SUMMARY | manim | GRAPHIC | B01_ExecSummary (scenes.py) | 23.54s | Personal-intro card: name + role + required verbatim intro line + one-line plain-language summary, spoken |
| B02 | HOOK | manim | GRAPHIC | B02_SiblingNodesHook (scenes.py) | 25.30s | The two real sibling nodes: `High Priority Filter` (updated by H1) and `Layer 2 - LLM Re-Score` (still reading the pre-H1 condition) |
| B03 | SETUP | manim | GRAPHIC | B03_StructuralGap (scenes.py) | 30.70s | The real `Layer 2 - LLM Re-Score` jsCode condition and its two branches — the 12 H1-unlocked items fall into the unconditional "not reviewed" branch every time |
| B04 | DISCOVERY-FIX | manim | GRAPHIC | B04_TheGateDiff (scenes.py) | 19.30s | The real diff: `urgency_score > 6` replaced by `impact_level === 'Critical' \|\| impact_level === 'High'`; Ollama call/fail-open handling/output fields unchanged |
| B05 | VERIFICATION | manim | GRAPHIC | B05_LiveGateComparison (scenes.py) | 22.27s | This session's own live query against `mycroft_intelligence` (411 rows): old re-score gate 119, new re-score gate 131, exact parity with the 131 alerting rows, 12 covered / 0 regressions |
| B06 | HONEST-LIMITS | manim | GRAPHIC | B06_HonestLimits (scenes.py) | 28.63s | 2 honest-limit cards, full weight: (1) everything else in the node/pipeline untouched; (2) no claim of an observed production incident |
| B07 | TAKEAWAY | manim | GRAPHIC | B07_Statement (scenes.py) | 11.95s | Statement card: a fix that unlocks new alerts has to carry its safety net with it |
| B08 | SIGN-OFF | manim | GRAPHIC | B08_BrandOutro (scenes.py) | 1.51s | @HumanitariansAI brand card, "explained with Claude Code", "in for Sai Pranavi J." — very short beat |

## Lane summary
- MANIM: all 9 beats, self-contained in this reel's own `scenes.py` (landscape) and
  `vertical/scenes.py` (native-portrait companion). No pantry stills, no Remotion components, no
  `brutalist/` toolkit changes.
- Library-first check (GATE L): ran `./art scenes "stale gate diff: sibling n8n nodes, one gate
  updated one not, before/after code comparison, review-branch flow diagram, verification table
  with counts 119 to 131, two honest-limit cards"` before authoring. No genuine hit — every
  candidate returned belongs to a different channel/persona's Remotion component library
  (cwc-workshops, theme-factory, hai-brutalist-series, branding-and-ai), not this fellow's own house
  convention of self-contained Manim scenes used across all 20 prior episodes (H1 and this reel's
  own direct template). Treated as a confirmed miss, not a license to slate — authored directly in
  Manim per this fellow's established series convention, same as every sibling reel.
- Style/palette/helpers (PALETTE, `T()`, `fit()`, `panel()`, `box_around()`) copied verbatim from
  this fellow's closest sibling — the H1 reel
  (`2026-12-02-the-alert-that-trusted-the-wrong-score`, this build's direct template) — for house-
  style consistency.
- Every quoted code line (B02/B03's real node names and conditions, B04's real diff) and every
  count/result (B05's live-DB comparison table) is verbatim from the real source files cited in
  `SOURCES.md`. Nothing paraphrased except the B01/B02/B06/B07 on-screen summary/statement cards,
  which are intentionally shorter restatements of their own spoken narration (same convention as
  every sibling reel); the spoken VO itself paraphrases code identifiers into plain English (see
  `FACTCHECK.md`) while the on-screen code/diff/table text stays verbatim throughout.
- B05 shows the full real before/after comparison table, per `FACTCHECK.md` item #7 and the
  Legibility Contract — this session's own live `psql` query against `localhost:5431/
  mycroft_intelligence`, matching `I1-VERIFICATION.md`'s own reported narrative exactly (119 -> 131,
  exact parity with the 131 alerting rows, 12 newly covered, 0 regressions).
- B06's two honest limits are stated at full weight, neither softened, per `FACTCHECK.md` items
  #9/#10 and house style — unlike last week's H1 video, this video does NOT carry a "not yet
  pushed" caveat: commit `57f260c` is confirmed pushed to the fork remote this session (see
  `FACTCHECK.md` item #11), so B04/README state the push status plainly, with no open item.

## Vertical companion
`vertical/scenes.py` holds the native-portrait redesign of all 9 beats, built for `./art vertical`
— see that file's module docstring for the per-beat side-by-side -> stacked notes.

## QC status
See `BUILD-LOG.md` for GATE A/B/V results and per-beat visual-inspection findings from the render
pipeline.
