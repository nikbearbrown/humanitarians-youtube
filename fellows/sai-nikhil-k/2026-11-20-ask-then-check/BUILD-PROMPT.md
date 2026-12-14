# BUILD-PROMPT — Ask, Then Check

`R=weekly_updates/2026-11-20-ask-then-check`, from the toolkit root.

```bash
# evidence (see PROMPTS.md for the llama-server line)
python3 -I $R/evidence/text_to_filter.py > $R/evidence/text_to_filter.out
python3 $R/build_beats.py --check && python3 $R/build_beats.py && python3 $R/fill_narration.py
.venv/bin/python runtime/scripts/generate_audio_kokoro.py $R
python3 $R/build_beats.py
python3 $R/make_plates.py                                   # B01 B03 B05, both aspects
for b in B00 B02 B04 B06 B07 B08; do python3 runtime/scripts/remotion_scenes.py $R --only $b; done
./art run $R && ./art final $R --out $R
python3 runtime/scripts/shorts.py $R --vertical
for b in B00 B02 B04 B06 B07 B08; do python3 runtime/scripts/remotion_scenes.py $R/vertical --only $b; done
./art run $R/vertical --height 3840; ./art final $R/vertical --height 3840 --out $R
```

Kokoro: "GBR" is spoken as "G B R"; "US" reads correctly (not "U.S.", which pauses).
Portrait-only edits: none. The saved page lives at `brutalist.art/netflix/` — never commit it.
