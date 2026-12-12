# BUILD-LOG — pre-registration

Landscape 16:9, 12 beats, review cut `pre-registration-slate.mp4` (64.7 s),
built 2026-12-06. Kokoro `af_bella` at speed 1.08, Plain register, `claude-hai`
channel (`@HumanitariansAI`, kicker "Irreducibly Human"). Title: "Why You
Decide the Rules Before You See the Results". No toolkit files edited;
everything lives in this folder. Not committed. No final master exported.

## Sources

General claims: Center for Open Science, cos.io/initiatives/prereg, only.
Nosek et al. 2018 (PNAS) **not used**: unreadable this session (pnas.org 403,
PMC bot check, other routes not permitted), so per the author nothing cites
or relies on it. Mycroft facts: committed `PRE_REGISTRATION.md` at
`mycroft-work` 9a21a37 and `status.md` at HEAD 2c52d54. Everything else is
labelled INFERENCE or constructed in `SOURCES.md`.

## Patterns reused (passed final in insider-buying-noise)

| Pattern | Here |
|---|---|
| `ClaudeComposerAsk`, largeText, `runningText: ""`, `modelLabel: "Claude"` | B00, B10 |
| `FormBCard` (subs ≤ 26 chars) | B04, B07, B09 |
| Ink-only Manim, `_label()` 4× layout, MathTex for math | B01–B03, B05, B06, B08 |
| Hesitant writer in Manim | B01 |
| `OutroSeries` (landscape) | B11 |

## Narration / runtime

| Version | Words | Audio @1.08 |
|---|---|---|
| approved script + B04 reworded to COS wording | 180 | 63.35 s |
| B06 rewritten by the author (2026-12-06), only B06 re-voiced | 184 | 64.31 s audio → 64.7 s cut |

B06 now: "My project wrote its first rules before any price existed, and every
later rule before any return was viewed." Re-voiced with
`generate_audio_kokoro.py --only B06 --speed 1.08`; the other eleven mp3s are
untouched (5.42 → 6.38 s). Word timing from faster-whisper (transcript matches
the text word for word) set the station cues: 1.0 s ("first rules"), 3.7 s
("every later"), 4.6 s ("return"; moved from 5.4 s after the eye check showed
station 3 unreadable at 85%).

Per-beat audio (s): B00 5.30 · B01 4.13 · B02 4.61 · B03 4.32 · B04 5.42 ·
B05 5.23 · B06 6.38 · B07 5.81 · B08 4.63 · B09 5.42 · B10 7.68 · B11 5.38.

Changes from the approved draft: B04 dropped "time-stamped / read-only" (OSF,
not a COS page) for COS's "submitting it to a registry"; B08 dropped "Fix
biased data" (no COS support); B07 sub "Holm-adjusted p-values" →
"Holm adjustment" (it wrapped as "p- / values").

## Gate results

