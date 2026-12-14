# Strawberry Has Three R's — Vikhyat R

Why AI reads tokens, not letters. An explainer that starts from the famous strawberry
letter-count failure and shows what a model actually receives: pieces called tokens, as
numbers — and what follows for spelling, numbers and languages, plus a simple workaround.
Describes; does not advocate.

12 beats · 1:55 · `@HumanitariansAI` · delivered 3840×2160 and 2160×3840.
Narration: Kokoro `am_onyx` (AI voice, disclosed on the outro card).

Source only. The rendered masters are not in this repo.

## This week's contribution

**Question.** Why do models fumble something as simple as counting letters — and can the
answer be shown with the real tokenizer instead of made-up examples?

**What I built.** A 12-beat explainer where every token and ID on screen is output from
OpenAI's own tokenizers (`tiktoken`, o200k_base for GPT-4o and cl100k_base for GPT-4), run on
this machine. Mechanism: Sennrich et al. 2016 (byte pair encoding). Numbers: Singh & Strouse
2024. Languages: Petrov et al., NeurIPS 2023, plus my own measurement.

**Observed result.** In the question "How many r's are in strawberry?", the word " strawberry"
is a single token — ID 101830 — so the letters are never in the input. Spelled out with spaces it
becomes ten tokens, three of them r. The same short question costs 8 / 28 / 53 tokens in English /
Hindi / Telugu with GPT-4's tokenizer, and 8 / 9 / 11 with GPT-4o's.

## Human and AI work

**My decisions:** the topic; that every token on screen must be measured, not illustrated;
keeping the finding that the newer tokenizer narrows the language gap; calling the workaround
"not a guarantee"; the voice and register.

**AI tools:** Claude Code (Opus 5) for research, the tokenizer runs, `FACTCHECK.md`, the script
and the Manim scenes. Narration is Kokoro TTS, local and free. No generative image or video.

**What I rejected or corrected:** claims about which current models still fail (one unreviewed
blog); the "1 token ≈ 4 characters" rule of thumb (source not fetchable, and not needed).

## Files

| File | What it is |
|---|---|
| `beat_sheet.json` | 12 beats, narration, timing, component per beat |
| `SCRIPT.md` | Narration, on-screen content, the exact word each visual fires on, and the 9:16 layout |
| `FACTCHECK.md` | A source or a reproducible measurement for every claim, plus what was cut |
| `scenes.py` | The Manim scenes, with the word clock (`Clock`) at the top |
| `vertical/beat_sheet.json`, `vertical/scenes.py` | The portrait cut, generated from `scenes.py` |
| `make_vertical.py` | Generates `vertical/scenes.py` from `scenes.py` |
| `render_remotion_win.py` | Windows stand-in for `remotion_scenes.py` (B00) |
| `SHOTLIST.md`, `PROMPTS.md` | Work order and per-beat record (Gate F) |
| `FRICTIONAL.md` | The process log |

Generated from `tools/reels_oct13.py`; the scenes are `tools/body_strawberry.py` assembled by
`tools/assemble_scenes.py`.

## Reproduce

Same steps as `hai-word-clock` — see its README, including `--height 3840` on both portrait
steps and running builds one at a time (`tools/pipeline_seq.sh`). The tokenizer figures are
reproducible with the snippet at the top of `FACTCHECK.md`.

**Gates:** F, L, SHAPE, A, W, B and V at default strictness. `ART_QC` and `ART_STRICT` were
never lowered. Every scene passed `tools/precheck.sh` in both ratios before any 4K render.

## Verification performed

| Check | 16:9 | 9:16 |
|---|---|---|
| Probed dimensions (the file, not the flag) | 3840×2160 | 2160×3840 |
| Native, not upscaled: detail vs a 1080p round trip of the same frame | 4.8×–5.4× | 4.9×–5.2× |
| Gate V on the clean master | pass (0 blockers, 0 majors) | pass (0 blockers, 0 majors) |
| Every cue on its word, every scene its exact length | 38 cues, 0 late | 38 cues, 0 late |
| No beat opens on a blank frame | yes | yes |
| Outro handle | `@HumanitariansAI` | `@HumanitariansAI` |

## Known deviations

1. **The portrait review cut fails Gate V on every frame** — the toolkit's per-beat label is
   wider than `BURN_IN_EXCLUDE` at 2160 px. The clean master carries no labels and passes.
2. **The 9:16 opener's title is "Tokens, Not Letters"**, not the full title: the Composer opener
   does not wrap, and "Strawberry Has Three R's" crossed the right safe edge at 2160 px (Gate V
   blocked the first master). The portrait outro card carries the full title on two lines.
3. **~83% of beats are Manim graphics**, over the ~40% advisory cap — deliberate, so all scene
   code stays in this folder and nothing in the toolkit tree is modified.
4. **Remotion via `render_remotion_win.py`** — `remotion_scenes.py` cannot invoke `npx` on Windows.
5. **No burned-in channel caption on the portrait cut** — the handle is on the outro card.
