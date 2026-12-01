# BUILD-PROMPT — Checking Was the Hard Part

`R=weekly_updates/2026-11-27-checking-was-the-hard-part`, from the toolkit root. Evidence: PROMPTS.md.

```bash
python3 $R/build_beats.py --check && python3 $R/build_beats.py && python3 $R/fill_narration.py
.venv/bin/python runtime/scripts/generate_audio_kokoro.py $R
python3 $R/build_beats.py
python3 $R/make_plates.py                                  # B01 B03 B05 B06, both aspects
for b in B00 B02 B04 B07 B08 B09; do python3 runtime/scripts/remotion_scenes.py $R --only $b; done
./art run $R && ./art final $R                              # -> renders/, then copy into $R as 1127-…
python3 runtime/scripts/shorts.py $R --vertical
for b in B00 B02 B04 B07 B08 B09; do python3 runtime/scripts/remotion_scenes.py $R/vertical --only $b; done
./art run $R/vertical --height 3840; ./art final $R/vertical --height 3840 --out renders   # then copy in
```

Portrait-only edits: none. Keep a copy of each master in renders/ (finished masters have vanished from reel folders).
