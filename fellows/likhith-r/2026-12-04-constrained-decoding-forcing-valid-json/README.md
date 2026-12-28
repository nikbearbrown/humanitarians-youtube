# Constrained Decoding: Forcing Valid JSON

**Fellow:** Likhith R. · **Week:** 2026-11-30 to 2026-12-06 · **Builder:** `ai-explainer` on `claude-hai` · **Voice:** Kokoro `am_onyx` (AI narration)

A 60-second explainer on constrained decoding: how a language model is forced to produce valid JSON by turning the schema into a finite-state machine and masking every token that would break it, why that is fast, and why valid still doesn't mean correct.

## This week's contribution
- **Question:** How can a model that writes one random token at a time be guaranteed to produce JSON my code can parse?
- **Prediction:** I expected the fix to be better prompting or a retry loop. It is a mask on the token probabilities at every step, so invalid output becomes impossible, not just unlikely.
- **What I built/tried:** 12 beats: the parse crash, next-token sampling, schema → grammar → finite-state machine, one masked step, Willard and Louf's precomputed token index, the toy result next to OpenAI's Structured Outputs and llama.cpp grammars, the catch (valid isn't correct, and the format-vs-reasoning debate), and the close. Every toy number comes from `evidence/cd_toy.py`, a numpy toy model with a 30-token vocabulary and a hand-written 27-state FSM, run 1,000 times free and 1,000 times masked. Eight custom dual-aspect scenes in `scenes/Cd.tsx`, reading numbers only from `scenes/cdData.ts`.
- **Observed result:** Both cuts render at native 4K (60.0 s). GATE F, L, T (unmodified checker) and V (0 blocker / 0 major) pass on 16:9 and 9:16.
- **Next experiment:** Extend the toy to a nested schema, where a plain finite-state machine is no longer enough and a pushdown (context-free) grammar is needed.

## Human and AI work
**My decisions, implementation and verification:**
- Chose the topic and wrote the content brief (the points the beats cover), and set the 12-beat / ~60 s / Kokoro `am_onyx` / native 16:9 + 9:16 constraints.
- Set the branding: @HumanitariansAI channel, "Irreducibly Human" kicker, greetings ("Namaskaram, Likhith" on 16:9, "Hey, Likhith" on 9:16) and the required opening line.
- Watched both the 16:9 and 9:16 cuts, checked each claim in `FACTCHECK.md` against the sources, and approved the final masters.

**AI tools/voices used and what they generated:**
- Claude Code (Anthropic) drafted the beat sheet and narration, wrote the custom scenes in `scenes/`, wrote and ran the evidence code, checked claims against `SOURCES.md`, ran the Brutalist pipeline and gates, and fixed layout defects found in visual QC.
- Narration is an AI voice (Kokoro `am_onyx`, local). **It is not a recording of Likhith.**

**What I rejected or corrected:**
- The first toy run made the model so weak that only 0.5% of free outputs parsed, nothing like "a strong model that sometimes breaks". Its strength setting was raised once and then frozen. That's a choice made after seeing a result, so the fact-check discloses it and keeps the draft log (`evidence/run0_draft.log`); the 100% masked rate holds at any setting.
- The brief asked for a step where only "a quote or a closing brace" is legal; in the real run the two legal tokens are `"` and `"}`, and the screen shows those.
- "Let Me Speak Freely?" is framed as one study, not a consensus, because its result is disputed (.txt's response is cited too).
- OpenAI's 100% vs under 40% is shown with the exact model ids, as OpenAI's own reported eval.
- Whisper misheard several openers ("Our toy" as "Atari", "Valid" as "Ballad"), so those lines were reworded.

**What remains unverified or failed:**
- The required intro "Hi, I am Likhith…" is spoken by the AI narrator; the AI narration is disclosed on screen (opening beat and outro).
- The 27.2% free-sampling rate is a property of the toy, not a measurement of any real model.
- Our 2-field schema is regular, so a plain FSM is exact; nested JSON needs a context-free grammar, which the fact-check notes but the video doesn't show.
- YouTube 4K processing check and the professors' publication decision are pending.

## Reproduce
- **Brutalist version/commit:** nikbearbrown/brutalist.art `a187fab` (Remotion 4.0.535 / React 19).
- **Source commit used for this export:** not committed — `a187fab` plus local changes: `Cd.tsx`, `cdData.ts`, `JevExplainer.tsx`, `HaiOutro.tsx` under `runtime/remotion/src/`, each exported component registered in `Root.tsx` twice: under its own name at 1920×1080, and with a `916` suffix at 1080×1920. `type_check.py` is the unmodified toolkit version.
- **Beat sheet and custom scene files:** `beat_sheet.json` (16:9), `vertical/beat_sheet.json` (9:16), `scenes/Cd.tsx`, `scenes/cdData.ts`, `scenes/JevExplainer.tsx`, `scenes/HaiOutro.tsx`.
- **Commands** (toolkit root, Python 3.12 venv, MacTeX on PATH; reel at `youtube/brutalist/claude-hai-constrained-decoding/`):
  ```bash
  .venv/bin/python -I <reel>/evidence/cd_toy.py && .venv/bin/python -I <reel>/evidence/make_scene_data.py   # regenerates cdData.ts
  python3 runtime/scripts/generate_audio_kokoro.py <reel> --speed <s>   # speeds used: 1.25, with B03, B06, B07 and B08 at 1.3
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
- **Landscape** — [Watch `landscape/ConstrainedDecodingForcingValidJSON_LikhithR.mp4`](https://drive.google.com/file/d/1uc6VPLn0YszZE7YqSPWHSrMPQUaH844I/view?usp=sharing) — 3840×2160 — 60.0 s — SHA-256 `119b6f58464a24b59f1559e1e63231e7e13da99b8427bf2494dedacf5fc2ec95` (final master, `.verified.json` receipt: ready)
- **Vertical** — [Watch `vertical/ConstrainedDecodingForcingValidJSON_LikhithR.mp4`](https://drive.google.com/file/d/1yoGdaBDkH2N0tYaBmHCbudRKeGSB6rnP/view?usp=sharing) — 2160×3840 — 60.0 s — SHA-256 `3abbb22861b1433fbbd2def1d426d339f763676e0ff28f01e2276041a76f67c6` (final master, `.verified.json` receipt: ready)
- Sources/large assets Drive link: none
- PM review status: pending
- YouTube 4K processing check: pending upload
- Professors' publication decision: pending

## Folder contents
- `README.md` — this report · `FRICTIONAL.md` — process log · `description.txt` — video description
- `beat_sheet.json` / `vertical/beat_sheet.json` — 16:9 / 9:16 production plans · `SCRIPT.md` — narration
- `SOURCES.md`, `FACTCHECK.md`, `SHOTLIST.md`, `PROMPTS.md`, `CHECKS-REPORT.md`, `BUILD-LOG.md`, `TYPECHECK.md` (+ `vertical/TYPECHECK.md`) — sources, claims, shots, prompts, pre-render checks, build record, type-lock gate
- `BUILD-PROMPT.md` — the build prompt
- `scenes/` — custom Remotion scene code (`JevExplainer.tsx` holds the shared stage helpers; `HaiOutro.tsx` is the outro; `cdData.ts` is generated from the evidence run)
- `evidence/` — the executed code and its real output shown on screen
