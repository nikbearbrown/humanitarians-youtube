# SHOTLIST — The Daily Digest That Lost Count
## Total: 172.375s measured (2:52.4) · 9 beats · all Manim, no pantry/toolkit assets
## Kokoro `af_bella` narration generated 2026-12-16; GATE V clean (0 BLOCKER/0 MAJOR) on the true
## final master, both aspects — see BUILD-LOG.md.

| Beat | Act | Lane | Medium | Source/Pattern | Measured duration | Notes |
|---|---|---|---|---|---|---|
| B00 | TITLE | manim | GRAPHIC | B00_TitleCard (scenes.py) | 4.101224s | Silent title card: "The Daily Digest That Lost Count" + @HumanitariansAI, no narration |
| B01 | EXEC-SUMMARY | manim | GRAPHIC | B01_ExecSummary (scenes.py) | 25.87s | Personal-intro card: name + role + required verbatim intro line + one-line plain-language summary, spoken |
| B02 | HOOK | manim | GRAPHIC | B02_ThirdPlaceTimeline (scenes.py) | 22.18s | Three-card dated timeline: H1 (Dec 2, fixed), I1 (Dec 7, fixed), J1 (Dec 15, found today) — all three originally reading `urgency_score > 6` |
| B03 | SETUP | manim | GRAPHIC | B03_OneFilterFourPlaces (scenes.py) | 26.42s | The real `Generate HTML Report` jsCode filter line, with four arrows fanning to the stat card, section header count, item list, and JSON summary |
| B04 | DISCOVERY-FIX | manim | GRAPHIC | B04_TheGateDiff (scenes.py) | 22.99s | The real diff: `urgency_score > 6` replaced by `impact_level === 'Critical' \|\| impact_level === 'High'`; HTML/CSS templating and other stat fields unchanged |
| B05 | VERIFICATION | manim | GRAPHIC | B05_LiveGateComparison (scenes.py) | 24.46s | This session's own live query against `mycroft_intelligence` (411 rows): old gate 119, new gate 131, 12 covered / 0 regressions, identical row ids to H1/I1, pushed-to-fork confirmation |
| B06 | HONEST-LIMITS | manim | GRAPHIC | B06_HonestLimits (scenes.py) | 33.65s | 2 honest-limit cards, full weight: (1) everything else in the node + D1's unrelated fourth-place fix untouched; (2) no claim of an observed missed-alert incident |
| B07 | TAKEAWAY | manim | GRAPHIC | B07_Statement (scenes.py) | 11.02s | Statement card: a rule redefined in one place doesn't travel on its own |
| B08 | SIGN-OFF | manim | GRAPHIC | B08_BrandOutro (scenes.py) | 1.51s | @HumanitariansAI brand card, "explained with Claude Code", "in for Sai Pranavi J." — very short beat |

## Lane summary
- MANIM: all 9 beats, self-contained in this reel's own `scenes.py` (landscape) and
  `vertical/scenes.py` (native-portrait companion), matching this fellow's established house
  convention (H1/I1's direct precedent). No pantry stills, no Remotion components, no `brutalist/`
  toolkit changes.
- Library-first check (GATE L): ran `./art scenes "stale gate diff: three-place timeline, one
  filter fanning to four downstream readers, before/after code comparison, verification table with
  counts 119 to 131, two honest-limit cards"` before authoring. No genuine hit — every candidate
  returned belongs to a different channel/persona's Remotion component library, not this fellow's
  own house convention of self-contained Manim scenes. Treated as a confirmed miss, not a license to
  slate — authored directly in Manim, same as every sibling reel.
- Style/palette/helpers (PALETTE, `T()`, `fit()`, `panel()`, `box_around()`) copied verbatim from
  this fellow's closest sibling — the I1 reel
  (`2026-12-07-the-review-that-never-got-the-memo`, this build's direct template) — for house-style
  consistency.
- Every quoted code line (B02/B03's real node names and conditions, B04's real diff) and every
  count/result (B05's live-DB comparison table) is verbatim from the real source files cited in
  `SOURCES.md`. Nothing paraphrased except the B01/B02/B06/B07 on-screen summary/statement cards,
  which are intentionally shorter restatements of their own spoken narration (same convention as
  every sibling reel); the spoken VO itself paraphrases code identifiers into plain English (see
  `FACTCHECK.md`) while the on-screen code/diff/table text stays verbatim throughout.
- B05 shows the full real before/after comparison table, per `FACTCHECK.md` item #6 and the
  Legibility Contract — this session's own live `psql` query against `localhost:5431/
  mycroft_intelligence`, matching `J1-VERIFICATION.md`'s own reported narrative exactly (119 -> 131,
  12 newly covered, 0 regressions, identical row ids to H1/I1).
- B06's two honest limits are stated at full weight, neither softened, per `FACTCHECK.md` items
  #5/#9 and house style — the fix is confirmed pushed to the fork remote this session (see
  `FACTCHECK.md` item #8), so B05/README state the push status plainly, with no open item.

## Real build defects found and fixed (not false positives)
- Landscape, GATE B (pre-true-master): `B04_TheGateDiff`'s title sat too close to the top safe edge
  (one sample at the 3.4y boundary) — fixed by widening the top buff.
- Landscape, GATE V on the true master (first pass): `B02_ThirdPlaceTimeline` edge-bleed (its 3-card
  row was wider than the safe area) and `B03_OneFilterFourPlaces` underfill (41%, below the 55%
  floor) — fixed by capping B02's row to an explicit width budget and enlarging B03's fonts/padding
  (and, on the first iteration, discovering that a blanket post-hoc height upscale had silently
  re-inflated B02's row past its own width cap — fixed by only ever shrinking, never upscaling, the
  assembled group; see BUILD-LOG.md/FRICTIONAL.md for the full account).
- Vertical, proactive fixes before ever rendering: `B02_ThirdPlaceTimeline` and
  `B03_OneFilterFourPlaces` had the same class of per-card/per-panel width risk as the landscape
  lesson above (`name_t`/mono code lines fit to the content-width budget, but padding added after
  could still push a panel past it) — fixed with explicit `fit(group, MAX_W)` calls before ever
  rendering those two portrait scenes, applying the landscape lesson proactively rather than
  re-discovering it.
- Vertical height mistake, caught before building the true master: the first `./art run
  .../vertical` pass used `--height 1920` (review-only resolution, 1080x1920 clips) instead of the
  `--height 3840` this project's own prior episode documents using for the real final-master build —
  caught by checking clip resolution with `ffprobe` before trusting it, not by assuming. Discarded
  those clips and re-rendered at `--height 3840` (2160x3840 clips) before building the true vertical
  master.

## Vertical companion
`vertical/scenes.py` holds the native-portrait redesign of all 9 beats, built for `./art vertical`
— see that file's module docstring for the per-beat side-by-side -> stacked notes.

## QC status
GATE V on the TRUE final master, both aspects: **0 BLOCKER, 0 MAJOR**.
- Landscape: `deliverables/landscape/DigestLostCount_SaiPranaviJ.mp4` — 3840x2160, 24fps, 172.375s
- Vertical: `deliverables/vertical/DigestLostCount_SaiPranaviJ.mp4` — 2160x3840, 24fps, 172.291667s
  (identical runtime to landscape within frame-rounding — all 9 beats kept, no drops)

See `BUILD-LOG.md` for the full GATE A/B/V history and the documented review-slate burn-in-overlay
false positive (distinct from the real defects listed above).
