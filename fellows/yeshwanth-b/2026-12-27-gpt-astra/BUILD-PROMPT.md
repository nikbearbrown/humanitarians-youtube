# BUILD-PROMPT — claude-hai-gpt-astra

Run from the `brutalist.art` toolkit root. Free pipeline; no paid calls; never publishes.

```text
1. Requirement: runtime/remotion/src/scenes/AstraTopic.tsx registered in Root.tsx (9 compositions, each with *916).
2. python3 make_sheet.py author        # stops if an on-screen fact is missing from evidence/pages
3. python3 runtime/scripts/generate_audio_kokoro.py <reel> --speed 0.9
4. python3 make_sheet.py finish
5. ./art vertical <reel>; python3 make_vertical.py
6. python3 runtime/scripts/remotion_scenes.py <reel>   and   <reel>/vertical
7. ./art final <reel> --fps 30 --out <reel>/exports
8. ./art final <reel>/vertical --fps 30 --height 3840 --out <reel>/exports/vertical
9. python3 make_docs.py; read frames of every beat in both masters
```
