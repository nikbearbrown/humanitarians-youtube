# Two Hundred Milliseconds — Vikhyat R

How a voice assistant hears, thinks and speaks. A workflow explainer for the classic
voice pipeline — end-of-turn detection, speech to text, a language model, text to
speech — set against the timing people expect in conversation, and what end-to-end
and full-duplex models change. Describes; does not advocate.

12 beats · 2:16 · `@HumanitariansAI` · delivered 3840×2160 and 2160×3840.
Narration: Kokoro `am_onyx` (AI voice, disclosed on the outro card).

Source only. The rendered masters are not in this repo.

## This week's contribution

**Question.** Why do some voice assistants feel natural and others robotic — and is
the answer mostly about intelligence, or about time?

**What I built.** A 12-beat explainer built on primary sources: Stivers et al. (PNAS
2009) for human turn timing across ten languages, the Moshi paper for the cascaded
pipeline and full duplex, the GPT-4o System Card for end-to-end latency, and LiveKit's
documented end-of-turn default.

**Observed result.** The budget is set by people — the most common gap between turns
is under a fifth of a second — and a waiting rule alone (0.55 s by default in one widely
used framework) already exceeds it. The reel ends on what the pipeline still offers.

## Human and AI work

**My decisions:** the topic; framing it as a timing problem; keeping the "what a pipeline
still offers" beat so the reel does not read as "end-to-end good, pipeline bad"; the voice
and register.

**AI tools:** Claude Code (Opus 5) for research, `FACTCHECK.md`, the script and the Manim
scenes. Narration is Kokoro TTS, local and free. No generative image or video.

**What I rejected or corrected:** saying "GPT-4o" and "Kyutai" aloud — the voice cannot
pronounce either; both are named on screen instead. The 2.8 s / 5.4 s figures are marked
secondary in `FACTCHECK.md` because OpenAI's launch post blocks automated fetching.

## Files

| File | What it is |
|---|---|
| `beat_sheet.json` | 12 beats, narration, timing, component per beat |
| `SCRIPT.md` | Narration, on-screen content, the exact word each visual fires on, and the 9:16 layout |
| `FACTCHECK.md` | A source for every claim, plus what was cut and why |
| `scenes.py` | The Manim scenes; the word clock is shared with `hai-word-clock` |
| `vertical/beat_sheet.json`, `vertical/scenes.py` | The portrait cut, generated from `scenes.py` |
| `make_vertical.py` | Generates `vertical/scenes.py` from `scenes.py` |
| `render_remotion_win.py` | Windows stand-in for `remotion_scenes.py` (B00) |
| `SHOTLIST.md`, `PROMPTS.md` | Work order and per-beat record (Gate F) |
| `FRICTIONAL.md` | The process log |

## Reproduce

Same steps as `hai-word-clock` — see its README, including `--height 3840` on both
portrait steps and running builds one at a time.

**Gates:** F, L, SHAPE, A, W, B and V at default strictness. `ART_QC` and `ART_STRICT`
were never lowered.

## Verification performed

| Check | 16:9 | 9:16 |
|---|---|---|
| Probed dimensions (the file, not the flag) | 3840×2160 | 2160×3840 |
| Native, not upscaled: detail vs a 1080p round trip of the same frame | 4.5×–5.9× | 4.4×–5.3× |
| Gate V on the clean master | pass (0 blockers, 0 majors) | pass (0 blockers, 0 majors) |
| Every cue on its word, every scene its exact length | 37 cues, 0 late | 37 cues, 0 late |
| No beat opens on a blank frame | yes | yes |
| Outro handle | `@HumanitariansAI` | `@HumanitariansAI` |

## Known deviations

Same four as the companion reel: the portrait review cut's label trips Gate V (the clean
master passes); most beats are Manim graphics, by design; Remotion via
`render_remotion_win.py` on Windows; no burned-in channel caption on the portrait cut.
