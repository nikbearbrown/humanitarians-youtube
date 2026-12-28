# BUILD-LOG — insider-signals-scoring

Landscape 16:9, 12 beats, review cut `insider-signals-scoring-slate.mp4`
(65.75 s, 3840 × 2160, SHA-256 `8fddaa73…6ea170`), built 2026-12-06.
Kokoro `af_bella` at speed 1.08, Plain register, `claude-hai` channel,
`@HumanitariansAI`, kicker "Irreducibly Human". Title: "From 50,000 Insider
Buys to 518 Strong Signals". Opens with the required line "Hi, I am Gomathy,
and this video is about …" (FELLOWS-SUBMISSION.md); the AI voice is disclosed
on screen for all of B00. **Review cut only: `./art final` not run. Not committed.**

## Toolkit state

brutalist.art at `ad329089` **with uncommitted local changes** (not made in this
build): `runtime/qc/final_frame_check.py`, `runtime/remotion/package-lock.json`,
`runtime/remotion/src/{ClaudeScienceIllu,deckPatterns}.tsx`,
`runtime/remotion/src/illustrations/structural.tsx`,
`runtime/remotion/src/scenes/OutroCTA.tsx`. The `final_frame_check.py` change
matters here: GATE V now also ignores the review-cut timecode strip
(top-right, 15% × 6.5% of the frame), so content in that corner is not checked
on review cuts. None of the patterns used here is in the other changed files.
No toolkit file was edited by this build; everything lives in this folder.

## Data

Only committed Mycroft files at `GomathySelvamuthiah/mycroft` commits 9a21a37,
838dde3, 78872e5, 2c52d54 (read with `git show` in `~/Brutalist/mycroft-work`).
Every number and its file: `SOURCES.md`. Two derived numbers, both asserted in
`scenes.py`: 15,449 (sum of the earlier filters) and rank 3,907 (⌈0.9 × 4,341⌉).
No return figure anywhere; the backtest (Rule 14) has not been run.

## Patterns reused (passed final in insider-buying-noise)

| Pattern | Here |
|---|---|
| `ClaudeComposerAsk`, largeText, `runningText: ""`, `modelLabel: "Claude"` | B00, B10 |
| `FormBCard` (subs ≤ 26 chars) | B06, B08, B09 |
| Ink-only Manim, `_label()` 4× layout, MathTex for math | B01–B05, B07 |
| Hesitant writer in Manim | B01 |
| `OutroSeries` (landscape) | B11 |
| **New to this reel:** `metadata.channel_title` first-beat caption, text "Narration: AI voice (Kokoro)" | B00 (compile.py overlay) |

## Narration / runtime

| Version | Words | Audio @1.08 |
|---|---|---|
| approved draft (B00 confirmed, B04 ink-only, B07 user wording) | 183 | 70.14 s |
| Option A trims, user-approved: B01, B02, B04, B08, B10 (+ on-screen prompt), B11 | ~170 | **65.52 s** → 65.75 s cut |

Only the six trimmed beats were regenerated (`--only B01 B02 B04 B08 B10 B11
--speed 1.08`). Per-beat audio (s): B00 7.34 · B01 5.86 · B02 4.90 · B03 4.46 ·
B04 5.23 · B05 5.26 · B06 5.33 · B07 5.23 · B08 6.00 · B09 3.86 · B10 7.75 · B11 4.30.
Trims were measured beforehand in a scratch copy, not estimated.

## Gate results

| Gate | Result |
|---|---|
| F (paperwork) | pass |
| L (beat-mix lint) | clean |
| A (static) | first run: ERROR B04. (1) `.width`-computed x positions read out of frame under the checker's stub → `aligned_edge`; (2) "shapes never change": the stub records neither `SurroundingRectangle` nor shapes inside `LaggedStart` → explicit `RoundedRectangle` box, underlines passed straight to `play()`. Re-run: B01 warning only ("text-only", hesitant writer) |
| W (WCAG/margins) | pass, all six scenes |
| B (layout audit, strict) | B04: example caption at y −3.42, outside safe → tables and example raised. B05: "rank 4,341" right edge 6.44 → end labels aligned to their ticks. Then CLEAN, all six |
| V (strict) | first cut: MAJOR B03_50 low-contrast (frame caught Insider C's soft text mid-fade) and B07_50 / B07_85 underfill (39% / 53%; SKIP lines faded in late). B03 retimed so every fade ends by ~2.05 s; B07 shows SKIP + by-period lines with the bar, larger type. Re-run: **24 frames, 0 BLOCKER / 0 MAJOR** |
| T | **PASS, 12/12** (min text-run 46 px vs 41 px floor, B03) |

Eye check: frames at 15/50/85% of every beat on a contact sheet
(`_qc/eye/sheet.png`). Two fixes from it that no gate flagged: B04's worked
example sat tight under "Other 0.5" and the Σ subscript under "Role weight"
(formula raised, rows tightened, example lowered); B07's equation sat tight
under the STRONG/WATCH labels (lowered). Re-checked after the fix. All text
legible; numbers agree beat to beat (50,446 in B00 and B02; 518 / 4,341 in
B00, B07, B09); no terracotta text (the only terracotta is the composer's
send button and the OutroSeries underline, as in insider-buying-noise).
Known non-blocking: B06/B08/B09 FormBCards don't reach 55% fill (sparse by
design, same as the earlier reels).

