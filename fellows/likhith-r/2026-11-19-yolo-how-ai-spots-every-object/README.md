# YOLO: How AI Spots Every Object in Real Time

**Fellow:** Likhith R. · **Week:** 2026-11-16 to 2026-11-22 · **Builder:** `ai-explainer` on `claude-hai` · **Voice:** Kokoro `am_onyx` (AI narration)

A 60-second explainer on YOLO: how one network looking at a frame once, through a 7 × 7 grid and non-max suppression, made object detection fast enough for live video, where it still struggles, and why its creator stepped away from the field.

## This week's contribution
- **Question:** How does a camera find every car, person and bike in a frame fast enough for live video?
- **Prediction:** I expected the speed to come from a smaller network. I didn't realise it came from asking the question once for the whole image instead of thousands of times, one region at a time.
- **What I built/tried:** 12 beats: the hook, R-CNN's ~2,000 regions, Redmon's 2015 idea, the 7 × 7 grid, non-max suppression and IoU, 45 vs 155 fps, the flock-of-birds weakness, Redmon's 2020 statement, and the close. Every computed number comes from `evidence/yolo_toy.py`, a numpy run of YOLO v1's bookkeeping (grid, IoU, NMS) on a drawn street. Eight custom dual-aspect scenes in `scenes/Yolo.tsx`, reading numbers only from `scenes/yoloData.ts`.
- **Observed result:** Both cuts render at native 4K (60.0 s). GATE F, L, T (unmodified checker) and V (0 blocker / 0 major) pass on 16:9 and 9:16.
- **Next experiment:** Run a real pretrained detector on a crowded street clip and count which small objects it misses.

## Human and AI work
**My decisions, implementation and verification:**
- Chose the topic and wrote the content brief (the points the beats cover), and set the 12-beat / ~60 s / Kokoro `am_onyx` / native 16:9 + 9:16 constraints.
- Set the branding: @HumanitariansAI channel, "Irreducibly Human" kicker, greetings ("Namaskaram, Likhith" on 16:9, "Hey, Likhith" on 9:16) and the required opening line.
- Watched both the 16:9 and 9:16 cuts, checked each claim in `FACTCHECK.md` against the sources, and approved the final masters.

**AI tools/voices used and what they generated:**
- Claude Code (Anthropic) drafted the beat sheet and narration, wrote the custom scenes in `scenes/`, wrote and ran the evidence code, checked claims against `SOURCES.md`, ran the Brutalist pipeline and gates, and fixed layout defects found in visual QC.
- Narration is an AI voice (Kokoro `am_onyx`, local). **It is not a recording of Likhith.**

**What I rejected or corrected:**
- "Before 2015" was heard as "For 2015" by both Whisper models, so the narration says "Until 2015" (the screen keeps "Before 2015").
- The toy is YOLO's bookkeeping, not a trained network: the 21 detections are jittered copies of the drawn boxes, and the screen says so ("drawn scene · boxes from our toy run").
- "At most 8 of 14 birds findable" is an upper bound from the grid (2 boxes per cell), not a detector result, and the fact-check says so.
- The street is drawn with faceless silhouettes; no real camera footage or faces.
- At the master stage the type check read the road and the box outlines as tiny text; colours were changed in `Yolo.tsx` and the checker was left untouched.

**What remains unverified or failed:**
- The required intro "Hi, I am Likhith…" is spoken by the AI narrator; the AI narration is disclosed on screen (opening beat and outro).
- Redmon's original tweet could not be opened (X needs a login); the quote comes from two reports of it (Synced and The Batch).
- "Later versions improved" and the list of uses are kept general, with no version numbers or benchmark scores.
- YouTube 4K processing check and the professors' publication decision are pending.

