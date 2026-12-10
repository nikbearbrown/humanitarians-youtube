# BUILD-PROMPT — The Twin You'll Never Meet.

The single paste-ready prompt that rebuilds this reel end to end. Run from the toolkit
root (`brutalist.art-main/`). Never publishes.

```
Rebuild the reel at /Users/yatrarawat/Downloads/brutalist-reels/youtube/yatra-the-twin-youll-never-meet
("The Twin You'll Never Meet." — @Yatra, Kokoro af_bella, intro fixed verbatim:
"Hi, this is Yatra, Social Media Manager at Humanitarians AI").

Read skills/make/ai-explainer/SKILL.md completely first, then FACTCHECK.md. Four supplied points,
three sources (Under30CEO, Quartz, Technology Brief — all December 2026). Hard rules:
  1. No statistics — none were supplied. TwnLaunch has no rank; TwnMatch shows field names, never values.
  2. Paraphrase, never quote. Each claim keeps its own source.
  3. B06 names no one and shows no real posts (illustrative note required).

Steps:
  1. GATE CHECK — 12 SHOW / 0 PUNT (CHECKS-REPORT.md); numeral sweep per FACTCHECK.md.
  2. AUDIO: .venv/bin/python runtime/scripts/generate_audio_kokoro.py <REEL>
     then copy each beat's actual_duration_s into its Twn* props `data.durationS`.
  3. RENDER: ART_CONCURRENCY=4 .venv/bin/python runtime/scripts/remotion_scenes.py <REEL> --force
  4. COMPILE: .venv/bin/python runtime/scripts/compile.py <REEL> --height 2160
  5. VISUAL QC — read sampled frames, 9-point rubric → QC-LOG.md.
  6. 9:16: .venv/bin/python runtime/scripts/shorts.py <REEL> --handle "@Yatra";
     regenerate short/media/END.png at 2160x3840 (_endcard4k.py); render short beats;
     .venv/bin/python runtime/scripts/compile.py <REEL>/short --height 3840
  7. QC the portrait cut separately (keep-out y~1440 / x~960).
  8. REPORT. Do not publish.

Scenes: runtime/remotion/src/scenes/TwinNeverMeet.tsx (Twn*, registered 16:9 + 916 in Root.tsx, TWN-BEGIN block).
Preview stills: bundle with --public-dir=<empty dir> (stale symlinks in public/); render path unaffected.
```
