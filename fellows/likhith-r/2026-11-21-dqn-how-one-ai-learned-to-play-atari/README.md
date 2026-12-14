# DQN: How One AI Learned to Play Atari

**Fellow:** Likhith R. · **Week:** 2026-11-16 to 2026-11-22 · **Builder:** `ai-explainer` on `claude-hai` · **Voice:** Kokoro `am_onyx` (AI narration)

A 60-second explainer on DQN: how DeepMind's Deep Q-Network learned Atari games from just pixels and score, the two tricks that kept it stable, what it achieved across 49 games, and where learning from score alone fails.

## This week's contribution
- **Question:** How did one AI learn to play Atari games from nothing but the pixels and the score?
- **Prediction:** I expected a small Q-network on a toy game to learn slowly and noisily. I didn't expect how readable the Q-values would become once each ball ended its own episode.
- **What I built/tried:** 12 beats: the Breakout tunnel, DeepMind's 2013 setup, Q-values, epsilon-greedy learning, experience replay and the target network, the 2015 Nature result on 49 games, Montezuma's Revenge, the path to AlphaGo, and the close. Every run number comes from `evidence/dqn_toy.py`, a numpy DQN on an 8 × 7 paddle game. Eight custom dual-aspect scenes in `scenes/Dqn.tsx`, reading numbers only from `scenes/dqnData.ts`.
- **Observed result:** Both cuts render at native 4K (60.0 s). GATE F, L, T (unmodified checker) and V (0 blocker / 0 major) pass on 16:9 and 9:16.
- **Next experiment:** Give the same toy agent a sparse-reward version of the paddle game and see how long it takes to score at all.

## Human and AI work
**My decisions, implementation and verification:**
- Chose the topic and wrote the content brief (the points the beats cover), and set the 12-beat / ~60 s / Kokoro `am_onyx` / native 16:9 + 9:16 constraints.
- Set the branding: @HumanitariansAI channel, "Irreducibly Human" kicker, greetings ("Namaskaram, Likhith" on 16:9, "Hey, Likhith" on 9:16) and the required opening line.
- Watched both the 16:9 and 9:16 cuts, checked each claim in `FACTCHECK.md` against the sources, and approved the final masters.

**AI tools/voices used and what they generated:**
- Claude Code (Anthropic) drafted the beat sheet and narration, wrote the custom scenes in `scenes/`, wrote and ran the evidence code, checked claims against `SOURCES.md`, ran the Brutalist pipeline and gates, and fixed layout defects found in visual QC.
- Narration is an AI voice (Kokoro `am_onyx`, local). **It is not a recording of Likhith.**

**What I rejected or corrected:**
- The first version of the toy let one ball's value leak into the next, so every move read about 1.3 and the bars meant nothing. It was changed so each ball ends its own episode before any scene was built; the settings were not changed, and the draft log is kept (`evidence/run0_draft.log`).
- The 29-of-49 count and the Montezuma's Revenge scores (0 vs 4,367) first came from secondary reprints; I confirmed both in the Nature paper's own text and Extended Data Table 2.
- Hassabis's "few hundred games" is shown as a paraphrase, because coverage gives 500 or 600 and no exact transcript was found.
- The games are drawn sketches, labelled as such; no Atari screenshots or game logos.
- Whisper misheard a few lines ("on" as "I'm", a list running together), so those lines were reworded.

**What remains unverified or failed:**
- The required intro "Hi, I am Likhith…" is spoken by the AI narrator; the AI narration is disclosed on screen (opening beat and outro).
- There is no DeepMind logo in the toolkit's logo library, so the 2013 paper card names DeepMind in text.
- The toy is an 8 × 7 paddle game, not Atari; it shows the mechanism, not DeepMind's results.
- YouTube 4K processing check and the professors' publication decision are pending.

## Reproduce
- **Brutalist version/commit:** nikbearbrown/brutalist.art `a187fab` (Remotion 4.0.535 / React 19).
- **Source commit used for this export:** not committed — `a187fab` plus local changes: `Dqn.tsx`, `dqnData.ts`, `JevExplainer.tsx`, `HaiOutro.tsx` under `runtime/remotion/src/`, each exported component registered in `Root.tsx` twice: under its own name at 1920×1080, and with a `916` suffix at 1080×1920. `type_check.py` is the unmodified toolkit version.
- **Beat sheet and custom scene files:** `beat_sheet.json` (16:9), `vertical/beat_sheet.json` (9:16), `scenes/Dqn.tsx`, `scenes/dqnData.ts`, `scenes/JevExplainer.tsx`, `scenes/HaiOutro.tsx`.
- **Commands** (toolkit root, Python 3.12 venv, MacTeX on PATH; reel at `youtube/brutalist/claude-hai-dqn/`):
  ```bash
  .venv/bin/python -I <reel>/evidence/dqn_toy.py && .venv/bin/python -I <reel>/evidence/make_scene_data.py   # regenerates dqnData.ts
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
- **Landscape** — [Watch `landscape/H-DQNHowOneAILearnedToPlayAtari_LikhithR.mp4`](https://drive.google.com/file/d/1yOZ8sZPgjcXBBNvO1XWgApbbxmNl_N6c/view?usp=sharing) — 3840×2160 — 60.0 s — SHA-256 `f48f7409815e65eaa9a2cd44ae83a9d4c544d10eec9bd977ce46a1e1b55307fc` (final master, `.verified.json` receipt: ready)
- **Vertical** — [Watch `vertical/V-DQNHowOneAILearnedToPlayAtari_LikhithR.mp4`](https://drive.google.com/file/d/1AG-1N8TNCXuhGeBbd6H2wznqEMFrdeN5/view?usp=sharing) — 2160×3840 — 60.0 s — SHA-256 `d92621d876f272795ad6eb66d7d83c65c099b154b855de2b0400ac85ac2b2bd4` (final master, `.verified.json` receipt: ready)
- Sources/large assets Drive link: none
- PM review status: pending
- YouTube 4K processing check: pending upload
- Professors' publication decision: pending

## Folder contents
- `README.md` — this report · `FRICTIONAL.md` — process log · `description.txt` — video description
- `beat_sheet.json` / `vertical/beat_sheet.json` — 16:9 / 9:16 production plans · `SCRIPT.md` — narration
- `SOURCES.md`, `FACTCHECK.md`, `SHOTLIST.md`, `PROMPTS.md`, `CHECKS-REPORT.md`, `BUILD-LOG.md`, `TYPECHECK.md` (+ `vertical/TYPECHECK.md`) — sources, claims, shots, prompts, pre-render checks, build record, type-lock gate
- `BUILD-PROMPT.md` — the build prompt
- `scenes/` — custom Remotion scene code (`JevExplainer.tsx` holds the shared stage helpers; `HaiOutro.tsx` is the outro; `dqnData.ts` is generated from the evidence run)
- `evidence/` — the executed code and its real output shown on screen
