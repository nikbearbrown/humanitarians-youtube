# Why Does Tilting A Crystal Change Which Element's X-rays Dominate?

Under strong diffraction, beam electrons channel along particular atomic planes, so a slight tilt shifts the X-ray signal between nickel and aluminum in NiAl.

**Source:** Transmission Electron Microscopy, Chapter 15: Diffraction and X-ray Excitation, Section 15.2 ALCHEMI
**Working title:** Why Tilting a Crystal Slightly Changes Which Atoms Light Up
**Persona:** MEDHAVY · **Voice:** Kokoro `am_michael` at 0.85x · **Palette:** medhavy (Okabe-Ito, white background)

## Video

Rendered videos are not stored in this repository.

- YouTube Short: https://youtube.com/shorts/gVF34vG-5TM

| Cut | File | Resolution | Runtime |
|---|---|---|---:|
| 9:16 short | `alchemi-channeling-tilt-short.mp4` | 2160x3840 | 1:49 |

## Files

- `alchemi-channeling-tilt.py` — single Manim scene (`AlchemiChannelingTilt`), rendered in portrait with the opening question card and burned-in captions.
- `beat_sheet.json` — narration, visual intent and measured duration for each beat. `B00Q` is the opening question.
- `PEDAGOGY.md` — Gate P review (VERDICT: PASS) with source quotes and the simplifications made, required before audio generation.
- `../medhavy_common.py` — shared palette, safe-area helpers, caption schedule and the `MedhavyScene` base class. The script imports it from the parent folder, so keep the two together.

## Rebuild

Requirements: Manim Community, ffmpeg, the PT Sans font, and the [brutalist.art](https://github.com/nikbearbrown/brutalist.art) toolkit for Kokoro narration.

```bash
# 1. Narration (voice comes from the beat sheet; writes mp3/beat-<ID>.mp3)
python <brutalist.art>/runtime/scripts/generate_audio_kokoro.py . --speed 0.85

# 2. Render (9:16, question card + captions)
manim -r 1080,1920 --fps 30 --disable_caching alchemi-channeling-tilt.py AlchemiChannelingTilt

# 3. Mux the narration (beats in beat-sheet order, B00Q first), then upscale to 4K
ffmpeg -i <render>.mp4 -vf "scale=2160:3840:flags=lanczos" -c:v libx264 -crf 16 -preset slow content_4k.mp4

# 4. Studio intro + content + studio outro, joined with 0.8s dissolves through white
#    (white lead-in before the question card, final frame held after the last word)
```

The studio intro and outro clips are brand assets kept on Drive, not in this repository.
