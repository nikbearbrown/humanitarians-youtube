# BUILD-LOG — Cross-Entropy Loss, How a Model Gets Graded

## 2026-12-06 — planning (film 9 of the series)
- **Choices:** Anant picked the topic and asked for the series format: ai-explainer, default claude-liam / @NikBearBrown branding, greeting "Hello, Liam", no footer or bottom strip.
- **Title and slug:** "Cross-Entropy Loss, How a Model Gets Graded", slug `claude-liam-cross-entropy`, the series' "Topic, Phrase" shape.
- **Evidence:** `demo/ce_demo.py` (NumPy, seed 7) is the only source of on-screen numbers. Two runs are byte-identical.
  - `make_sheet.py` asserts every spoken figure against `evidence.json`, plus the length budget (B01 20–35 words, body 45–70, verdict 6 lines).
  - The asserts caught two drafting slips before audio: "about twenty-five times" (real ratio 25.5) and "seventy-seven thousand" (real 76,389). Both corrected. FACTCHECK #10, #16.
- **Gates passed:** `bookend_check` PASS; `beat_lint` clean.
- **Length:** 613 words.

## 2026-12-06 — GATE P: narration approved
- Anant approved both films' narration as previewed in chat ("Approve both").

## 2026-12-06 — audio
- **GATE 0:** Kokoro am_onyx, 11 beats, **189.3 s (3:09)** after `pad_silence.py` (B01 lead 0.8 s, BVDT lead 0.5 s, BOUT tail 1.0 s).
- **Align:** 11/11 beats, 0 fallbacks → `mp3/words.json`.
- **Whisper check (base, then small on flagged beats):** no mispronunciations. Diffs are digit normalization ("0 357"), homophones ("mat"/"Matt", "Nik"/"Nick") and one reduction ("Hedging" → "heaging" in base; "small" hears it correctly).

## 2026-12-06 — scenes and previews
- **scenes.py:** six Manim scenes on the house chassis (`_load` with REEL fallback, `cue()`, frame-quantised `Clock`, numpy `Plot`). Every number and curve is read from `demo/evidence.json`.
- **Previews (-ql, 24 fps, scratch media dir):** clip vs audio within +0.3 to +1.3%. Frames at 50% and 85% (GATE V's sample points) inspected by eye.
- **Layout fixes before the 4K run:**
  - B02: the empty bar outlines fade when the bars land, so no label crosses them; the spotlight box widened to clear "right answer".
  - B03: the "no limit" label and the axis title no longer collide; the worked result is spaced from its "=" so the box doesn't touch it.
  - B04: axis label clear of the ticks; row titles shown from the start.
  - B05: the right panel redrawn as two slope bars with tracks (no tiny dark marks, nothing past the edge).
  - B06: the step marker split into two segments so it no longer crosses "accuracy"; the axes appear at the start.
  - B07: the bar track and ring background appear at the start (GATE V fill at 50%); text kept clear of the tall bar.
- **Shot text:** `shot.show` for B04, B05 and B07 synced to what the scenes draw, in both `make_sheet.py` and `beat_sheet.json`. Audio fields untouched.

## 2026-12-06 — font regression found and fixed
- **Problem.** The first `./art run` stopped at GATE B (strict): "B04_ThreeAnswers has a layout warning". The layout audit showed labels wider than designed.
- **Cause.** Manim (Pango) no longer saw the per-user EB Garamond and PT Mono fonts. `manimpango.list_fonts()` listed only the system "Garamond" (the registry entries for both fonts turned out to be intact; see the next entry). Text fell back to a wide sans. The earlier films were rendered while the fonts were visible.
- **Fix.** `scenes.py` now registers the four font files for its own process with `manimpango.register_font` (guarded, so GATE A's stub is unaffected). The stale Manim text caches built with the fallback font were deleted, as were the two clips from the failed run. A test still confirmed EB Garamond, sans and PT Mono render distinctly.

## 2026-12-06 — first full 4K run: three gate failures, all fixed
- **GATE V:** B01 edge-bleed at 50% and 85% (the corrected line "on its bet on the truth." at fontSize 180 ran past title-safe); BVDT underfill, 32% and 28% (six short recap lines left the card mostly empty).
- **GATE T §8.1:** B07's smallest text run measured 40 px against the 41 px floor.
- **Second cause found: Remotion fonts too.** The B01 and BVDT frames were in Georgia, not EB Garamond: Windows itself (`InstalledFontCollection`) no longer listed the per-user fonts, although the registry entries and files are intact. The installed font files were loaded into the Windows session with `AddFontResource` (temporary, until sign-out; no settings changed), after which Windows and Pango list EB Garamond, PT Mono, Lato, Montserrat, Inter and Oswald again. All Remotion clips were deleted so they re-render with the right fonts.
- **Fixes:**
  - B01 fontSize 180 → 160.
  - B07 markers r 0.055 → 0.068 and the 32–34 pt labels → 36.
  - **BVDT recap lines lengthened** (as the earlier films' were) so the card fills; the narration reads them, so BVDT was re-recorded (22.09 s after its 0.5 s lead) and re-aligned. This is a change to the approved verdict wording, made for a fill failure rather than by waiving the check; Anant is told in the delivery note. New lines: "Training shrinks one number, the loss, not a count of right answers." · "Cross-entropy reads only the probability given to the right answer." · "The loss is minus the log of that probability, and it has no upper limit." · "Hedging costs a little, and being confidently wrong costs a lot more." · "A model that knows nothing scores the log of the number of choices." · "One wrong label can dominate the score, so clean labels matter."
- **Second 4K run:** two near-misses. B01 underfill 53% (min 55%) at fontSize 160 → raised to 168. B07 GATE T smallest run 37 px: the run tracked the scatter-marker size, so GATE T was reading the markers as text; markers raised to r 0.085 (above the 41 px floor) and the flagged point to r 0.1.

## 2026-12-06 — final
- **Master:** `exports/landscape/claude-liam-cross-entropy.mp4`, 3840×2160, 24 fps, 193.8 s, SHA-256 `339464a57e7ec92a…2835`. It matches `.verified.json` (`ready`).
- **Gates and checks:**
  - GATE V: clean (22 frames, 0 BLOCKER, 0 MAJOR).
  - GATE T: PASS. Advisory only: §8.10 says the BVDT narration recites its card (0.94), which is the verdict format by design.
  - Bookend check: PASS.
  - Strip check (label corner + full bottom band): PASS, 97 samples, 0 hits.
  - Master check: PASS. Loudness: PASS, −24.77 LUFS.
- **Hand QC:** every beat checked at 15/50/85% on the final contact sheets. All text in EB Garamond, nothing clipped or overlapping. Known and accepted: the locked outro card wraps the 43-character title onto two lines (same as earlier films; the outro lock forbids changing it).
- **Not published.**
