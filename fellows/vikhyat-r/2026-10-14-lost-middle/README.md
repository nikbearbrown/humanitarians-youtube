# The Middle Gets Lost — Vikhyat R

Why AI misses what's in the middle of a long prompt. An explainer built on the
"Lost in the Middle" study: one answer hidden among twenty documents, moved from first to
last, and how accuracy sags when it sits in the middle — then why it matters and what helps.
Describes; does not advocate.

12 beats · 1:50 · `@HumanitariansAI` · delivered 3840×2160 and 2160×3840.
Narration: Kokoro `am_onyx` (AI voice, disclosed on the outro card).

Source only. The rendered masters are not in this repo.

## This week's contribution

**Question.** Does it matter *where* you put the important part of a long prompt — and can
that be shown with real data rather than a sketch?

**What I built.** A 12-beat explainer whose charts are the paper's own numbers: Liu et al.
(arXiv 2307.03172, TACL), Table 6 for accuracy by position, Table 1 for the no-documents
baseline, §4.2 for the fix that helped. The human parallel (the serial position effect) is the
one the authors themselves draw.

**Observed result.** GPT-3.5-Turbo answered correctly 75.8% of the time with the answer first,
53.8% with it in the middle — below the 56.1% it scored with no documents at all. Four models
dip the same way, and their long-input versions do no better.

## Human and AI work

**My decisions:** the topic; using only the paper's table values on screen; keeping the
"worse than no documents" beat; ending on practical advice with a caveat that the study tested
2023 models; the voice and register.

**AI tools:** Claude Code (Opus 5) for research, `FACTCHECK.md`, the script and the Manim
scenes. Narration is Kokoro TTS, local and free. No generative image or video.

**What I rejected or corrected:** any claim about how newer models do (no primary source in
the same setting); an invented percentage for the lookup task (the paper says "near-perfect",
so the reel does too).

## Files

| File | What it is |
|---|---|
| `beat_sheet.json` | 12 beats, narration, timing, component per beat |
| `SCRIPT.md` | Narration, on-screen content, the exact word each visual fires on, and the 9:16 layout |
| `FACTCHECK.md` | A source (table and section) for every claim, plus what was cut |
| `scenes.py` | The Manim scenes, with the word clock (`Clock`) at the top |
| `vertical/beat_sheet.json`, `vertical/scenes.py` | The portrait cut, generated from `scenes.py` |
| `make_vertical.py` | Generates `vertical/scenes.py` from `scenes.py` |
| `render_remotion_win.py` | Windows stand-in for `remotion_scenes.py` (B00) |
| `SHOTLIST.md`, `PROMPTS.md` | Work order and per-beat record (Gate F) |
| `FRICTIONAL.md` | The process log |

The script, beat sheet and per-beat records are generated from one source,
`tools/reels_oct13.py`; the scenes are `tools/body_lostmiddle.py` assembled by
`tools/assemble_scenes.py`.

## Reproduce

Same steps as `hai-word-clock` — see its README, including `--height 3840` on both portrait
steps and running builds one at a time (`tools/pipeline_seq.sh`).

**Gates:** F, L, SHAPE, A, W, B and V at default strictness. `ART_QC` and `ART_STRICT` were
never lowered. Every scene passed `tools/precheck.sh` in both ratios before any 4K render.

## Verification performed

| Check | 16:9 | 9:16 |
|---|---|---|
| Probed dimensions (the file, not the flag) | 3840×2160 | 2160×3840 |
| Native, not upscaled: detail vs a 1080p round trip of the same frame | 4.5×–5.2× | 4.7×–5.3× |
| Gate V on the clean master | pass (0 blockers, 0 majors) | pass (0 blockers, 0 majors) |
| Every cue on its word, every scene its exact length | 43 cues, 0 late | 43 cues, 0 late |
| No beat opens on a blank frame | yes | yes |
| Outro handle | `@HumanitariansAI` | `@HumanitariansAI` |

## Known deviations

1. **The portrait review cut fails Gate V on every frame** — the toolkit's per-beat label is
   wider than `BURN_IN_EXCLUDE` at 2160 px. The clean master carries no labels and passes.
2. **~83% of beats are Manim graphics**, over the ~40% advisory cap — deliberate, so all scene
   code stays in this folder and nothing in the toolkit tree is modified.
3. **Remotion via `render_remotion_win.py`** — `remotion_scenes.py` cannot invoke `npx` on Windows.
4. **No burned-in channel caption on the portrait cut** — the handle is on the outro card.
