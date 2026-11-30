# BUILD-PROMPT — The Ad in the Answer.

The single paste-ready prompt that rebuilds this reel end to end. Run from the toolkit
root (`brutalist.art-main/`). Never publishes.

```
Rebuild the reel at /Users/yatrarawat/Downloads/brutalist-reels/youtube/yatra-the-ad-in-the-answer
("The Ad in the Answer." — @Yatra, Kokoro af_bella, intro fixed verbatim:
"Hi, this is Yatra, Social Media Manager at Humanitarians AI").

Read skills/make/ai-explainer/SKILL.md completely first, then FACTCHECK.md. Two supplied points,
two sources (Read About AI, Nov 30, 2026; Peec AI, April 2026). Hard rules:
  1. No figure beyond 86.7%; `fill` only draws; the meter remainder carries no number.
  2. Paraphrase, never quote. Never merge the two sources; each figure keeps its own.
  3. No countries, prices, ad formats or brands — none were supplied (B04 stays a labelled sketch).
  4. B08 keeps the know / don't-know ledger + viewer check.

Steps:
  1. GATE CHECK — 12 SHOW / 0 PUNT (CHECKS-REPORT.md); numeral sweep per FACTCHECK.md.
  2. AUDIO: .venv/bin/python runtime/scripts/generate_audio_kokoro.py <REEL>
     If narration changes, copy each beat's actual_duration_s into its Ans* props `data.durationS`
     (Root.tsx reads it via calculateMetadata — no frame counts to retarget).
  3. RENDER: ART_CONCURRENCY=4 .venv/bin/python runtime/scripts/remotion_scenes.py <REEL> --force
  4. COMPILE: .venv/bin/python runtime/scripts/compile.py <REEL> --height 2160
  5. VISUAL QC — read sampled frames, 9-point rubric → QC-LOG.md.
  6. 9:16: .venv/bin/python runtime/scripts/shorts.py <REEL> --handle "@Yatra";
     regenerate short/media/END.png at 2160x3840 (_endcard4k.py); render short beats;
     .venv/bin/python runtime/scripts/compile.py <REEL>/short --height 3840
  7. QC the portrait cut separately (keep-out y~1440 / x~960).
  8. REPORT. Do not publish.

Preview stills: `remotion bundle` fails on stale symlinks in runtime/remotion/public/ — bundle with
--public-dir=<empty dir> for stills only; the render path itself is unaffected.
```