## Reproduce
- **Brutalist version/commit:** nikbearbrown/brutalist.art `a187fab` (Remotion 4.0.535 / React 19).
- **Source commit used for this export:** not committed — `a187fab` plus local changes: `Yolo.tsx`, `yoloData.ts`, `JevExplainer.tsx`, `HaiOutro.tsx` under `runtime/remotion/src/`, each exported component registered in `Root.tsx` twice: under its own name at 1920×1080, and with a `916` suffix at 1080×1920. `type_check.py` is the unmodified toolkit version.
- **Beat sheet and custom scene files:** `beat_sheet.json` (16:9), `vertical/beat_sheet.json` (9:16), `scenes/Yolo.tsx`, `scenes/yoloData.ts`, `scenes/JevExplainer.tsx`, `scenes/HaiOutro.tsx`.
- **Commands** (toolkit root, Python 3.12 venv, MacTeX on PATH; reel at `youtube/brutalist/claude-hai-yolo/`):
  ```bash
  .venv/bin/python -I <reel>/evidence/yolo_toy.py && .venv/bin/python -I <reel>/evidence/make_scene_data.py   # regenerates yoloData.ts
  python3 runtime/scripts/generate_audio_kokoro.py <reel> --speed 1.25   # speeds used: 1.25 (all beats)
  python3 runtime/scripts/remotion_scenes.py <reel>
  ./art run <reel>                                              # 16:9 review
  ./art vertical <reel>                                         # then restore vertical/beat_sheet.json from this folder
  python3 runtime/scripts/remotion_scenes.py <reel>/vertical
  ./art final <reel>                                            # 16:9 master (GATE T first)
  ./art final <reel>/vertical --height 3840                     # 9:16 master
  ```
- **Input/source links:** [SOURCES.md](SOURCES.md) · executable evidence in [`evidence/`](evidence/)
- **Approvals and checks:** [FACTCHECK.md](FACTCHECK.md) (signed off by Likhith), [TYPECHECK.md](TYPECHECK.md) and [vertical/TYPECHECK.md](vertical/TYPECHECK.md) (GATE T PASS), [CHECKS-REPORT.md](CHECKS-REPORT.md), [BUILD-LOG.md](BUILD-LOG.md).

## Watch and review
- **Landscape** — [Watch `landscape/H-YOLOHowAISpotsEveryObjectInRealTime_LikhithR.mp4`](https://drive.google.com/file/d/1dLuH8gOv-f5nndGQ2bqVCPFveXzEhnui/view?usp=sharing) — 3840×2160 — 60.0 s — SHA-256 `28ff40e59e3db70f4f9dd0441253c3eaf46ec73de2da20ababd1aa28ad21ebf3` (final master, `.verified.json` receipt: ready)
- **Vertical** — [Watch `vertical/V-YOLOHowAISpotsEveryObjectInRealTime_LikhithR.mp4`](https://drive.google.com/file/d/1FpHYwaV2usLKVTS5GnkxwAo4A4hJAS6y/view?usp=sharing) — 2160×3840 — 60.0 s — SHA-256 `bcee68cfbbf0942bf93c37f1379d586a625a86f978abc4fdaaebeaa433f70c12` (final master, `.verified.json` receipt: ready)
- Sources/large assets Drive link: none
- PM review status: pending
- YouTube 4K processing check: pending upload
- Professors' publication decision: pending

## Folder contents
- `README.md` — this report · `FRICTIONAL.md` — process log · `description.txt` — video description
- `beat_sheet.json` / `vertical/beat_sheet.json` — 16:9 / 9:16 production plans · `SCRIPT.md` — narration
- `SOURCES.md`, `FACTCHECK.md`, `SHOTLIST.md`, `PROMPTS.md`, `CHECKS-REPORT.md`, `BUILD-LOG.md`, `TYPECHECK.md` (+ `vertical/TYPECHECK.md`) — sources, claims, shots, prompts, pre-render checks, build record, type-lock gate
- `BUILD-PROMPT.md` — the build prompt
- `scenes/` — custom Remotion scene code (`JevExplainer.tsx` holds the shared stage helpers; `HaiOutro.tsx` is the outro; `yoloData.ts` is generated from the evidence run)
- `evidence/` — the executed code and its real output shown on screen
