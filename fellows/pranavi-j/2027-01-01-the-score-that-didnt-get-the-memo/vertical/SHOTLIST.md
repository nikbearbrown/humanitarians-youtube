# SHOTLIST — The Score That Didn't Get the Memo
## Total: 181.17s measured audio (see beat_sheet.json actual_duration_s) · 9 beats · all
## Manim, no pantry/toolkit assets. Kokoro `af_bella` narration generated 2027-01-01.

| Beat | Act | Lane | Medium | Source/Pattern | Measured duration | Notes |
|---|---|---|---|---|---|---|
| B00 | TITLE | manim | GRAPHIC | B00_TitleCard (scenes.py) | 4.101224s | Silent title card: "The Score That Didn't Get the Memo" + @HumanitariansAI, no narration |
| B01 | EXEC-SUMMARY | manim | GRAPHIC | B01_ExecSummary (scenes.py) | 22.68s | Personal-intro card: name + role + required verbatim intro line + one-line plain-language summary, spoken |
| B02 | HOOK | manim | GRAPHIC | B02_TwoListsOneFlag (scenes.py) | 28.368s | Two keyword-list panels: enforcement (7 broader vs. 3 narrower words, 4 missing) and fraud (6 broader vs. 2 narrower words, 4 missing) — the missing words visually flagged |
| B03 | SETUP | manim | GRAPHIC | B03_TwoSourcesOfTruth (scenes.py) | 24.936s | The real `extractKeywords()` broader `keywordCategories` lines and the real `calculateBasicUrgency()` narrower inline checks, pre-fix, shown as two independently-written lists |
| B04 | DISCOVERY-FIX | manim | GRAPHIC | B04_OneSourceOfTruth (scenes.py) | 18.864s | The real diff: `calculateBasicUrgency` gains a `keywordMatches` parameter, both narrower inline checks replaced by `keywordMatches.enforcement`/`keywordMatches.fraud` |
| B05 | VERIFICATION | manim | GRAPHIC | B05_CorrectedNine (scenes.py) | 40.896s | This session's own re-derivation from the real stored text against `mycroft_intelligence`: 411 total / 3 excluded fixture rows / 408 reproducible / 9 corrected `urgency_score` / 0 `impact_level` changes, pushed-to-fork confirmation |
| B06 | HONEST-LIMITS | manim | GRAPHIC | B06_HonestLimits (scenes.py) | 30.624s | 2 honest-limit cards, full weight: (1) everything downstream of `urgency_score`/`impact_level` untouched; (2) the 3 non-reproducible fixture rows left exactly as stored, disclosed but not corrected |
| B07 | TAKEAWAY | manim | GRAPHIC | B07_Statement (scenes.py) | 9.192s | Statement card: two keyword lists for one concept is one list away from drifting again |
| B08 | SIGN-OFF | manim | GRAPHIC | B08_BrandOutro (scenes.py) | 1.512s | @HumanitariansAI brand card, "explained with Claude Code", "in for Sai Pranavi J." — very short beat |

## Lane summary
- MANIM: all 9 beats, self-contained in this reel's own `scenes.py` (landscape) and
  `vertical/scenes.py` (native-portrait companion), matching this fellow's established house
  convention (H1/I1/J1/K1's direct precedent). No pantry stills, no Remotion components, no
  `brutalist/` toolkit changes.
- Library-first check (GATE L): ran `./art scenes "two independently-written keyword lists for the
  same concept, broader vs narrower word-list comparison, before/after code diff with function
  signature change, live-DB re-derivation partition table summing to a total, two honest-limit
  cards"` before authoring. No genuine hit — every candidate returned belongs to a different
  channel/persona's Remotion component library, not this fellow's own house convention of
  self-contained Manim scenes. Treated as a confirmed miss, not a license to slate — authored
  directly in Manim, same as every sibling reel.
- Style/palette/helpers (PALETTE, `T()`, `fit()`, `panel()`, `box_around()`) copied verbatim from
  this fellow's closest sibling — the K1 reel
  (`2026-12-23-the-tier-that-couldnt-exist`, this build's direct template) — for house-style
  consistency.
- Every quoted code line (B03/B04's real node code, B04's real diff) and every count/result (B02's
  keyword-list counts, B05's live-DB re-derivation table) is verbatim from the real source files
  cited in `SOURCES.md`. Nothing paraphrased except the B01/B02/B06/B07 on-screen summary/statement
  cards, which are intentionally shorter restatements of their own spoken narration (same convention
  as every sibling reel); the spoken VO itself paraphrases code identifiers into plain English (see
  `FACTCHECK.md`) while the on-screen code/diff/table text stays verbatim throughout.
- B05 shows the full real re-derivation table, per `FACTCHECK.md` item #4 and the Legibility
  Contract — this session's own live `psql` query plus Python re-derivation against
  `localhost:5431/mycroft_intelligence`, matching `L1-VERIFICATION.md`'s own reported figures
  exactly (411/3/408/9/0).
- B06's two honest limits are stated at full weight, neither softened, per `FACTCHECK.md` items
  #7/#8/#9 and house style — the fix is confirmed pushed to the fork remote this session (see
  `FACTCHECK.md` item #6), so B05/README state the push status plainly, with no open item.

## Vertical companion
`vertical/scenes.py` holds the native-portrait redesign of all 9 beats, built for `./art vertical`
— see that file's module docstring for the per-beat side-by-side -> stacked notes.

## QC status
See `BUILD-LOG.md` for the full GATE A/B/V history, both aspects, including the documented
review-slate burn-in-overlay false positive distinguished from any real defects found and fixed.
