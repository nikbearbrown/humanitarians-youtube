# BUILD-PROMPT — claude-hai-retina-heart

Run from the `brutalist.art` toolkit root. Free pipeline; no paid calls; never publishes.

```text
1. Requirement: runtime/remotion/src/scenes/RetinaHeart.tsx registered as RetinaEye, RetinaSignals, RetinaPipeline,
   RetinaRows, RetinaBars, RetinaLimits, RetinaBloom (+ each *916); ChannelTitleOutro with handleStyle;
   icons/logos/mediwhale and icons/logos/google.
2. Evidence: the saved sources in evidence/ (FDA 510(k) summary + record for K262958, Poplin et al. 2018, Mediwhale
   release, WashU release, Ghenciu et al. 2024). make_sheet.py stops if any on-screen value is missing from them.
3. python3 make_sheet.py author
4. .venv/bin/python runtime/scripts/generate_audio_kokoro.py <reel> --speed 0.9
5. python3 make_sheet.py finish
6. cp beat_sheet.json beat_sheet.pre-remotion.json; python3 runtime/scripts/remotion_scenes.py <reel>
7. python3 make_docs.py; ./art final <reel> --height 2160 --fps 30 --out <reel>/exports
8. ./art vertical <reel>; python3 make_vertical.py; python3 runtime/scripts/remotion_scenes.py <reel>/vertical
9. ./art final <reel>/vertical --height 3840 --fps 30 --out <reel>/exports/vertical
10. Visual QC: read frames of every beat in both masters; GATE T and Gate V clean; beat-lint clean.
```
