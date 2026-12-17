# BUILD-PROMPT — More Than a DMG

`R=weekly_updates/2026-11-27-more-than-a-dmg`, from the toolkit root. Evidence: PROMPTS.md.

```bash
python3 $R/build_beats.py --check && python3 $R/build_beats.py && python3 $R/fill_narration.py
.venv/bin/python runtime/scripts/generate_audio_kokoro.py $R
python3 $R/build_beats.py
python3 $R/make_plates.py                               # B01 B04 B05, both aspects
for b in B00 B02 B03 B06 B07 B08; do python3 runtime/scripts/remotion_scenes.py $R --only $b; done
./art run $R && ./art final $R                           # -> renders/, then move into $R as 1127-…
python3 runtime/scripts/shorts.py $R --vertical
for b in B00 B02 B03 B06 B07 B08; do python3 runtime/scripts/remotion_scenes.py $R/vertical --only $b; done
./art run $R/vertical --height 3840; ./art final $R/vertical --height 3840 --out $R
```

Kokoro: "spctl" is spoken as "s p c t l"; "0x2" is narrated as "hex two". Portrait-only edits: none.
The live capture (B01) needs Sai hands-off and a build this Mac hasn't approved; see PEDAGOGY "Evidence".
