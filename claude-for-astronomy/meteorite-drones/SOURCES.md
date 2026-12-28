# SOURCES — Ep. 22, *Fly Higher.*

## The short version

**There are no cited figures in this reel.** Every number spoken or shown is
produced by `assets/search.py` and asserted by `assets/gen_search.py` before
any plate is written. This file exists to say what the inputs are, where they
came from, and — more importantly — what the reel does *not* claim.

## Inputs, and why each one was chosen

| Input | Value | Where it comes from |
|---|---|---|
| Sensor | 1 inch, 20 MP, 13.2 mm × 5472 px | An ordinary commodity survey camera. Checkable against any spec sheet. |
| Focal length | 8.8 mm (~24 mm equivalent) | Same. |
| Exposure | 1/2000 s | A normal daylight survey shutter. |
| Blur budget | 1 pixel | The usual photogrammetric working rule. |
| Airframe speed cap | 15 m/s | A normal survey cruise limit for this class of aircraft. |
| Sidelap / forward overlap | 20 % / 70 % | Standard mapping-mission defaults. |
| Field area | 20 km² | A plausible predicted strewn field. **Chosen, not measured.** |
| Stone | 6 cm | A typical recoverable fragment. **Chosen, not measured.** |
| Weather window | 15 flyable hours | **Chosen.** It is the dramatic constraint and the reel says so. |
| Model grades | 16 / 8 / 4 px | **Hypothetical.** Three capability levels, used to show a conversion. |
| False positives | 1 per 1,000 frames | **A stated assumption of the worked example**, not a measured property of any published classifier. |

## What this reel is not

It is **not a report of any particular meteorite recovery.** No team,
institution, fireball network, mission or find is named or implied, in the
narration, on any plate, or in any caption. The scenario is constructed so
that a viewer can re-derive every number themselves, which is the whole
pedagogical point: the arithmetic transfers to their own search, whatever it
is. `FACTCHECK.md` F1 and F11 record the same boundary.

Where real work in this area exists, it is considerably more sophisticated
than a worked example, and nothing here should be read as describing it.

## Method and provenance

- **Executable evidence** (`docs/EXECUTABLE-EVIDENCE.md`): the episode runs
  its own computation rather than shopping for a picture of one. Five plates,
  one library, ten assertions.
- **Plates** are drawn by `assets/gen_search.py` with PIL and numpy at 3×
  supersample. They carry imagery only — no text, ticks or legend — because a
  plate reaches Manim as an image and the layout gate is nearly blind to its
  interior.
- **No stock imagery, no AI-generated imagery, no screenshots.** The stone in
  `gsd.png` is a procedurally drawn shape, sampled three ways; it is a
  demonstration of sampling, not a photograph of a meteorite, and it is
  rendered from the same source array in all three panels.
- **Math typesetting** (`docs/MATH-TYPESETTING.md`): there is no LaTeX and no
  matplotlib on this host, so `MathTex` is unavailable. B06 uses a structured
  layout — real fraction bar, grouped numerator and denominator, italic
  variables, upright operators — which that doc permits, instead of falling
  back to a prose line, which it forbids.

## Voice — a recorded deviation

Narrated with Kokoro `af_bella`, as Eps. 06–21 were. The `ai-explainer`
channels table now assigns `claude-hai` the voice `am_onyx`. The series voice
was kept deliberately rather than changing narrator mid-playlist; if the
playlist is ever rebuilt, it should move to `am_onyx` as a whole. Also
recorded in `beat_sheet.json` (`voice_note`) and `PEDAGOGY.md` §5.

## Cost

Fellow Tier end to end — Kokoro, Manim, Remotion, all local. **$0.00.**
No API was called. Nothing was published.
