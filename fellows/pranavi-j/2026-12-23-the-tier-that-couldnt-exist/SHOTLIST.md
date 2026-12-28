# SHOTLIST — The Tier That Couldn't Exist
## Total: 180.21s target (measured audio, see beat_sheet.json render_duration_s) · 9 beats · all
## Manim, no pantry/toolkit assets. Kokoro `af_bella` narration generated 2026-12-23.

| Beat | Act | Lane | Medium | Source/Pattern | Measured duration | Notes |
|---|---|---|---|---|---|---|
| B00 | TITLE | manim | GRAPHIC | B00_TitleCard (scenes.py) | 4.101224s | Silent title card: "The Tier That Couldn't Exist" + @HumanitariansAI, no narration |
| B01 | EXEC-SUMMARY | manim | GRAPHIC | B01_ExecSummary (scenes.py) | 21.43s | Personal-intro card: name + role + required verbatim intro line + one-line plain-language summary, spoken |
| B02 | HOOK | manim | GRAPHIC | B02_TheImpossibleZero (scenes.py) | 17.40s | The real live `impact_level` distribution: Critical 33, High 98, Medium 280, Low 0 of 411 total rows — flagged as structurally impossible, not rare |
| B03 | SETUP | manim | GRAPHIC | B03_FloorMeetsThreshold (scenes.py) | 26.11s | The real `calculateBasicUrgency` baseline-score line and the real `determineImpactLevel` Medium-threshold line, with both numbers (5 = 5) collapsed onto each other |
| B04 | DISCOVERY-FIX | manim | GRAPHIC | B04_OneCharacterFix (scenes.py) | 23.47s | The real diff: `urgencyScore >= 5` -> `urgencyScore >= 6` on the Medium line only; High/Critical thresholds and OR-conditions unchanged |
| B05 | VERIFICATION | manim | GRAPHIC | B05_CleanPartition (scenes.py) | 34.03s | This session's own live query against `mycroft_intelligence` (411 rows): 234 Medium->Low / 6 stays elevated / 171 unaffected = 411, pushed-to-fork confirmation |
| B06 | HONEST-LIMITS | manim | GRAPHIC | B06_HonestLimits (scenes.py) | 40.87s | 2 honest-limit cards, full weight: (1) everything downstream of `impact_level` untouched; (2) the separate narrower-vs-broader keyword-list asymmetry flagged but not fixed here |
| B07 | TAKEAWAY | manim | GRAPHIC | B07_Statement (scenes.py) | 11.11s | Statement card: a tier that's defined but can never be assigned is still broken |
| B08 | SIGN-OFF | manim | GRAPHIC | B08_BrandOutro (scenes.py) | 1.51s | @HumanitariansAI brand card, "explained with Claude Code", "in for Sai Pranavi J." — very short beat |

## Lane summary
- MANIM: all 9 beats, self-contained in this reel's own `scenes.py` (landscape) and
  `vertical/scenes.py` (native-portrait companion), matching this fellow's established house
  convention (H1/I1/J1's direct precedent). No pantry stills, no Remotion components, no
  `brutalist/` toolkit changes.
- Library-first check (GATE L): ran `./art scenes "four-tier severity distribution with one
  impossible tier, baseline-score-equals-threshold collapse diagram, before/after code comparison,
  live-DB partition table summing to a total, two honest-limit cards"` before authoring. No genuine
  hit — every candidate returned belongs to a different channel/persona's Remotion component
  library, not this fellow's own house convention of self-contained Manim scenes. Treated as a
  confirmed miss, not a license to slate — authored directly in Manim, same as every sibling reel.
- Style/palette/helpers (PALETTE, `T()`, `fit()`, `panel()`, `box_around()`) copied verbatim from
  this fellow's closest sibling — the J1 reel
  (`2026-12-15-the-daily-digest-that-lost-count`, this build's direct template) — for house-style
  consistency.
- Every quoted code line (B03/B04's real node code, B04's real diff) and every count/result (B02's
  live distribution, B05's live-DB partition table) is verbatim from the real source files cited in
  `SOURCES.md`. Nothing paraphrased except the B01/B02/B06/B07 on-screen summary/statement cards,
  which are intentionally shorter restatements of their own spoken narration (same convention as
  every sibling reel); the spoken VO itself paraphrases code identifiers into plain English (see
  `FACTCHECK.md`) while the on-screen code/diff/table text stays verbatim throughout.
- B05 shows the full real partition table, per `FACTCHECK.md` item #5 and the Legibility Contract —
  this session's own live `psql` query against `localhost:5431/mycroft_intelligence`, matching
  `K1-VERIFICATION.md`'s own reported narrative exactly (234/6/171, summing to 411).
- B06's two honest limits are stated at full weight, neither softened, per `FACTCHECK.md` items
  #7/#8/#9 and house style — the fix is confirmed pushed to the fork remote this session (see
  `FACTCHECK.md` item #6), so B05/README state the push status plainly, with no open item.

## Vertical companion
`vertical/scenes.py` holds the native-portrait redesign of all 9 beats, built for `./art vertical`
— see that file's module docstring for the per-beat side-by-side -> stacked notes.

## QC status
See `BUILD-LOG.md` for the full GATE A/B/V history, both aspects, including the documented
review-slate burn-in-overlay false positive distinguished from any real defects found and fixed.
