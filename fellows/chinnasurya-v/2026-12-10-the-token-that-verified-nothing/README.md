# The Token That Verified Nothing

Brutalist 4K explainer on a security check that ran, failed, and let the
request through anyway: the access token endpoint verified a signature, and
when verification threw, decoded the payload in the catch block and carried on.

| | |
|---|---|
| Master | 3840×2160, 24 fps, 135.7 s (2:15.7) |
| Vertical | 2160×3840, 24 fps, 140.2 s (2:20.2), inside the 3:00 Shorts cap |
| Voice | Kokoro `am_onyx`, narration verbatim from `script.md` |
| Gate V | 0 blocker, 0 major, both cuts |
| Renders | `medhavy-token-signature.mp4` and `medhavy-token-signature-short.mp4`, on Drive |

## What is here

| File | What it is |
|---|---|
| `script.md` | The script: narration, art direction, shot notes, claims appendix |
| `beat_sheet.json` | Nine beats with the measured narration durations every visual conformed to |
| `beat-sheet-short.json` | The vertical cut's own sheet, a native portrait render rather than a centre cut |
| `timings.json` | The measured narration clock |
| `scenes/render_scenes.py` | The renderer. Draws every frame procedurally in the four-colour palette |
| `PEDAGOGY.md` | GATE P: the one idea, what the viewer can say after each beat, the weakest beat |
| `FACTCHECK.md` | Every on-camera claim, one row each, with its source and verdict |
| `SHOTLIST.md` | Beat, type, motion, and what the viewer watches |
| `PROMPTS.md` | No generative prompts were used; this records that |
| `SOURCES.md` | Narration provenance and what is deliberately not claimed |
| `BUILD-LOG.md` | Outputs, deviations, duration drift, lints left unsilenced |
| `FRICTIONAL.md` | What went wrong during the build |
| `qc-sheet-*.png` | Settled frames from each cut |

Renders are not in the repository. Build inputs stay here, renders go to Drive,
per the media policy in `fellows/README.md`.

## The one idea

A fallback that triggers when a security check fails is not a fallback. It is
the check being optional.
