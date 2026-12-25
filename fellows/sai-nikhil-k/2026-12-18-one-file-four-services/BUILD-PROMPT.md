# BUILD-PROMPT — One File, Four Services

`R=weekly_updates/2026-12-18-one-file-four-services`, from the toolkit root.

```bash
# evidence (needs moto[s3,sqs,stepfunctions] + boto3; versions in evidence/requirements.lock)
(cd $R/evidence && /tmp/awsvenv/bin/python -I pipeline.py > pipeline.out 2> pipeline.err)
python3 $R/build_beats.py --check && python3 $R/build_beats.py && python3 $R/fill_narration.py
.venv/bin/python runtime/scripts/generate_audio_kokoro.py $R
python3 $R/build_beats.py
python3 $R/make_plates.py                                   # B01–B05, both aspects
for b in B00 B06 B07 B08 B09; do python3 runtime/scripts/remotion_scenes.py $R --only $b; done
./art run $R && ./art final $R --out $R
python3 runtime/scripts/shorts.py $R --vertical && python3 $R/fix_vertical.py   # B04 portrait contrast boxes
for b in B00 B06 B07 B08 B09; do python3 runtime/scripts/remotion_scenes.py $R/vertical --only $b; done
./art run $R/vertical --height 3840; ./art final $R/vertical --height 3840 --out $R
```

Kokoro: "S3", "SQS", "AWS", "Lambda", "moto" phonemized clean (ess three, ess-cue-ess, ay-double-u-ess,
moh-toh); no respellings. Portrait-only edits: B04 `qc.contrast_regions` via `fix_vertical.py`.
The 16:9 master vanished from the reel folder twice within minutes of export (2026-12-18); keep a copy outside the repo.
`make_plates.py` adds two layouts to last week's: `stack2` (two wide figures, one above the other) and `tall`
(one figure, a 1530 px box, for B04/B05's small labels). Per-plate credit comes from `build_beats.py CREDITS`.
Render the Remotion beats one per call and never two at once: a hung render (0 % CPU) left B08 stuck for
10 min on 2026-12-18; `pkill -9 -f chrome-headless-shell`, then re-render it.
