# BUILD-PROMPT — Check the Shape First

`R=weekly_updates/2026-12-04-check-the-shape-first`, from the toolkit root. Evidence commands: PROMPTS.md.

```bash
python3 $R/build_beats.py --check && python3 $R/build_beats.py && python3 $R/fill_narration.py
.venv/bin/python runtime/scripts/generate_audio_kokoro.py $R
python3 $R/build_beats.py && python3 $R/fill_narration.py
for b in B00 B01 B02 B03 B04 B05 B06 B07; do python3 runtime/scripts/remotion_scenes.py $R --only $b; done
python3 $R/add_logo.py $R                                  # LeetCode badge onto media/B04.mp4 (once per render)
./art run $R && ./art final $R                             # -> renders/, then move into $R as 1204-…
python3 runtime/scripts/shorts.py $R --vertical
for b in B00 B01 B02 B03 B04 B05 B06 B07; do python3 runtime/scripts/remotion_scenes.py $R/vertical --only $b; done
python3 $R/add_logo.py $R/vertical
./art run $R/vertical --height 3840; ./art final $R/vertical --height 3840 --out $R
```

Kokoro respellings (narration_text only; the screen keeps the real word): "Dijkstra" → "Dikestra" (raw reads
"DAY-kstra"); 209 → "two oh nine", 862 → "eight sixty-two"; 500,500 / 1,979 / 284 are spelled out in words.
`add_logo.py` refuses a clip it has already badged (it keeps the clean render as `media/_clean_B04.mp4`).
Portrait-only edits: see PEDAGOGY "9:16".
