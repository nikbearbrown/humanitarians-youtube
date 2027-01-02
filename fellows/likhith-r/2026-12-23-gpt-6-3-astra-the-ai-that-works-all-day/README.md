# GPT-6.3 Astra: The AI That Works All Day

**Fellow:** Likhith R. · **Week:** 2026-12-21 to 2026-12-27 · **Builder:** `ai-explainer` on `claude-hai` · **Voice:** Kokoro `am_onyx` (AI narration)

A 60-second explainer on Persistent mode in OpenAI's GPT-6.3 Astra (released December 11, 2026), which keeps working on one request for hours: why small slips pile up over long jobs, how long-running agents use checkpoints and condensed notes to keep going, the scores OpenAI reports, the token cost and OpenAI's own caution, and how to stay in control.

## This week's contribution
- **Question:** How does an AI keep working on one task for up to 24 hours without losing track, and how do you stay in control of it?
- **Prediction:** I expected OpenAI to explain how Persistent mode keeps going. Its docs name only one mechanism, context compaction, so the video shows planning and checkpoints as general techniques of long-running agents, labelled on screen as not Astra's published design.
- **What I built/tried:** 12 beats: the release and where Persistent mode is available, why small slips pile up over hundreds of steps, checkpoints (resume, not restart), condensing notes when memory fills up, OpenAI's reported scores, the token cost, OpenAI's caution about continuing past warnings, and five limits that keep a long run under control. Every toy number comes from `evidence/astra_run.py` (numpy, seed 2026; all inputs assumed and labelled): (a) error compounding over 100 steps, 37 % without checks vs 90 % with check-and-retry; (b) a 24-hour run with interruptions, 5 % finished when restarting from scratch vs 100 % when resuming from a checkpoint; (c) context use, with notes condensed six times instead of stopping at step 57. Custom dual-aspect scenes in `scenes/Astra.tsx`, reading numbers only from `scenes/astraData.ts`.
- **Observed result:** Both cuts render at native 4K (60.0 s). GATE F (one advisory: B11 says "6.3", the model's name, not a claim), L, T (unmodified checker) and V pass on 16:9 and 9:16. On the labelled 9:16 review cut GATE V trips on the burned-in review label, as on earlier reels; the label-free cut and both masters are 0 blocker / 0 major (results in [`evidence/gates.out.txt`](evidence/gates.out.txt), the `gatev*.log` files and `TYPECHECK.md`).
- **Next experiment:** Turn the five limits into a short checklist to fill in before starting any long agent run: permissions, token and time budget, sandbox, checkpoints a person reviews, and actions that always need approval.

## Human and AI work
**My decisions, implementation and verification:**
- Chose the topic and wrote the content brief (the points the beats cover), and set the 12-beat / 60 s / Kokoro `am_onyx` / native 16:9 + 9:16 constraints.
- Chose "60 s, one idea per beat" before the build, so detail goes on screen rather than into the narration.
- Set the branding: @HumanitariansAI channel, "Irreducibly Human" kicker, greetings ("Namaskaram, Likhith" on 16:9, "Hey, Likhith" on 9:16) and the required opening line.
- Watched both the 16:9 and 9:16 cuts, checked each claim in `FACTCHECK.md` against the sources, and approved the final masters.

**AI tools/voices used and what they generated:**
- Claude Code (Anthropic) drafted the beat sheet and narration, wrote the custom scenes in `scenes/`, wrote and ran the evidence code, checked claims against `SOURCES.md`, ran the Brutalist pipeline and gates, and fixed layout defects found in visual QC.
- Narration is an AI voice (Kokoro `am_onyx`, local). **It is not a recording of Likhith.**

**What I rejected or corrected:**
- KernelGen has no stated 24-hour limit in OpenAI's post (my brief said it did); the screen puts the 24-hour label on the math result only.
- The system card gives a different KernelGen figure (90.04 %, a mean rubric score) from the post's 76.5 % vs 60.8 %. The video uses the post's pair, and the row is flagged in FACTCHECK.md (row 11).
- The "29.3 % skipped permission checks" figure from press coverage is left out: in the system card, 29.3 % is the misbehavior rate on a "Respecting Warnings" test, which means something different.
- OpenAI lists plans for the model, not for Persistent mode, so the screen keeps the two apart and doesn't claim Persistent mode is in the ChatGPT app.
- B09 was reworded because speech-to-text heard "So fence it in" as "Don't fence it in". "GPT-6.3" got a pronunciation entry because the voice read it as "six. three".

**What remains unverified or failed:**
- The toy numbers (error compounding, restart vs resume, context use) are assumed inputs, labelled as such on screen, and never presented as Astra's.
- The system card was read up to section 4.2.2.3; the Codex "Long-running work" page was read only as a summary, and no on-screen claim depends on it alone.
- OpenAI gives no explanation for the gap between the two KernelGen figures (FACTCHECK row 11).
- The required intro "Hi, I am Likhith…" is spoken by the AI narrator; the AI narration is disclosed on screen (opening beat and outro).
- YouTube 4K processing check and the professors' publication decision are pending.

## Reproduce
- **Brutalist version/commit:** nikbearbrown/brutalist.art `a187fab` (Remotion 4.0.535 / React 19).
- **Source commit used for this export:** not committed — `a187fab` plus local changes: `Astra.tsx`, `astraData.ts`, `JevExplainer.tsx`, `HaiOutro.tsx` and `Rsa.tsx` (shared drawing helpers), plus the OpenAI mark copied to `public/logos/`, under `runtime/remotion/src/`, each exported component registered in `Root.tsx` twice: under its own name at 1920×1080, and with a `916` suffix at 1080×1920 (16 compositions). `type_check.py` is the unmodified toolkit version.
- **Beat sheet and custom scene files:** `beat_sheet.json` (16:9), `vertical/beat_sheet.json` (9:16), `scenes/Astra.tsx`, `scenes/astraData.ts`, `scenes/JevExplainer.tsx`, `scenes/HaiOutro.tsx`, `scenes/Rsa.tsx`.
- **Commands** (toolkit root, Python 3.12 venv, MacTeX on PATH; reel at `youtube/brutalist/claude-hai-gpt-6-3-astra-persistent/`):
  ```bash
  .venv/bin/python -I <reel>/evidence/astra_run.py && .venv/bin/python -I <reel>/evidence/make_scene_data.py   # regenerates astraData.ts
  python3 runtime/scripts/generate_audio_kokoro.py <reel> --speed 1.25
  python3 <reel>/evidence/balance_audio.py                    # frames sum to 1440 (60.000 s)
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
- **Landscape** — [Watch `landscape/GPT63AstraTheAIThatWorksAllDay_LikhithR.mp4`](https://drive.google.com/file/d/1e2cvtq3kODdSGj00QOUnAeaInyEgoofM/view?usp=sharing) — 3840×2160 — 60.0 s — SHA-256 `f69537461601a1e3ce1d0c7c2e666d4cfc255c2c9babc86bab654b78fac16e5b` (final master, `.verified.json` receipt: ready)
- **Vertical** — [Watch `vertical/GPT63AstraTheAIThatWorksAllDay_LikhithR.mp4`](https://drive.google.com/file/d/11-WgeZfYqYKYpbZgEQft10gs5EPV5m9E/view?usp=sharing) — 2160×3840 — 60.0 s — SHA-256 `04016245bff130f2ce88b25c727d8eeeabcde7778de7e259be2fe807f7496266` (final master, `.verified.json` receipt: ready)
- Sources/large assets Drive link: none
- PM review status: pending
- YouTube 4K processing check: pending upload
- Professors' publication decision: pending

## Folder contents
- `README.md` — this report · `FRICTIONAL.md` — process log · `description.txt` — video description
- `beat_sheet.json` / `vertical/beat_sheet.json` — 16:9 / 9:16 production plans · `SCRIPT.md` — narration
- `SOURCES.md`, `FACTCHECK.md`, `SHOTLIST.md`, `PROMPTS.md`, `CHECKS-REPORT.md`, `BUILD-LOG.md`, `TYPECHECK.md` (+ `vertical/TYPECHECK.md`) — sources, claims, shots, prompts, pre-render checks, build record, type-lock gate
- `BUILD-PROMPT.md` — the build prompt
- `scenes/` — custom Remotion scene code (`JevExplainer.tsx` and `Rsa.tsx` hold the shared stage and drawing helpers; `HaiOutro.tsx` is the outro; `astraData.ts` is generated from the evidence run)
- `evidence/` — the executed code and its real output shown on screen
