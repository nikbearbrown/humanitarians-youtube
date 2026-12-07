# BERT: Reading a Sentence in Both Directions

**Fellow:** Likhith R. · **Week:** 2026-11-23 to 2026-11-29 · **Builder:** `ai-explainer` on `claude-hai` · **Voice:** Kokoro `am_onyx` (AI narration)

A 60-second explainer on BERT: why reading a sentence in both directions at once fixed searches that older left-to-right models got wrong, how masked-word training works, and where BERT sits next to GPT today.

## This week's contribution
- **Question:** Why did Google's search suddenly understand the little word "to" in a query?
- **Prediction:** I expected the both-sides guesser in the toy to win by a small margin. It won by 15 points, which mostly shows how much the toy grammar leans on words after the blank.
- **What I built/tried:** 12 beats: Google's visa-search example, one-way reading, Devlin's 2018 BERT, masking 15 % of words and next-sentence prediction (and RoBERTa dropping it), the toy result, BERT's data and size, the 2019 Search launch, BERT vs GPT, and the close. The on-screen comparison comes from `evidence/mlm_toy.py`, a numpy masked-word guesser. Eight custom dual-aspect scenes in `scenes/Bert.tsx`, reading numbers only from `scenes/bertData.ts`.
- **Observed result:** Both cuts render at native 4K (60.0 s). GATE F, L, T (unmodified checker) and V (0 blocker / 0 major) pass on 16:9 and 9:16.
- **Next experiment:** Run the same left-only vs both-sides comparison on real sentences instead of a toy grammar.

## Human and AI work
**My decisions, implementation and verification:**
- Chose the topic and wrote the content brief (the points the beats cover), and set the 12-beat / ~60 s / Kokoro `am_onyx` / native 16:9 + 9:16 constraints.
- Set the branding: @HumanitariansAI channel, "Irreducibly Human" kicker, greetings ("Namaskaram, Likhith" on 16:9, "Hey, Likhith" on 9:16) and the required opening line.
- Watched both the 16:9 and 9:16 cuts, checked each claim in `FACTCHECK.md` against the sources, and approved the final masters.

**AI tools/voices used and what they generated:**
- Claude Code (Anthropic) drafted the beat sheet and narration, wrote the custom scenes in `scenes/`, wrote and ran the evidence code, checked claims against `SOURCES.md`, ran the Brutalist pipeline and gates, and fixed layout defects found in visual QC.
- Narration is an AI voice (Kokoro `am_onyx`, local). **It is not a recording of Likhith.**

**What I rejected or corrected:**
- The first toy run was undertrained (training accuracy 53 % / 60 %) and got the on-screen examples wrong. The second run's step size and length were chosen on training accuracy only; the test set was never used to choose them. Both runs are kept in `evidence/`.
- The 76 % vs 61 % gap depends on the toy grammar, which has blanks only the right side can solve. The video calls it our toy, not a BERT result.
- "BERT" sounds like "Burt" to Whisper (same sound); two lines were reworded so they start clearly.
- The search result card paraphrases Google's example instead of copying its screenshot.
- At the master stage the type check read wide terracotta bars as accent text; they now use the darker accent colour.

**What remains unverified or failed:**
- The required intro "Hi, I am Likhith…" is spoken by the AI narrator; the AI narration is disclosed on screen (opening beat and outro).
- "For years" is my wording; Google's post only says "previously", so no date is shown for the old behaviour.
- "Chatbots grew from it" is a lineage simplification, not a claim from a single paper.
- YouTube 4K processing check and the professors' publication decision are pending.

## Reproduce
- **Brutalist version/commit:** nikbearbrown/brutalist.art `a187fab` (Remotion 4.0.535 / React 19).
- **Source commit used for this export:** not committed — `a187fab` plus local changes: `Bert.tsx`, `bertData.ts`, `JevExplainer.tsx`, `HaiOutro.tsx` under `runtime/remotion/src/`, each exported component registered in `Root.tsx` twice: under its own name at 1920×1080, and with a `916` suffix at 1080×1920. `type_check.py` is the unmodified toolkit version.
- **Beat sheet and custom scene files:** `beat_sheet.json` (16:9), `vertical/beat_sheet.json` (9:16), `scenes/Bert.tsx`, `scenes/bertData.ts`, `scenes/JevExplainer.tsx`, `scenes/HaiOutro.tsx`.
- **Commands** (toolkit root, Python 3.12 venv, MacTeX on PATH; reel at `youtube/brutalist/claude-hai-bert/`):
  ```bash
  .venv/bin/python -I <reel>/evidence/mlm_toy.py && .venv/bin/python -I <reel>/evidence/make_scene_data.py   # regenerates bertData.ts
  python3 runtime/scripts/generate_audio_kokoro.py <reel> --speed 1.25   # speeds used: 1.25 (all beats)
  python3 runtime/scripts/remotion_scenes.py <reel>
  ./art run <reel>                                              # 16:9 review
  ./art vertical <reel>                                         # then restore vertical/beat_sheet.json from this folder
  python3 runtime/scripts/remotion_scenes.py <reel>/vertical
  ./art final <reel>                                            # 16:9 master (GATE T first)
  ./art final <reel>/vertical --height 3840                     # 9:16 master
  ```
- **Input/source links:** [SOURCES.md](SOURCES.md) · executable evidence in [`evidence/`](evidence/)
- **Approvals and checks:** [FACTCHECK.md](FACTCHECK.md) (signed off by Likhith), [TYPECHECK.md](TYPECHECK.md) and [vertical/TYPECHECK.md](vertical/TYPECHECK.md) (GATE T PASS), [BUILD-LOG.md](BUILD-LOG.md).

## Watch and review
- **Landscape** — [Watch `landscape/H-BERTReadingASentenceInBothDirections_LikhithR.mp4`](https://drive.google.com/file/d/1ZfWNmk5bcmZqn9l5XE52iQB8-2W2uwt9/view?usp=sharing) — 3840×2160 — 60.0 s — SHA-256 `e2bf9a930bdb186ed6052c926040a590d6b126eab0bd9ade75d43a392e6190f6` (final master, `.verified.json` receipt: ready)
- **Vertical** — [Watch `vertical/V-BERTReadingASentenceInBothDirections_LikhithR.mp4`](https://drive.google.com/file/d/1n9F4EuTEQi-z9LTx6ll0R_GCLi83qG2z/view?usp=sharing) — 2160×3840 — 60.0 s — SHA-256 `3d55e047499017ef9da90d564fc1f5fc6860aa056f1ec21a6f132ed34290e99f` (final master, `.verified.json` receipt: ready)
- Sources/large assets Drive link: none
- PM review status: pending
- YouTube 4K processing check: pending upload
- Professors' publication decision: pending

## Folder contents
- `README.md` — this report · `FRICTIONAL.md` — process log · `description.txt` — video description
- `beat_sheet.json` / `vertical/beat_sheet.json` — 16:9 / 9:16 production plans · `SCRIPT.md` — narration
- `SOURCES.md`, `FACTCHECK.md`, `SHOTLIST.md`, `PROMPTS.md`, `BUILD-LOG.md`, `TYPECHECK.md` (+ `vertical/TYPECHECK.md`) — sources, claims, shots, prompts, build record, type-lock gate
- `BUILD-PROMPT.md` — the build prompt
- `scenes/` — custom Remotion scene code (`JevExplainer.tsx` holds the shared stage helpers; `HaiOutro.tsx` is the outro; `bertData.ts` is generated from the evidence run)
- `evidence/` — the executed code and its real output shown on screen