## Open: the AI-narration caption sits below title-safe (both orientations)

Found while checking the vertical (details in `vertical/BUILD-LOG.md`). The
`metadata.channel_title` caption "Narration: AI voice (Kokoro)" is placed by
`compile.py` at 40 px above the bottom edge. Measured on this 3840 × 2160 cut:
caption box x 1556–2283, y 2052–2120; title-safe bottom is y 2052, so the whole
caption is in the bottom margin. **GATE V never checked it here:** the box lies
inside the checker's burn-in exclusion (x < 60%, y > 94%), so "0 BLOCKER" says
nothing about the caption. It is legible on this cut (read on the contact
sheet), but a bottom-margin caption can sit under a player's controls. It is
the only on-screen AI disclosure. Not changed: moving it needs either a
`compile.py` change (public toolkit) or a different disclosure placement, which
is Gomathy's call.

## Resolved (Gomathy's decision): in-scene disclosure on B11

Decision: keep the compile caption as is, add "Narration: AI voice (Kokoro)"
inside the safe area on the B11 outro card, in Manim, in both orientations.
`compile.py` not changed. B11 moved from `OutroSeries` to
`scenes.py::B11_OutroCard` (title, @HumanitariansAI eyebrow, underline,
disclosure at y ≈ −2.7, SOFT ink, 36 pt; measured x ±2.81, y −2.93…−2.47,
inside safe). Only B11 re-rendered.

Results: GATE A/W/B clean; GATE T PASS (B11 min text-run 57 px ≥ 41 px);
GATE V 24 frames, BLOCKER 0, MAJOR 0. Eye check at 64.6 s: disclosure legible,
inside safe. Review cut `insider-signals-scoring-slate.mp4` 65.71 s,
sha256 dbcf9e715f9a3d1d…

The compile caption is still below title-safe on B00; if a later 9:16 final
fails only on that caption, it goes to Gomathy before anything changes.

## Final (landscape)

PEDAGOGY verdict set to PASS (Gomathy). `./art final` at 2160: GATE T PASS;
strict GATE V on the master 24 frames, BLOCKER 0, MAJOR 0 (`_qc/REPORT-final.md`;
the B00 compile caption sits inside the checker's burn-in exclusion, so it was not
checked). `landscape/InsiderSignalsScoring_GomathyS.mp4` 3840 × 2160, 65.708 s,
sha256 e860242ca267bdc3e55818d7430bb1c4cfebd039cf70007c633859d8264c604c.
compile printed "WARNING: build stamp failed: 'str' object has no attribute 'get'"
(toolkit warning, output written; not investigated).

## Caption removed; disclosure on B01 + B11; finals redone (Gomathy's decision, option 2)

The earlier landscape final above (sha e860242c…) is superseded.
- `metadata.channel_title` removed from both beat sheets; `compile.py` unchanged.
- `B01_HesitantWriter` now shows "Narration: AI voice (Kokoro)" (36 pt, SOFT, y ≈ −2.7,
  same style as B11) for the whole beat. Only B01 re-rendered; layout audit CLEAN;
  review-cut GATE V 24 frames, 0 BLOCKER, 0 MAJOR. Eye check at 12.0 s: legible, inside safe.
- `./art final` (3840 × 2160): GATE T PASS; strict GATE V on the master 24 frames,
  BLOCKER 0, MAJOR 0 (`_qc/REPORT-final.md`). B00 checked by eye: no caption.
- `landscape/InsiderSignalsScoring_GomathyS.mp4` 3840 × 2160, 65.708 s,
  sha256 15d3e662d749f6c01df05e93f11ff019dc513ee53f9873a755ebcf8ec49809c9.
- Toolkit warning "build stamp failed: 'str' object has no attribute 'get'" printed
  again; master written and verified; not investigated.
