# Look It Up First — Vikhyat R

How AI answers from sources. An explainer for retrieval-augmented generation, built on Lewis et
al. (2020): a model's memory is fixed in training, RAG adds a library it searches first, it answers
from what it finds — and when the library is a year out of date, so are its answers. Describes;
does not advocate.

12 beats · 1:49 · `@HumanitariansAI` · delivered 3840×2160 and 2160×3840.
Narration: Kokoro `am_onyx` (AI voice, disclosed on the outro card).

Source only. The rendered masters are not in this repo.

## This week's contribution

**Question.** Where does an AI get its facts — and what happens when it looks them up instead of
remembering them?

**What I built.** A 12-beat explainer on the RAG paper's own numbers: 21M 100-word Wikipedia
passages; 44.5% exact match on Natural Questions against 36.6% for an 11B memory-only model (RAG
has 626M trainable parameters); people rated it more factual in 42.7% of comparisons vs 7.1%; and
the index swap — 70% and 68% with the matching year's library, 12% and 4% with the wrong one.

**Observed result.** The model follows its library. Swap in the wrong year's Wikipedia and accuracy
on 82 changed world leaders falls from about 70% to 12% and 4%. The answer is only as current and
reliable as what the search finds.

## Human and AI work

**My decisions:** the RAG and chain-of-thought pair for this week; holding the build until my MLB
Analytics agents had finished; Opus for research and script, the voice and register.

**AI tools:** Claude Code (Opus 5.5) for research, `FACTCHECK.md`, the script, the Manim scenes and
the build. Narration is Kokoro TTS, local and free. No generative image or video.

**What I rejected or corrected:** "many AI tools now search before they answer" (no single source);
numbers offered from memory when the PDF wouldn't fetch as text — every figure was re-read from the
paper itself; three narration lines the voice blurred.

## Files

| File | What it is |
|---|---|
| `beat_sheet.json` | 12 beats, narration, timing, component per beat |
| `SCRIPT.md` | Narration, on-screen content, the exact word each visual fires on, and the 9:16 layout |
| `FACTCHECK.md` | A source for every claim, quoted from the paper, plus what was cut |
| `scenes.py` | The Manim scenes, with the word clock (`Clock`) at the top |
| `vertical/beat_sheet.json`, `vertical/scenes.py` | The portrait cut, generated from `scenes.py` |
| `make_vertical.py`, `render_remotion_win.py` | Portrait generator; Windows stand-in for `remotion_scenes.py` (B00) |
| `SHOTLIST.md`, `PROMPTS.md` | Work order and per-beat record (Gate F) |
| `FRICTIONAL.md` | The process log |

Generated from `tools/reels_oct30.py`; scenes are `tools/body_lookitup.py`, assembled by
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
| Native, not upscaled: detail vs a 1080p round trip (min, median) | 4.4×, 4.9× | 4.8×, 5.1× |
| Gate V on the clean master | pass | pass |
| Every cue on its word, every scene its exact length | 36 cues, 0 late | 36 cues, 0 late |
| No beat opens on a blank frame | yes | yes |
| Outro handle | `@HumanitariansAI` | `@HumanitariansAI` |

## Known deviations

1. **The portrait review cut fails Gate V on every frame** — the toolkit's burned-in beat label
   crosses the bottom safe edge at 2160 px. The clean master carries no labels and passes.
2. **~83% of beats are Manim graphics**, over the ~40% advisory cap — deliberate, so all scene code
   stays in this folder and nothing in the toolkit tree is modified.
3. **Remotion via `render_remotion_win.py`** — `remotion_scenes.py` cannot invoke `npx` on Windows.
4. **No burned-in channel caption on the portrait cut** — the handle is on the outro card.
