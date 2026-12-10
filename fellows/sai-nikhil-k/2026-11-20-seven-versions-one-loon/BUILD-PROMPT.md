# BUILD-PROMPT — Seven Versions, One Loon

`R=weekly_updates/2026-11-20-seven-versions-one-loon`, from the toolkit root.
`S` = any scratch folder.

## 1. Evidence (re-runnable)

```bash
git clone https://github.com/nikhil-kunapareddy/gavia $S/gavia          # HEAD 0ec74c7
# sizes + the loon model's blob in every release
python3 $R/evidence/versions.py $S/gavia weekly_updates/09-18-1/data/Gavia_0.1.0_aarch64-1.dmg > $R/evidence/versions.out
# each release's interface, own lockfile: 0.1.0 = 152e81d frontend/+backend/, others = desktop/ at the tag
git -C $S/gavia archive 152e81d frontend backend | tar -x -C $S/v010
for t in v0.2.0 v0.3.0 v0.3.1 v0.4.0 v0.5.0 v0.6.0; do git -C $S/gavia archive $t desktop | tar -x -C $S/$(echo $t|tr -d .); done
(cd <each>/frontend|desktop && npm ci --ignore-scripts)
# 0.1.0's backend: venv from backend/requirements.txt (fastapi 0.115.6, onnxruntime 1.29.0, numpy 2.4.6, pillow 12.3.0)
DATA_DIR=$S/data010 TILING_ENABLED=false python -m uvicorn app.main:app --port 8010      # in $S/v010/backend
curl -F image=@weekly_updates/2026-10-02-refuse-dont-guess/images/src/loon-14.jpg 127.0.0.1:8010/api/detect > $R/evidence/detect_v010_backend.json
# Rust detector at v0.2.0 and v0.6.0 (copy evidence/detect_one.rs into desktop/src-tauri/examples/)
cargo run --release --example detect_one -- <loon-14.jpg> ...  > $R/evidence/detect_one_v0X0.out
python3 $R/evidence/same_loon.py > $R/evidence/same_loon.out
# previews show the real boxes; then serve every version (vite --port 5190..5196; 0.1.0 with VITE_API_PROXY_TARGET=http://127.0.0.1:8010)
python3 $R/evidence/patch_preview.py $S/v0X0/desktop
TOOLS=<playwright-core 1.50.1> CHROME=<chromium-1155> node $R/evidence/capture.mjs $R/evidence/capture <loon-14.jpg> $R/evidence/detect_one_v020.out $R/evidence/detect_one_v060.out
python3 $R/evidence/collect_images.py $S/gavia                                  # -> images/src/ + sidecars
```

## 2. Build

```bash
python3 $R/build_beats.py --check && python3 $R/build_beats.py && python3 $R/fill_narration.py
.venv/bin/python runtime/scripts/generate_audio_kokoro.py $R
python3 $R/build_beats.py                      # re-cue to the measured mp3s
python3 $R/make_plates.py                      # B01 B02 B03 B05 B06 B07 B09, both aspects
for b in B00 B04 B08 B10 B11 B12; do python3 runtime/scripts/remotion_scenes.py $R --only $b; done
./art run $R && ./art final $R
mv renders/claude-sai-seven-versions-one-loon.mp4 $R/1120-claude-sai-seven-versions-one-loon.mp4
mv renders/claude-sai-seven-versions-one-loon.verified.json $R/1120-claude-sai-seven-versions-one-loon.verified.json
python3 runtime/scripts/shorts.py $R --vertical
for b in B00 B04 B08 B10 B11 B12; do python3 runtime/scripts/remotion_scenes.py $R/vertical --only $b; done
./art run $R/vertical --height 3840
./art final $R/vertical --height 3840 --out $R
```

## Kokoro respellings (narration_text only; the screen keeps the real name)

`Loonet` → "Loon Net" · `Vegnet` → "Veg Net" · `BirdNET` → "Bird Net" ·
`Inter` (the typeface) is reworded to "one typeface" — Kokoro reads it "in-TER".
Version numbers are spoken as words ("zero point three point one").

## Portrait-only edits

None.
