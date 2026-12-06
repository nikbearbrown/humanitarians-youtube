# The Forecast Nobody Noticed — Vikhyat R

How AI quietly changed weather prediction. In February 2025 Europe's main weather
centre put an AI forecast into operation beside its physics model, at about a
thousandth of the energy per forecast. The reel covers what changed, where the AI
models still fall short, and why cheaper forecasts matter where early-warning
systems are missing. Describes; does not advocate.

11 beats · 2:24 · `@HumanitariansAI` · delivered 3840×2160 and 2160×3840.
Narration: Kokoro `am_onyx` (AI voice, disclosed on the outro card).

Source only. The rendered masters are not in this repo.

## This week's contribution

**Question.** What AI breakthrough has had real-world consequences but little
public attention?

**What I built.** An 11-beat explainer built on primary sources — ECMWF, the
National Hurricane Center's own storm report, Nature and Science papers, and the
WMO — including the parts that cut against the AI models.

**Observed result.** The honest version is stronger than the hype version: the
AI track model was best at 12–48 hours for Hurricane Humberto, the physics model
was best at 60–120, and the systems run side by side.

## Human and AI work

**My decisions:** the topic; using the NHC report over more dramatic secondary
figures; drawing the energy comparison literally to scale; labelling the storm
track as a schematic; the voice and register.

**AI tools:** Claude Code (Opus 5) for research, `FACTCHECK.md`, the script, the
Manim scenes and the word clock. Narration is Kokoro TTS, local and free. No
generative image or video.

**What I rejected or corrected:** see `FACTCHECK.md` §Cut — the season-wide
"165 vs 360 nautical miles" figure, DeepMind grading itself, the 2022 "one-third
of the world" early-warning figure, "decades of data", and an untraceable ocean
emulator claim.

## Files

| File | What it is |
|---|---|
| `beat_sheet.json` | 11 beats, narration, timing, component per beat |
| `SCRIPT.md` | Narration, on-screen content, the exact word each visual fires on, and the 9:16 layout |
| `FACTCHECK.md` | A source for every claim, plus what was cut and why |
| `scenes.py` | The Manim scenes; the word clock is shared with `hai-verification-asymmetry` |
| `vertical/beat_sheet.json`, `vertical/scenes.py` | The portrait cut — a rewrite, generated from `scenes.py` |
| `make_vertical.py` | Generates `vertical/scenes.py` from `scenes.py` |
| `render_remotion_win.py` | Windows stand-in for `remotion_scenes.py` (B00) |
| `SHOTLIST.md`, `PROMPTS.md` | Work order and per-beat record (Gate F) |
| `FRICTIONAL.md` | The process log |

## Reproduce

Same steps as `hai-verification-asymmetry` — see its README, including
`--height 3840` on both portrait steps and the three-render memory limit.

**Gates:** F, L, SHAPE, A, W, B and V at default strictness. `ART_QC` and
`ART_STRICT` were never lowered.

## Verification performed

| Check | 16:9 | 9:16 |
|---|---|---|
| Probed dimensions (the file, not the flag) | 3840×2160 | 2160×3840 |
| Native, not upscaled: detail vs a 1080p round trip of the same frame | 4.5×–5.1× | 4.9×–5.4× |
| Gate V on the clean master | pass (0 blockers, 0 majors) | pass |
| Every cue on its word | yes, 0-frame lag | yes |
| No beat opens on a blank frame | yes | yes |
| Outro handle | `@HumanitariansAI` | `@HumanitariansAI` |

## Known deviations

Same four as the companion reel: the portrait review cut's label trips Gate V
(the clean master passes); 81% of beats are Manim graphics, by design;
Remotion via `render_remotion_win.py` on Windows; no burned-in channel caption on
the portrait cut.
