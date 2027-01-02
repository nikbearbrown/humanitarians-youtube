# OpenAI Skydive: ChatGPT Takes the Mouse

**Fellow:** Likhith R. · **Week:** 2026-12-14 to 2026-12-20 · **Builder:** `ai-explainer` on `claude-hai` · **Voice:** Kokoro `am_onyx` (AI narration)

A 60-second explainer on OpenAI Skydive, launched in the ChatGPT Mac app on December 14, 2026: how streaming live video of the desktop replaces the old screenshot loop, why 17× faster actions make whole tasks only about 5× faster, how it makes everyday computer work easier, and the controls and limits that come with it.

## This week's contribution
- **Question:** How can ChatGPT now operate a computer in real time, and why doesn't a 17× faster agent finish tasks 17× faster?
- **Prediction:** I expected the speed-up to carry straight through to whole tasks. OpenAI's own numbers say 17× faster actions but about 5× faster tasks; working backwards with Amdahl's law, roughly 13 % of the old task time was waiting for apps to respond, which no model can shrink.
- **What I built/tried:** 12 beats: the hook, the old screenshot loop, live desktop video and direct voice input, OpenAI's speed claims, the Amdahl's-law explanation, how it makes life easier (voice, teaching by circling where to click, accessibility), staying in control (move the mouse, Escape twice, pauses before sending or deleting), privacy and hidden instructions on web pages, and the close. Every number comes from `evidence/skydive_run.py` (numpy): a labelled toy model of a 30-action task and an Amdahl solve from OpenAI's 11 → 2 minute and 17× figures. Custom dual-aspect scenes in `scenes/Skydive.tsx`, reading numbers only from `scenes/skydiveData.ts`.
- **Observed result:** Both cuts render at native 4K (60.0 s). GATE F, L, T (unmodified checker) and V (0 blocker / 0 major, including on each master) pass on 16:9 and 9:16 (results in [`evidence/gates.out.txt`](evidence/gates.out.txt), the `gatev*.log` files and `TYPECHECK.md`).
- **Next experiment:** Time a real screen-agent task step by step (model time vs waiting for the app) to measure the wait share directly instead of deriving it.

## Human and AI work
**My decisions, implementation and verification:**
- Chose the topic and wrote the content brief (the points the beats cover), and set the 12-beat / 60 s / Kokoro `am_onyx` / native 16:9 + 9:16 constraints.
- Set the branding: @HumanitariansAI channel, "Irreducibly Human" kicker, greetings ("Namaskaram, Likhith" on 16:9, "Hey, Likhith" on 9:16) and the required opening line.
- Watched both the 16:9 and 9:16 cuts, checked each claim in `FACTCHECK.md` against the sources, and approved the final masters.

**AI tools/voices used and what they generated:**
- Claude Code (Anthropic) drafted the beat sheet and narration, wrote the custom scenes in `scenes/`, wrote and ran the evidence code, checked claims against `SOURCES.md`, ran the Brutalist pipeline and gates, and fixed layout defects found in visual QC.
- Narration is an AI voice (Kokoro `am_onyx`, local). **It is not a recording of Likhith.**

**What I rejected or corrected:**
- Before the build I chose "60 seconds, one idea per beat"; dates, plan names and the weekly-hours figure are on-screen captions only.
- For the accessibility example I asked to say only what the sources say. OpenAI's post doesn't describe the advocates' video, so the screen credits CNBC, which reports two disability advocates editing a video with Skydive.
- OpenAI doesn't name the model Skydive runs on, publish latency in milliseconds or give an accuracy percentage, so the screen names no model and says "accuracy: similar · no % published".
- Prompt injection isn't in OpenAI's post; it's kept and labelled on screen as "a risk for any screen agent", our claim rather than OpenAI's.
- No OpenAI logo or demo footage is used; the desktop, cursor, mouse and keys are drawn.

