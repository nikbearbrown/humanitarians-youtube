# Why AI Guesses — Vikhyat R

How scoring teaches models to bluff. An explainer built on Kalai et al. (2025), *Why
Language Models Hallucinate*: tests that give no credit for "I don't know" reward a confident
guess, what that looks like on a real quiz, where else it starts, and the scoring fix the
authors propose. Describes; does not advocate.

12 beats · 1:48 · `@HumanitariansAI` · delivered 3840×2160 and 2160×3840.
Narration: Kokoro `am_onyx` (AI voice, disclosed on the outro card).

Source only. The rendered masters are not in this repo.

## This week's contribution

**Question.** Why do AI models answer confidently when they don't know — and is part of the
answer in how they are graded rather than how they are built?

**What I built.** A 12-beat explainer on the paper's own argument and numbers: the exam
analogy, Table 2 (nine of ten leaderboard tests give no credit for "I don't know"), the
birthday bound (if 20% of birthdays appear once, expect at least 20% wrong), and the explicit
confidence target (answer only above 90% sure; a wrong answer costs 9). OpenAI's SimpleQA
comparison shows it on real models.

**Observed result.** On SimpleQA the older model is right 24% and wrong 75%; the newer one is
right 22%, wrong 26%, and says "I don't know" 52% of the time. Ranked by accuracy alone the
guesser wins by two points, with 2.9× the errors.

## Human and AI work

**My decisions:** the topic; leading with the exam analogy; showing the SimpleQA table as two
bars and two rankings; ending on the scoring fix rather than "AI lies"; the voice and register.

**AI tools:** Claude Code (Opus 5) for research, `FACTCHECK.md`, the script and the Manim
scenes. Narration is Kokoro TTS, local and free. No generative image or video.

**What I rejected or corrected:** "hallucinations are inevitable" (the paper argues the
opposite); the paper's t = 0.75 example, whose penalty doesn't match its own formula; two lines
where "guess" was heard as "guest".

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

Generated from `tools/reels_oct19.py`; scenes are `tools/body_guesses.py`, assembled by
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
| Native, not upscaled: detail vs a 1080p round trip (median, range) | 4.9×; 2.3×–5.1× | 5.0×; 4.5×–5.4× |
| Gate V on the clean master | pass | pass |
| Every cue on its word, every scene its exact length | 37 cues, 0 late | 37 cues, 0 late |
| No narrated beat opens on a blank frame | yes | yes |
| Outro handle | `@HumanitariansAI` | `@HumanitariansAI` |

The 2.3× sample is the frame 0.1 s into B03, before its title has drawn (0.00% ink): there is
nothing on screen to carry detail. Frames either side, inside the same scene, read like the
rest of the master.

## Known deviations

1. **The portrait review cut fails Gate V on every frame** — the toolkit's per-beat label is wider
   than `BURN_IN_EXCLUDE` at 2160 px. The clean master carries no labels and passes.
2. **~83% of beats are Manim graphics**, over the ~40% advisory cap — deliberate, so all scene code
   stays in this folder and nothing in the toolkit tree is modified.
3. **Remotion via `render_remotion_win.py`** — `remotion_scenes.py` cannot invoke `npx` on Windows.
4. **No burned-in channel caption on the portrait cut** — the handle is on the outro card.
