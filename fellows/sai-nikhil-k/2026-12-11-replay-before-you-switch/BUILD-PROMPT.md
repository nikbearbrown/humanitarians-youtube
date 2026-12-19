# BUILD-PROMPT — Replay Before You Switch

`R=weekly_updates/2026-12-11-replay-before-you-switch`, from the toolkit root.

```bash
python3 -I $R/evidence/replay_test.py > $R/evidence/replay_test.out     # deterministic, seed 1211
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

Kokoro: every unusual word phonemized clean ("ID" → eye-dee, "JSON", "checksum", "lineage"); no respellings.
Portrait-only edits: none. The saved page lives at `brutalist.art/netflix-migration/` — never commit it.
New in this reel's `make_plates.py`: layouts `hero`, `strip`, `stack2+1`; per-plate `max_scale`
(B01 2.6, B03 3.0; checked on a full-resolution crop); plate `notes` (cued text lines); the plate `logo`.
