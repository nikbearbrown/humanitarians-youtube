# BUILD-PROMPT — Test It Before Apple Does

`R=weekly_updates/2026-12-04-test-it-before-apple-does`, from the toolkit root. Evidence commands: PROMPTS.md.

```bash
python3 $R/build_beats.py --check && python3 $R/build_beats.py && python3 $R/fill_narration.py
.venv/bin/python runtime/scripts/generate_audio_kokoro.py $R
python3 $R/build_beats.py && python3 $R/fill_narration.py
for b in B00 B01 B02 B03 B04 B05 B06 B07 B08; do python3 runtime/scripts/remotion_scenes.py $R --only $b; done
./art run $R && ./art final $R                           # -> renders/, then move into $R as 1204-…
python3 runtime/scripts/shorts.py $R --vertical
for b in B00 B01 B02 B03 B04 B05 B06 B07 B08; do python3 runtime/scripts/remotion_scenes.py $R/vertical --only $b; done
./art run $R/vertical --height 3840; ./art final $R/vertical --height 3840 --out $R
```

Kokoro: decimals are spelled digit by digit in narration_text (`say()` in build_beats.py: "zero point one seven");
"M2 Pro" is narrated "M two Pro". The screen keeps the numerals.
If renders fail in ~4 s with a bundler stack: `cd runtime/remotion && npm ci --ignore-scripts` (node_modules lagged
package.json after the 12-01 merge). Portrait-only edits: see PEDAGOGY "9:16".
