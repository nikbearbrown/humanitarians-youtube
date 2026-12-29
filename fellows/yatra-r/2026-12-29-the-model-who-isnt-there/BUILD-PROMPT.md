# BUILD-PROMPT — The Model Who Isn't There.

The single paste-ready prompt that rebuilds this reel end to end. Run from the toolkit
root (`brutalist.art-main/`). Never publishes.

```
Rebuild the reel at ~/Downloads/brutalist-reels/youtube/yatra-the-model-who-isnt-there
("The Model Who Isn't There." — @Yatra, Kokoro af_bella, intro fixed verbatim:
"Hi, this is Yatra, Social Media Manager at Humanitarians AI").

Read skills/make/ai-explainer/SKILL.md completely first, then FACTCHECK.md. Four supplied points;
points 1, 2, 4 cite Agile Brand Guide, December 21, 2026; point 3 (agency demands) has no source. Hard rules:
  1. No statistics — none were supplied. MdlFeed's test has no values; "much of" stays words.
  2. Paraphrase, never quote. Every sourced beat cites Agile Brand Guide; B05 carries no source line.

Steps:
  1. GATE CHECK — 12 SHOW / 0 PUNT (CHECKS-REPORT.md); numeral sweep per FACTCHECK.md.
  2. AUDIO: .venv/bin/python runtime/scripts/generate_audio_kokoro.py <REEL>
     then copy each beat's actual_duration_s into its Mdl* props `data.durationS`.
  3. RENDER: ART_CONCURRENCY=4 .venv/bin/python runtime/scripts/remotion_scenes.py <REEL> --force
  4. COMPILE: .venv/bin/python runtime/scripts/compile.py <REEL> --height 2160
  5. VISUAL QC — read sampled frames, 9-point rubric → QC-LOG.md.
  6. 9:16: .venv/bin/python runtime/scripts/shorts.py <REEL> --handle "@Yatra";
     regenerate short/media/END.png at 2160x3840 (_endcard4k.py); render short beats;
     .venv/bin/python runtime/scripts/compile.py <REEL>/short --height 3840
  7. QC the portrait cut separately (keep-out y~1440 / x~960).
  8. REPORT. Do not publish.

Scenes: runtime/remotion/src/scenes/ModelWhoIsntThere.tsx (Mdl*, registered 16:9 + 916 in Root.tsx, MDL-BEGIN block).
Preview stills: bundle with --public-dir=<empty dir> (stale symlinks in public/); render path unaffected.
```
