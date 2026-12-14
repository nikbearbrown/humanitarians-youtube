# How an Agent Uses a Computer — Vikhyat R

Look, click, look again. A workflow explainer for computer-use agents: the screenshot → decide
→ act → check loop, how OSWorld (2024) measured agents against people on 369 real tasks, why
they failed (aim and know-how), and how far they had come by 2025. Describes; does not advocate.

12 beats · 1:34 · `@HumanitariansAI` · delivered 3840×2160 and 2160×3840.
Narration: Kokoro `am_onyx` (AI voice, disclosed on the outro card).

Source only. The rendered masters are not in this repo.

## This week's contribution

**Question.** What is an AI agent actually doing when it "uses a computer" — and how good is
it, measured against people on the same tasks?

**What I built.** A 12-beat explainer on the OSWorld paper (Xie et al., arXiv 2404.07972): its
observation and action spaces, the 369 tasks and their result-based checks, the 72.36% vs
12.24% gap, and its error analysis (over 75% of 550 failed GPT-4V tasks involved a mis-click;
the GIMP brightness example). Progress is Anthropic's dated, vendor-reported 61.4% on
OSWorld-Verified (Sept 2025), with the step limits shown.

**Observed result.** In 2024 the best agent completed 12% of tasks people completed 72% of,
failing mostly on where it clicked rather than what it planned. Eighteen months later a
vendor-reported score reached 61%, with far more steps allowed.

## Human and AI work

**My decisions:** the topic; framing the agent as a loop; leading the failure beats with aim
and know-how, the paper's two named causes; stopping the progress story at a primary, dated
claim; the voice and register.

**AI tools:** Claude Code (Opus 5) for research, `FACTCHECK.md`, the script and the Manim
scenes. Narration is Kokoro TTS, local and free. No generative image or video.

**What I rejected or corrected:** "agents now beat people" — aggregator figures disagree and
mix self-reported results; a venue claim I couldn't verify.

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

Generated from `tools/reels_oct19.py`; scenes are `tools/body_agent.py`, assembled by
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
| Native, not upscaled: detail vs a 1080p round trip (median, range) | 5.1×; 3.5×–5.4× | 5.1×; 3.4×–5.4× |
| Gate V on the clean master | pass | pass |
| Every cue on its word, every scene its exact length | 36 cues, 0 late | 36 cues, 0 late |
| No narrated beat opens on a blank frame | yes (B11, the silent end card, is fading in at 0.35 s) | yes (same) |
| Outro handle | `@HumanitariansAI` | `@HumanitariansAI` |

## Known deviations

1. **The 9:16 opener's title is "The Agent Loop"** — the Composer opener doesn't wrap, and the
   full title would cross the right safe edge at 2160 px. The outro card has the full title.
2. **The portrait review cut fails Gate V on every frame** — the toolkit's per-beat label is wider
   than `BURN_IN_EXCLUDE` at 2160 px. The clean master carries no labels and passes.
3. **~83% of beats are Manim graphics**, over the ~40% advisory cap — deliberate, so all scene code
   stays in this folder and nothing in the toolkit tree is modified.
4. **Remotion via `render_remotion_win.py`** — `remotion_scenes.py` cannot invoke `npx` on Windows.
5. **No burned-in channel caption on the portrait cut** — the handle is on the outro card.
