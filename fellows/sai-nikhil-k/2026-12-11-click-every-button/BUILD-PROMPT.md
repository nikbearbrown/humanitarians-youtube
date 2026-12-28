# BUILD-PROMPT — Click Every Button

`R=weekly_updates/2026-12-11-click-every-button`, from the toolkit root. `S` = a scratch folder.

```bash
# 1. The checklist (Sai's file, copied into evidence/)
python3 -I $R/evidence/tally.py $R/evidence/Gavia-test-checklist-2026-12-14.xlsx > $R/evidence/tally.out

# 2. Gavia at aba90fa (0.7.0 + serde_json bump), three scratch clones, never ~/Documents/gavia
git clone ~/Documents/gavia $S/v070 && git -C $S/v070 checkout aba90fa      # suites (pristine)
git clone $S/v070 $S/v070ex                                                  # + examples
git clone $S/v070 $S/v070ui                                                  # + patched preview
cp -R ~/Documents/gavia/desktop/node_modules $S/v070/desktop/ $S/v070ui/desktop/   # copies, not links
cp -R ~/Library/Gavia/tests/{loons,plants,calls} $S/samples/                 # read only

# 3. Re-run the 15 automated suites
$R/evidence/run_suites.sh $S/v070 > $R/evidence/run_suites.out

# 4. Real Service output per sample file + Issue #1 reproduced
cp $R/evidence/{wire_json,storage_nest}.rs $S/v070ex/desktop/src-tauri/examples/
(cd $S/v070ex/desktop/src-tauri && cargo run -q --release --example wire_json -- loon_v1 $S/samples/loons/*.jpg ...) > $R/evidence/wire_json.out
(cd $S/v070ex/desktop/src-tauri && cargo run -q --release --example storage_nest) > $R/evidence/storage_nest.out

# 5. Screens: the 0.7.0 interface showing that output; cards from the files
python3 -I $R/evidence/patch_preview.py $S/v070ui/desktop
(cd $S/v070ui/desktop && npx vite --host 127.0.0.1 --port 5173 --strictPort) &
python3 -I $R/evidence/capture.py $R/evidence/wire_json.out $S/samples $S/cap http://127.0.0.1:5173/
python3 -I $R/evidence/crop_screens.py $S/cap $R/images/src
python3 -I $R/evidence/render_cards.py $R/evidence $R/images/src

# 6. The reel
python3 $R/build_beats.py --check && python3 $R/build_beats.py && python3 $R/fill_narration.py
.venv/bin/python runtime/scripts/generate_audio_kokoro.py $R
python3 $R/build_beats.py
python3 $R/make_plates.py                                   # B01 B03 B05, both aspects
for b in B00 B02 B04 B06 B07 B08 B09; do python3 runtime/scripts/remotion_scenes.py $R --only $b; done
./art run $R && ./art final $R --out $R
```

Kokoro respellings (narration only; screens keep the real names): `0.7.0` → "zero point seven",
`Vegnet` → "Veg Net". "Use default" was reworded ("moving storage back to its default"): Kokoro reads
"use" as the noun.
