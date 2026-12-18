# How Do EFTEM And STEM-EELS Fill The Same Data Cube In Opposite Order?

An energy-loss map is a data cube of position and energy. EFTEM records it as sheets of energy, while STEM spectrum imaging records it as columns of spectra.

**Source:** Transmission Electron Microscopy, Chapter 13: EFTEM, Section 13.2 Why Use EFTEM
**Working title:** Why EFTEM and STEM-EELS Fill the Same Data Cube in Opposite Order
**Persona:** MEDHAVY · **Voice:** Kokoro `am_michael` at 0.85x · **Palette:** medhavy (Okabe-Ito, white background)

## Video

Rendered videos are not stored in this repository.

- YouTube Short: https://www.youtube.com/shorts/j3SakHUonfA

| Cut | File | Resolution | Runtime |
|---|---|---|---:|
| 9:16 short | `eftem-vs-stem-eels-cube-short.mp4` | 2160x3840 | 1:34 |

## Files

- `eftem-vs-stem-eels-cube.py` — single Manim scene (`EftemVsStemEelsCube`), rendered in portrait with the opening question card and burned-in captions.
- `beat_sheet.json` — narration, visual intent and measured duration for each beat. `B00Q` is the opening question.
- `PEDAGOGY.md` — Gate P review (VERDICT: PASS) with source quotes and the simplifications made, required before audio generation.
- `../medhavy_common.py` — shared palette, safe-area helpers, caption schedule and the `MedhavyScene` base class. The script imports it from the parent folder, so keep the two together.

## Rebuild

Requirements: Manim Community, ffmpeg, the PT Sans font, and the [brutalist.art](https://github.com/nikbearbrown/brutalist.art) toolkit for Kokoro narration.

```bash
# 1. Narration (voice comes from the beat sheet; writes mp3/beat-<ID>.mp3)
python <brutalist.art>/runtime/scripts/generate_audio_kokoro.py . --speed 0.85

# 2. Render (9:16, question card + captions)
manim -r 1080,1920 --fps 30 --disable_caching eftem-vs-stem-eels-cube.py EftemVsStemEelsCube

# 3. Mux the narration (beats in beat-sheet order, B00Q first), then upscale to 4K
ffmpeg -i <render>.mp4 -vf "scale=2160:3840:flags=lanczos" -c:v libx264 -crf 16 -preset slow content_4k.mp4

# 4. Studio intro + content + studio outro, joined with 0.8s dissolves through white
#    (white lead-in before the question card, final frame held after the last word)
```

The studio intro and outro clips are brand assets kept on Drive, not in this repository.
