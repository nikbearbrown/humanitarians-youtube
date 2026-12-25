# BUILD-PROMPT — Eleven Rows Left

`R=weekly_updates/2026-12-18-eleven-rows-left`, from the toolkit root.

```bash
(cd $R/evidence && python3 tally.py Gavia-test-checklist-2026-12-14.xlsx > tally.out \
   && bash repo_state.sh ~/Documents/gavia > repo_state.out)
python3 $R/build_beats.py --check && python3 $R/build_beats.py && python3 $R/fill_narration.py
.venv/bin/python runtime/scripts/generate_audio_kokoro.py $R
python3 $R/build_beats.py
python3 $R/make_plates.py                                   # B03, B04, B05, B07, both aspects
for b in B00 B01 B02 B06 B08 B09 B10; do python3 runtime/scripts/remotion_scenes.py $R --only $b; done
./art run $R && ./art final $R --out $R
python3 runtime/scripts/shorts.py $R --vertical && python3 $R/fix_vertical.py   # B05 portrait contrast boxes
for b in B00 B01 B02 B06 B08 B09 B10; do python3 runtime/scripts/remotion_scenes.py $R/vertical --only $b; done
./art run $R/vertical --height 3840; ./art final $R/vertical --height 3840 --out $R
```

Kokoro respellings (narration only; on-screen text keeps the real names): "Vegnet" → "Veg Net",
"0.7.1" → "zero point seven point one", "0.7.0" → "zero point seven". The narration avoids "Use default"
(Kokoro reads "use" as the noun).
`make_plates.py` is reel 1's plus a `frame` option (a 4 px rule outline for app screenshots on cream) and a
logo path resolved against the reel folder (`images/src/gavia_mark.png`, the Gavia icon cropped to its ink).
B05 carries `qc.contrast_regions` (the checklist's pastel fills read 0.17 whole-frame on GATE V); its
portrait boxes are in `fix_vertical.py`.
Render Remotion beats one per call, never two at once; never run `build_beats.py` while `remotion_scenes.py`
runs (it writes the sheet back). Copy the master outside the repo as soon as `./art final` finishes.
