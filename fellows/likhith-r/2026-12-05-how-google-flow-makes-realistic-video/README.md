# How Google Flow Makes Realistic Video

**Fellow:** Likhith R. · **Week:** 2026-11-30 to 2026-12-06 · **Builder:** `ai-explainer` on `claude-hai` · **Voice:** Kokoro `am_onyx` (AI narration)

A 60-second explainer on how Google Flow makes such realistic video: latent video diffusion as published for Google DeepMind's Veo 3, why denoising the whole clip at once keeps motion steady, what the model learned from captioned video, and the limits and watermarks that come with it.

## This week's contribution
- **Question:** How does a model turn one sentence into a short clip that looks like it was filmed?
- **Prediction:** I expected Flow to still run on Veo, and I thought realism came mostly from model size. Flow's default is now Gemini Omni, and a big part of the realism comes from denoising the whole clip together rather than frame by frame.
- **What I built/tried:** 12 beats: the hook, what Flow is and which models power it today, diffusion (noise in, clip out), latent space, a toy that compares frame-by-frame and whole-clip denoising, what the model learned and Veo 3's sound, the limits and SynthID, and the close. Every toy number comes from `evidence/video_toy.py`, a numpy run with the exact optimal denoiser on 1-D "videos" of a moving blob. Eight custom dual-aspect scenes in `scenes/Fv.tsx`, reading numbers only from `scenes/fvData.ts`.
- **Observed result:** Both cuts render at native 4K (60.0 s). GATE F, L, T (unmodified checker) and V (0 blocker / 0 major) pass on 16:9 and 9:16.
- **Next experiment:** Replace the exact denoiser with a small trained network, so the toy generalises to new clips instead of reproducing training ones.

## Human and AI work
**My decisions, implementation and verification:**
- Chose the topic and wrote the content brief (the points the beats cover), and set the 12-beat / ~60 s / Kokoro `am_onyx` / native 16:9 + 9:16 constraints.
- Set the branding: @HumanitariansAI channel, "Irreducibly Human" kicker, greetings ("Namaskaram, Likhith" on 16:9, "Hey, Likhith" on 9:16) and the required opening line.
- Watched both the 16:9 and 9:16 cuts, checked each claim in `FACTCHECK.md` against the sources, and approved the final masters.

**AI tools/voices used and what they generated:**
- Claude Code (Anthropic) drafted the beat sheet and narration, wrote the custom scenes in `scenes/`, wrote and ran the evidence code, checked claims against `SOURCES.md`, ran the Brutalist pipeline and gates, and fixed layout defects found in visual QC.
- Narration is an AI voice (Kokoro `am_onyx`, local). **It is not a recording of Likhith.**

**What I rejected or corrected:**
- My brief said Flow runs on Veo. Google's own pages show its default video model has been Gemini Omni Flash since I/O 2026 (now Omni 1.2 Flash), with only Veo 3.1 Lite left in Flow. The video says Flow launched on Veo and defaults to Gemini Omni today, and explains the mechanism with Veo 3 because that's the method Google published.
- Omni's model card only says it is "transformer-based", so the screen says its design is unpublished instead of guessing.
- Hands, liquids and objects passing through each other are shown as common failure examples, not as Google's own list; Google names text and complex motion.
- The toy uses an exact denoiser, so it reproduces training clips; that is disclosed, and the toy is labelled "TOY — not Veo" on screen.
- No Google demo frames or real people are used; the clip on screen is drawn for this video.

**What remains unverified or failed:**
- The required intro "Hi, I am Likhith…" is spoken by the AI narrator; the AI narration is disclosed on screen (opening beat and outro).
- Google doesn't publish Veo's latent size, parameter count, training-set size or frame rate.
- Flow's model lineup changes often; the B03 and B08 details are correct as of early December 2026 and may date.
- YouTube 4K processing check and the professors' publication decision are pending.

## Reproduce
- **Brutalist version/commit:** nikbearbrown/brutalist.art `a187fab` (Remotion 4.0.535 / React 19).
- **Source commit used for this export:** not committed — `a187fab` plus local changes: `Fv.tsx`, `fvData.ts`, `JevExplainer.tsx`, `HaiOutro.tsx` under `runtime/remotion/src/`, each exported component registered in `Root.tsx` twice: under its own name at 1920×1080, and with a `916` suffix at 1080×1920. `type_check.py` is the unmodified toolkit version.
- **Beat sheet and custom scene files:** `beat_sheet.json` (16:9), `vertical/beat_sheet.json` (9:16), `scenes/Fv.tsx`, `scenes/fvData.ts`, `scenes/JevExplainer.tsx`, `scenes/HaiOutro.tsx`.
- **Commands** (toolkit root, Python 3.12 venv, MacTeX on PATH; reel at `youtube/brutalist/claude-hai-google-flow/`):
  ```bash
  .venv/bin/python -I <reel>/evidence/video_toy.py && .venv/bin/python -I <reel>/evidence/make_scene_data.py   # regenerates fvData.ts
  python3 runtime/scripts/generate_audio_kokoro.py <reel> --speed <s>   # speeds used: 1.3, with B07 at 1.35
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
- **Landscape** — [Watch `landscape/HowGoogleFlowMakesRealisticVideo_LikhithR.mp4`](https://drive.google.com/file/d/19_u5ehktY9fdIfRqKL0AYpC_PvJ1Jy8I/view?usp=sharing) — 3840×2160 — 60.0 s — SHA-256 `b8f140e33f872d8c5e1228dfe7d8de5c29cc13fe6dc18834808c47be1083a6cc` (final master, `.verified.json` receipt: ready)
- **Vertical** — [Watch `vertical/HowGoogleFlowMakesRealisticVideo_LikhithR.mp4`](https://drive.google.com/file/d/1Bkk7hituVmsxxj_3t3ImbTzIhNeZZuFu/view?usp=sharing) — 2160×3840 — 60.0 s — SHA-256 `9030cde406e79eb6cf7647300e5b4c12e4e2d63f0502a2c623b38d5f6729ae0f` (final master, `.verified.json` receipt: ready)
- Sources/large assets Drive link: none
- PM review status: pending
- YouTube 4K processing check: pending upload
- Professors' publication decision: pending

## Folder contents
- `README.md` — this report · `FRICTIONAL.md` — process log · `description.txt` — video description
- `beat_sheet.json` / `vertical/beat_sheet.json` — 16:9 / 9:16 production plans · `SCRIPT.md` — narration
- `SOURCES.md`, `FACTCHECK.md`, `SHOTLIST.md`, `PROMPTS.md`, `CHECKS-REPORT.md`, `BUILD-LOG.md`, `TYPECHECK.md` (+ `vertical/TYPECHECK.md`) — sources, claims, shots, prompts, pre-render checks, build record, type-lock gate
- `BUILD-PROMPT.md` — the build prompt
- `scenes/` — custom Remotion scene code (`JevExplainer.tsx` holds the shared stage helpers; `HaiOutro.tsx` is the outro; `fvData.ts` is generated from the evidence run)
- `evidence/` — the executed code and its real output shown on screen