| Gate | Result |
|---|---|
| F (paperwork) | pass |
| L (beat-mix lint) | clean |
| first build | **invalid**: run.sh discovers scenes with the regex `class X_Y(Scene)`; my scenes subclassed a `Timed` helper, so all six Manim beats compiled as slates and GATE V failed (10 MAJOR). Fixed by attaching the timing helpers to `Scene` and keeping every class `(Scene)`; a comment that itself matched the regex was reworded |
| A (static) | first run ERROR B02 (edge endpoints from text widths land off-frame under the checker's stub, same lesson as insider) and B08 (`np` not imported). Fixed: fixed-geometry edges, `import numpy as np`. Re-run: warning only (B01 text-only) |
| W (WCAG/margins) | pass |
| B (layout audit, strict) | B02 title and count line outside ±3.4 → titles 3.15 → 3.0 in all scenes, B02 heads/tree shifted. Then CLEAN, all six scenes |
| V (strict) | 24 frames, **0 BLOCKER / 0 MAJOR** |
| T | **PASS** |

Eye check: frames at 15/50/85% of every beat on a contact sheet
(`_qc/eye_sheet.png`). All text legible and inside the frame, numbers agree
beat to beat, no terracotta text (the OutroSeries underline is a rule, as in
insider-buying-noise). Two fixes from it (B06 station-3 cue, B07 sub); B06 and
B07 re-rendered, recompiled, GATE V 0/0 and GATE T PASS again. Known
non-blocking: `[art] WARNING: build stamp failed`; SKIN LINT "OUTRO LAW wants
ClaudeTitleOutro" (OutroSeries kept: it is the pattern that passed final).

### Stale `render_duration_s` (toolkit bug, not fixed here)

`compile.py`'s build stamp fails on every run (`'str' object has no attribute
'get'`: `_filled_by` calls `.get` on `shot.manim`, which is a string like
`"scenes.py::B06_MycroftTimeline"`). As a result the `render_duration_s` on disk
is never refreshed. After B06 was regenerated (5.42 → 6.38 s), the sheet still
said 5.458 s, so GATE V sampled B06–B11 at offsets up to 1 s off. Workaround
inside the reel folder only: recompute the field with compile's own
`prepare_timeline(folder, sheet, 24)` and write it via `build_safety.atomic_json`.
GATE V was then re-run on the corrected spans: **0 BLOCKER / 0 MAJOR**. The
toolkit is untouched; this is reported to the user as a bug.

## Pre-final changes (Gomathy's requests, 2026-12-06)

- **B07 narration:** "Then it locked in the backtest plan: one main outcome, one test, and no changes after viewing returns." Only B07 was regenerated (5.81 → 6.43 s); `render_duration_s` refreshed in both sheets via compile's `prepare_timeline`. Runtime 64.31 → 64.93 s of narration, 65.29 s timeline.
- **channel_title:** not present in either sheet; nothing to remove. compile burns no caption.
- **AI-voice note:** "Narration: AI voice (Kokoro)", 36 pt, SOFT, y ≈ −2.7 on B01 and on B11. This replaces the longer footer and drops "Script and research: Gomathy S." to match insider-signals-scoring.
- **B11:** OutroSeries is replaced by a Manim `B11_OutroCard` (eyebrow, title, underline, note), as in insider-signals-scoring.
- **PEDAGOGY.md:** verdict set to PASS (Gomathy's wording); copied to vertical/.

### Found and fixed while making the finals

1. **B08 Mycroft chip (GATE T §8.6b on the master).** The chip's INK border is read as a text run that encloses its own text (100% overlap). The source clip passed only because its midpoint fell mid-fade; every frame after the fade failed. The border is now GHOST (shape colour). §8.6b passes at 50%, 85% and on the last frame, in both orientations.
2. **Manim clips one frame short → audio cut at the end.**
   - The first master was 1564 frames against a 1567-frame timeline.
   - compile does not pad short clips, so picture ran ahead of sound by up to 3 frames, and about 0.1 s of B11's narration ("…Gomathy") was cut.
   - Cause: `finish()` waited to the raw audio length. Manim writes a static wait as int(d × fps) frozen frames, so k/24 could truncate to k−1.
   - Fix: `finish()` now reads `renderer.time` and asks for (k + 0.5)/24, which truncates to exactly k.
   - Manim's partial-movie cache (`media/videos/scenes/*/partial_movie_files`, 366 files) then kept serving the old closing wait for B06. The cache was cleared and every scene re-rendered.
   - Result: every clip equals its slot, 1567/1567 frames in both orientations.

## Final (landscape)

`./art final` (3840 × 2160): GATE T PASS (pre-check). Strict GATE V on the master: 24 frames, BLOCKER 0, MAJOR 0 (`_qc/REPORT-final.md`). GATE T on the master sliced per beat: PASS (`landscape/TYPECHECK-master.md`). Eye check of the master: no caption on B00; note on B01 and B11.

- `landscape/PreRegistration_GomathyS.mp4` · 3840 × 2160 · 65.292 s (1567 frames, audio 65.291 s)
- sha256 `3cf310a8ce58076e7f183ac8d1cf22f5070984c8e21234c6b3aa3360d8e1197a` (matches `PreRegistration_GomathyS.verified.json`, status ready)

The toolkit warning "build stamp failed" was printed again; not fixed (toolkit untouched). Not committed.
