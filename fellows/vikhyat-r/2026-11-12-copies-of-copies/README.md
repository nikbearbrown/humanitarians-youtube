# Copies of Copies — Vikhyat R

When AI learns from AI. An explainer for model collapse, built on Shumailov et al. (Nature, 2024):
when each model is trained on the previous one's output, the rare cases vanish first and the output
then narrows into something with little resemblance to the original — shown on a small language
model over nine generations, and explained by three errors that compound. Describes; does not
advocate.

12 beats · TBD · `@HumanitariansAI` · delivered 3840×2160 and 2160×3840.
Narration: Kokoro `am_onyx` (AI voice, disclosed on the outro card).

Source only. The rendered masters are not in this repo.

## This week's contribution

**Question.** What happens when AI models are trained on text that other AI models wrote?

**What I built.** A 12-beat explainer that follows the paper's own definitions and experiment: a
chain of models, each trained on the last one's output; "early model collapse", where the tails of
the distribution go first (rare cases the authors note "are often relevant to marginalized groups");
"late model collapse", with "substantially reduced variance"; a Meta OPT-125m model fine-tuned for
nine generations, whose perplexity on real text was 20 to 28 points worse than the first model's 34
when trained only on generated text; and the paper's own example, where a passage about parish
church towers turns, by generation nine, into a list of coloured-tailed jackrabbits. It closes on
the authors' three compounding errors and their point that genuine human data, and knowing where
text came from, will grow in value.

**Observed result.** Keeping a tenth of the original human data in every round left only a minor
drop; both setups still got worse. A copy of a copy loses the rare details first.

## Human and AI work

**My decisions:** choosing model collapse and data-center power from the topic list; the voice and register.

**AI tools:** Claude Code (Opus 5.5) for research, `FACTCHECK.md`, the script, the Manim scenes and
the build. Narration is Kokoro TTS, local and free. No generative image or video.

**What I rejected or corrected:** "AI already writes most of the internet" — the paper frames it as
a possibility and measures no share; any claim about today's large models — the experiment is
OPT-125m, fine-tuned.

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

Generated from `tools/reels_nov10.py`.

## Reproduce

Same steps as `hai-word-clock` — see its README, including `--height 3840` on both portrait
steps and running builds one at a time (`tools/pipeline_seq.sh`, with `tools/stay_awake.ps1`).
Pass every reel to `pipeline_seq.sh` with a suffix (`<reel>:land`, `<reel>/vertical:portrait`).

**Gates:** F, L, SHAPE, A, W, B and V at default strictness. `ART_QC` and `ART_STRICT` were
never lowered.

## Verification performed

| Check | 16:9 | 9:16 |
|---|---|---|
| Probed dimensions (the file, not the flag) | 3840×2160 | 2160×3840 |
| Native, not upscaled: detail vs a 1080p round trip (min, median) | 4.6×, 5.0× | 4.7×, 5.0× |
| Gate V on the clean master | pass (the master is only written if it passes) | pass (same) |
| Every cue on its word, every scene its exact length | 35 cues, 0 late | 35 cues, 0 late |
| No narrated beat opens on a blank frame | yes (least ink 0.35 s in: 0.11%) | yes (least ink 0.35 s in: 0.18%) |
| Outro handle | `@HumanitariansAI` | `@HumanitariansAI` |

## Known deviations

1. **The 9:16 opener keeps the full title** ("Copies of Copies" is short enough for 2160 px); the
   outro card shows it on two lines.
2. **The portrait review cut fails Gate V on every frame** — the toolkit's burned-in beat label crosses
   the bottom safe edge at 2160 px. The clean master carries no labels and passes.
3. **~83% of beats are Manim graphics**, over the ~40% advisory cap — deliberate, so all scene code
   stays in this folder and nothing in the toolkit tree is modified.
4. **Remotion via `render_remotion_win.py`** — `remotion_scenes.py` cannot invoke `npx` on Windows.
5. **No burned-in channel caption on the portrait cut** — the handle is on the outro card.
6. **The distribution curves in B02–B04 are illustrative**, not data (the source line on each says so).
