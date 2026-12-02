# Think Step by Step — Vikhyat R

Why showing the work helps AI. An explainer for chain-of-thought prompting, built on Wei et al.
(2022) and Kojima et al. (2022): writing out steps before the answer raised math accuracy sharply
in large models, made small ones worse, and — as the authors say — doesn't prove the model is
reasoning. Describes; does not advocate.

12 beats · 1:46 · `@HumanitariansAI` · delivered 3840×2160 and 2160×3840.
Narration: Kokoro `am_onyx` (AI voice, disclosed on the outro card).

Source only. The rendered masters are not in this repo.

## This week's contribution

**Question.** Why does asking an AI to "think step by step" make it better at math — and when
doesn't it?

**What I built.** A 12-beat explainer on the papers' own numbers. The cafeteria problem from Wei et
al.'s Figure 1 (answer only: 27; with steps: 9). GSM8K for PaLM 540B: 17.9% → 56.9%, past the
previous best of 55%. The same method by model size: 8B 4.9 → 4.1, 62B 9.6 → 29.9, 540B
17.9 → 56.9. Kojima et al.'s five words with text-davinci-002: MultiArith 17.7 → 78.7%, GSM8K
10.4 → 40.7%. And their wording test: "Let's think about this logically" 74.5%, "Abrakadabra!" 15.5%.

**Observed result.** Steps help large models a lot on multi-step math, and hurt most models under
about 10B parameters. Wording matters, and unrelated phrases do nothing. The reel closes on the
authors' own caveats: steps aren't proof of reasoning, and can be wrong when the answer is right.

## Human and AI work

**My decisions:** the RAG and chain-of-thought pair for this week; holding the build until my MLB
Analytics agents had finished; Opus for research and script, the voice and register.

**AI tools:** Claude Code (Opus 5.5) for research, `FACTCHECK.md`, the script, the Manim scenes and
the build. Narration is Kokoro TTS, local and free. No generative image or video.

**What I rejected or corrected:** claims about newer "reasoning" models (not in these sources);
comparing one paper's number with the other's (different models); a worked example that rendered
"6. 5 + 6" as "6.5 + 6".

## Files

| File | What it is |
|---|---|
| `beat_sheet.json` | 12 beats, narration, timing, component per beat |
| `SCRIPT.md` | Narration, on-screen content, the exact word each visual fires on, and the 9:16 layout |
| `FACTCHECK.md` | A source for every claim, quoted from the two papers, plus what was cut |
| `scenes.py` | The Manim scenes, with the word clock (`Clock`) at the top |
| `vertical/beat_sheet.json`, `vertical/scenes.py` | The portrait cut, generated from `scenes.py` |
| `make_vertical.py`, `render_remotion_win.py` | Portrait generator; Windows stand-in for `remotion_scenes.py` (B00) |
| `SHOTLIST.md`, `PROMPTS.md` | Work order and per-beat record (Gate F) |
| `FRICTIONAL.md` | The process log |

Generated from `tools/reels_oct30.py`; scenes are `tools/body_stepbystep.py`, assembled by
`tools/assemble_scenes.py`.

## Reproduce

Same steps as `hai-word-clock` — see its README, including `--height 3840` on both portrait
steps and running builds one at a time (`tools/pipeline_seq.sh`, with `tools/stay_awake.ps1`).
Pass every reel to `pipeline_seq.sh` with a suffix (`<reel>:land`, `<reel>/vertical:portrait`).

**Gates:** F, L, SHAPE, A, W, B and V at default strictness. `ART_QC` and `ART_STRICT` were
never lowered. Every scene passed `tools/precheck.sh` in both ratios before any 4K render.

## Verification performed

| Check | 16:9 | 9:16 |
|---|---|---|
| Probed dimensions (the file, not the flag) | 3840×2160 | 2160×3840 |
| Native, not upscaled: detail vs a 1080p round trip (min, median) | 4.5×, 4.8× | 4.3×, 5.1× |
| Gate V on the clean master | pass | pass |
| Every cue on its word, every scene its exact length | 40 cues, 0 late | 40 cues, 0 late |
| No beat opens on a blank frame | yes | yes |
| Outro handle | `@HumanitariansAI` | `@HumanitariansAI` |

## Known deviations

1. **The portrait review cut fails Gate V on every frame** — the toolkit's burned-in beat label
   crosses the bottom safe edge at 2160 px. The clean master carries no labels and passes.
2. **~83% of beats are Manim graphics**, over the ~40% advisory cap — deliberate, so all scene code
   stays in this folder and nothing in the toolkit tree is modified.
3. **Remotion via `render_remotion_win.py`** — `remotion_scenes.py` cannot invoke `npx` on Windows.
4. **No burned-in channel caption on the portrait cut** — the handle is on the outro card.
