# BUILD-LOG — pre-registration (vertical 9:16)

Made with `./art vertical` from the landscape reel, then built as its own beat
sheet (9:16 is a different sheet, never a crop). Same narration MP3s and
`mp3/timings.json` as landscape, so the runtime is the same: 64.5 s of
clips, review cut 64.7 s. Sources: see `../SOURCES.md` (this folder's
SOURCES.md points there). Toolkit untouched; every change is in this folder.

## Beat routing

| Beat | Portrait route |
|---|---|
| B00, B10 | ClaudeComposerAsk916 |
| B04, B07, B09 | FormBCard916 (`icon: "BOX"` on every item) |
| B01–B03, B05, B06, B08 | Manim, `vertical/scenes.py` (4.5 × 8 frame, labels ≥ size 32) |
| B11 | **Manim `B11_OutroCard`**: OutroSeries has no 916 variant, so this is flagged rather than center-cut |

## Portrait shortenings (screen text only; narration unchanged)

- **B00/B10:** the composer segment title uses non-breaking spaces ("Before You See the Results") so it wraps in two lines and doesn't run off the right edge.
- **B01:** larger type, five lines; the AI-voice note is stacked in four lines and sits higher (`DOWN * 1.98`).
- **B02:** no column heads. The left spine carries Score A/B/C → keep/drop → leaves. The count line is a stacked caption ("3 scores × 2 outlier rules × 2 tests = 12 analyses"), then "One hits p < 0.05".
- **B03:** the equation box is capped at 3.45 wide.
- **B05:** a fixed-size plan sheet with inline fields ("Outcome: final exam score", "Test: two-sided t-test, α = 0.05").
- **B06:** a vertical timeline, text capped at 3.2 wide. The source line is dropped; its content is in SOURCES.md.
- **B07:** the labels become "Abnormal return, 21 days" and "Test in both directions". The landscape "21-day abnormal return" and "Two-sided test" hyphens rendered as 41 px runs and failed GATE T §8.1.
- **B08:** Does and Doesn't are stacked; the Mycroft chip is three lines.
  - Reveal order: "Stop every change" → "Make every change visible" with ring and empty chip frame → the other rows → chip text on "Mycroft" (2.7 s).
  - Final spacing: "Does" 3.18, rows 2.53 and 1.62, "Doesn't" 0.62, rows 0.07, −0.41, −0.89, ring buff 0.08, chip at −2.16.

## Gate history

| Gate | Result |
|---|---|
| A / W | clean, after the landscape fixes were ported (fixed-geometry B02 edges, fixed-size B05 sheet, `np` import) |
| B (strict) | titles, tags and text-width warnings fixed over several passes (B02/B03 titles 2.7, B05, B06 width cap, B08). A late B08 re-space briefly put "Does" outside ±3.4 and "Doesn't" over "from unplanned"; both were fixed. Final: **CLEAN** |
| T | B07 §8.1 hyphen runs → relabelled. B01 §8.2: the note was 4 px below the safe box → moved up. B08 §8.2: the chip box was 48 px below → moved up and padding trimmed. Final: **PASS** |
| V on the review cut | 24 BLOCKER `edge-bleed`, all caused by the review-cut burn-ins (beat markers top and bottom; 4 frames also flag right). These are a known false positive of the review cut: `_qc/REPORT-review-cut-burnins.md` |
| V on the clean clips (strict) | concat of `clips/B00…B11.mp4` with no burn-ins, the same sampler: **24 frames, 0 BLOCKER / 0 MAJOR** (`_qc/REPORT-clean-clips.md`) |

`render_duration_s` was recomputed with compile's `prepare_timeline`, because
the build stamp fails (toolkit bug; see the landscape BUILD-LOG). Without that
fix, GATE V samples stale offsets.

## Eye check

Contact sheet at 15/50/85% of every beat, from the clean concat.
- **One defect found:** in B08 the ring cut through "Does", and "Doesn't" was jammed against "from unplanned". The gates missed it because the ring is not text. Fixed and re-checked at 50/85%.
- **Everything else:** legible, inside the frame, numbers agree with landscape, no terracotta text.
- **Known, minor:** B07's first label wraps as "Abnormal return, 21 / days".

## Pre-final changes and final (2026-12-06)

The changes are the same as landscape (see `../BUILD-LOG.md`):
- **B07:** new narration and audio (6.43 s).
- **Note:** "Narration: AI voice (Kokoro)" as a two-line stack, 32 pt, SOFT, at y −2.4 on B01 and B11. insider-signals-scoring uses −2.8, which would cross this reel's GATE T bottom line.
- **B08:** the chip border is GHOST.
- **`finish()`:** whole-frame fix, with the Manim cache cleared.
- **PEDAGOGY.md:** PASS, copied here.

Review-cut GATE V again shows only burn-in edge-bleed (`_qc/REPORT-review-cut-burnins.md`). Strict GATE V on the clean clips: 0/0.

`./art final --height 3840`: GATE T PASS (pre-check). Strict GATE V on the master: 24 frames, BLOCKER 0, MAJOR 0 (`_qc/REPORT-final.md`). GATE T on the master sliced per beat: PASS (`TYPECHECK-master.md`).

- `vertical/PreRegistration_GomathyS.mp4` · 2160 × 3840 · 65.292 s (1567 frames, audio 65.291 s)
- sha256 `5944ae20a0be73beff8c565f56f97c6107508d3bef47a90c55424a0c120295b0` (matches `PreRegistration_GomathyS.verified.json`, status ready)

Not committed.
