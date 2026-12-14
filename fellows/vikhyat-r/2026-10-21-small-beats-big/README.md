# Small Beats Big — Vikhyat R

How people taught AI to be helpful. An explainer for reinforcement learning from human
feedback, built on Ouyang et al. (2022): the three steps (show, rank, practise), why a 1.3B
model was preferred over the 175B GPT-3, what the extra training cost, and what it still gets
wrong. Describes; does not advocate.

12 beats · 1:38 · `@HumanitariansAI` · delivered 3840×2160 and 2160×3840.
Narration: Kokoro `am_onyx` (AI voice, disclosed on the outro card).

Source only. The rendered masters are not in this repo.

## This week's contribution

**Question.** How did chatbots go from fluent text predictors to assistants that follow
instructions — and was it size, or something else?

**What I built.** A 12-beat explainer on the InstructGPT paper's own numbers: about 40
contractors, 33k ranked prompts, 1.3B preferred over 175B, 85 ± 3% at full size, 21% vs 41%
made-up content on closed-domain tasks, and 60 vs 3,640 petaflop/s-days of compute. Both size
comparisons are drawn to scale.

**Observed result.** A model with 100× fewer parameters, trained on people's demonstrations and
rankings, was preferred over GPT-3 — and the feedback training used about 1.6% of the compute
GPT-3's pretraining did. The paper's own limits close the reel.

## Human and AI work

**My decisions:** letting Claude pick this pair when I had no preference; showing sizes and
compute to scale; ending on the authors' listed limitations; the voice and register.

**AI tools:** Claude Code (Opus 5) for research, `FACTCHECK.md`, the script and the Manim
scenes. Narration is Kokoro TTS, local and free. No generative image or video.

**What I rejected or corrected:** "this is how ChatGPT was made" (source not fetchable); one line
where "trained" was heard as "train".

## Files

| File | What it is |
|---|---|
| `beat_sheet.json` | 12 beats, narration, timing, component per beat |
| `SCRIPT.md` | Narration, on-screen content, the exact word each visual fires on, and the 9:16 layout |
| `FACTCHECK.md` | A source for every claim, plus what was cut |
| `scenes.py` | The Manim scenes, with the word clock (`Clock`) at the top |
| `vertical/beat_sheet.json`, `vertical/scenes.py` | The portrait cut, generated from `scenes.py` |
| `make_vertical.py`, `render_remotion_win.py` | Portrait generator; Windows stand-in for `remotion_scenes.py` (B00) |
| `SHOTLIST.md`, `PROMPTS.md` | Work order and per-beat record (Gate F) |
| `FRICTIONAL.md` | The process log |

Generated from `tools/reels_oct21.py`; scenes are `tools/body_smallbig.py`, assembled by
`tools/assemble_scenes.py`.

## Reproduce

Same steps as `hai-word-clock` — see its README, including `--height 3840` on both portrait
steps and running builds one at a time (`tools/pipeline_seq.sh`, with `tools/stay_awake.ps1`).

**Gates:** F, L, SHAPE, A, W, B and V at default strictness. `ART_QC` and `ART_STRICT` were
never lowered. Every scene passed `tools/precheck.sh` in both ratios before any 4K render.

## Verification performed

| Check | 16:9 | 9:16 |
|---|---|---|
| Probed dimensions (the file, not the flag) | 3840×2160 | 2160×3840 |
| Native, not upscaled: detail vs a 1080p round trip (min, median) | 4.8×, 5.0× | 4.8×, 5.1× |
| Gate V on the clean master | pass | pass |
| Every cue on its word, every scene its exact length | 35 cues, 0 late | 35 cues, 0 late |
| No narrated beat opens on a blank frame | yes (B11, the silent end card, is fading in at 0.35 s) | yes (same) |
| Outro handle | `@HumanitariansAI` | `@HumanitariansAI` |

## Known deviations

1. **The portrait review cut fails Gate V on every frame** — the toolkit's per-beat label is wider
   than `BURN_IN_EXCLUDE` at 2160 px. The clean master carries no labels and passes.
2. **~83% of beats are Manim graphics**, over the ~40% advisory cap — deliberate, so all scene code
   stays in this folder and nothing in the toolkit tree is modified.
3. **Remotion via `render_remotion_win.py`** — `remotion_scenes.py` cannot invoke `npx` on Windows.
4. **No burned-in channel caption on the portrait cut** — the handle is on the outro card.
