# Ask Twice, Get Two Answers — Vikhyat R

Why AI answers change. A workflow explainer for sampling: a model scores every next word, turns
the scores into chances, and picks at random by those chances; temperature and nucleus sampling
set how steady or varied the answers are. Describes; does not advocate.

12 beats · 1:33 · `@HumanitariansAI` · delivered 3840×2160 and 2160×3840.
Narration: Kokoro `am_onyx` (AI voice, disclosed on the outro card).

Source only. The rendered masters are not in this repo.

## This week's contribution

**Question.** Why does the same question get two different answers — and is that a bug?

**What I built.** A 12-beat explainer on one worked example ("the sky is …"), labelled as an
example and computed exactly with the softmax-with-temperature formula (Hinton et al., 2015):
64 / 16 / 11 / 6 / 3% at T = 1, 99% for "blue" at T = 0.3, 41% at T = 2. Holtzman et al. (2019)
supply why always taking the top word fails ("bland and strangely repetitive") and nucleus sampling.

**Observed result.** Different answers are sampling by design. Temperature only rescales the
same scores; at 90% nucleus sampling, three words of five stay in play.

## Human and AI work

**My decisions:** letting Claude pick this pair; using a labelled, exactly computed example
rather than downloading a model; the voice and register.

**AI tools:** Claude Code (Opus 5) for research, `FACTCHECK.md`, the script and the Manim
scenes. Narration is Kokoro TTS, local and free. No generative image or video.

**What I rejected or corrected:** "temperature 0 is fully deterministic" (not reliably true); a
spinner whose needle was invisible, then pointed at the wrong slices.

## Files

| File | What it is |
|---|---|
| `beat_sheet.json` | 12 beats, narration, timing, component per beat |
| `SCRIPT.md` | Narration, on-screen content, the exact word each visual fires on, and the 9:16 layout |
| `FACTCHECK.md` | A source or reproducible calculation for every claim, plus what was cut |
| `scenes.py` | The Manim scenes, with the word clock (`Clock`) at the top |
| `vertical/beat_sheet.json`, `vertical/scenes.py` | The portrait cut, generated from `scenes.py` |
| `make_vertical.py`, `render_remotion_win.py` | Portrait generator; Windows stand-in for `remotion_scenes.py` (B00) |
| `SHOTLIST.md`, `PROMPTS.md` | Work order and per-beat record (Gate F) |
| `FRICTIONAL.md` | The process log |

Generated from `tools/reels_oct21.py`; scenes are `tools/body_asktwice.py`, assembled by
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
| Native, not upscaled: detail vs a 1080p round trip (min, median) | 4.6×, 5.1× | 4.8×, 5.1× |
| Gate V on the clean master | pass | pass |
| Every cue on its word, every scene its exact length | 33 cues, 0 late | 33 cues, 0 late |
| No beat opens on a blank frame | yes | yes |
| Outro handle | `@HumanitariansAI` | `@HumanitariansAI` |

## Known deviations

1. **The 9:16 opener's title is "Ask Twice"** — the Composer opener doesn't wrap, and the full title
   would cross the right safe edge at 2160 px. The outro card has the full title on two lines.
2. **The portrait review cut fails Gate V on every frame** — the toolkit's per-beat label is wider
   than `BURN_IN_EXCLUDE` at 2160 px. The clean master carries no labels and passes.
3. **~83% of beats are Manim graphics**, over the ~40% advisory cap — deliberate, so all scene code
   stays in this folder and nothing in the toolkit tree is modified.
4. **Remotion via `render_remotion_win.py`** — `remotion_scenes.py` cannot invoke `npx` on Windows.
5. **No burned-in channel caption on the portrait cut** — the handle is on the outro card.