**What remains unverified or failed:**
- "≈ 5.5×" is our division of OpenAI's 11 ÷ 2 minutes; OpenAI says "over 5×" (FACTCHECK row 9).
- The 87 % / 13 % split is derived with Amdahl's law from OpenAI's numbers and labelled as ours; OpenAI doesn't say which speed tier its OSWorld 2.1 run used (FACTCHECK row 11).
- The GPT-6.1 Terra system card's Skydive appendix was only partly read verbatim; no on-screen claim depends on it.
- The required intro "Hi, I am Likhith…" is spoken by the AI narrator; the AI narration is disclosed on screen (opening beat and outro).
- YouTube 4K processing check and the professors' publication decision are pending.

## Reproduce
- **Brutalist version/commit:** nikbearbrown/brutalist.art `a187fab` (Remotion 4.0.535 / React 19).
- **Source commit used for this export:** not committed — `a187fab` plus local changes: `Skydive.tsx`, `skydiveData.ts`, `JevExplainer.tsx`, `HaiOutro.tsx` under `runtime/remotion/src/`, each exported component registered in `Root.tsx` twice: under its own name at 1920×1080, and with a `916` suffix at 1080×1920. `type_check.py` is the unmodified toolkit version.
- **Beat sheet and custom scene files:** `beat_sheet.json` (16:9), `vertical/beat_sheet.json` (9:16), `scenes/Skydive.tsx`, `scenes/skydiveData.ts`, `scenes/JevExplainer.tsx`, `scenes/HaiOutro.tsx`.
- **Commands** (toolkit root, Python 3.12 venv, MacTeX on PATH; reel at `youtube/brutalist/claude-hai-openai-skydive/`):
  ```bash
  .venv/bin/python -I <reel>/evidence/skydive_run.py && .venv/bin/python -I <reel>/evidence/make_scene_data.py   # regenerates skydiveData.ts
  python3 runtime/scripts/generate_audio_kokoro.py <reel> --speed 1.25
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
- **Landscape** — [Watch `landscape/OpenAISkydiveChatGPTTakesTheMouse_LikhithR.mp4`](https://drive.google.com/file/d/1nOq0iwp31UnT6o7mTGJJUX_MZd1KaLF9/view?usp=sharing) — 3840×2160 — 60.0 s — SHA-256 `9109733801acff9a36a57f4ab228688a2f4580d3842defc7899f252d70431b42` (final master, `.verified.json` receipt: ready)
- **Vertical** — [Watch `vertical/OpenAISkydiveChatGPTTakesTheMouse_LikhithR.mp4`](https://drive.google.com/file/d/1Lf6shgjMY0ikfsMZ0ZoRC1U4-skY8wZN/view?usp=sharing) — 2160×3840 — 60.0 s — SHA-256 `1fc3356a0800feeb4b88065b7cf43d884d8bb92ad736071900283f1ed3f472e6` (final master, `.verified.json` receipt: ready)
- Sources/large assets Drive link: none
- PM review status: pending
- YouTube 4K processing check: pending upload
- Professors' publication decision: pending

## Folder contents
- `README.md` — this report · `FRICTIONAL.md` — process log · `description.txt` — video description
- `beat_sheet.json` / `vertical/beat_sheet.json` — 16:9 / 9:16 production plans · `SCRIPT.md` — narration
- `SOURCES.md`, `FACTCHECK.md`, `SHOTLIST.md`, `PROMPTS.md`, `CHECKS-REPORT.md`, `BUILD-LOG.md`, `TYPECHECK.md` (+ `vertical/TYPECHECK.md`) — sources, claims, shots, prompts, pre-render checks, build record, type-lock gate
- `BUILD-PROMPT.md` — the build prompt
- `scenes/` — custom Remotion scene code (`JevExplainer.tsx` holds the shared stage helpers; `HaiOutro.tsx` is the outro; `skydiveData.ts` is generated from the evidence run)
- `evidence/` — the executed code and its real output shown on screen
