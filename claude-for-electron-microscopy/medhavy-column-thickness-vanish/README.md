# How Can A Thicker Crystal Make A Column Of Atoms Vanish?

As atoms are added to a column, its exit wave travels around a circle in the complex plane and returns to the origin at the extinction distance, where the column becomes invisible.

**Source:** Transmission Electron Microscopy, Chapter 10: Direct Methods for Image Interpretation, Section 10.4 Interpretation of the Reconstructed Exit Wave
**Working title:** Why a Thicker Crystal Can Make an Atom Column Disappear
**Persona:** MEDHAVY · **Voice:** Kokoro `am_michael` at 0.85x · **Palette:** medhavy (Okabe-Ito, white background)

## Video

Rendered videos are not stored in this repository.

- YouTube Short: https://youtube.com/shorts/SbqUQQz_0S4

| Cut | File | Resolution | Runtime |
|---|---|---|---:|
| 9:16 short | `column-thickness-vanish-short.mp4` | 2160x3840 | 1:27 |

## Files

- `column-thickness-vanish.py` — single Manim scene (`ColumnThicknessVanish`), rendered in portrait with the opening question card and burned-in captions.
- `beat_sheet.json` — narration, visual intent and measured duration for each beat. `B00Q` is the opening question.
- `PEDAGOGY.md` — Gate P review (VERDICT: PASS) with source quotes and the simplifications made, required before audio generation.
- `../medhavy_common.py` — shared palette, safe-area helpers, caption schedule and the `MedhavyScene` base class. The script imports it from the parent folder, so keep the two together.

## Rebuild

Requirements: Manim Community, ffmpeg, the PT Sans font, and the [brutalist.art](https://github.com/nikbearbrown/brutalist.art) toolkit for Kokoro narration.

```bash
# 1. Narration (voice comes from the beat sheet; writes mp3/beat-<ID>.mp3)
python <brutalist.art>/runtime/scripts/generate_audio_kokoro.py . --speed 0.85

# 2. Render (9:16, question card + captions)
manim -r 1080,1920 --fps 30 --disable_caching column-thickness-vanish.py ColumnThicknessVanish

# 3. Mux the narration (beats in beat-sheet order, B00Q first), then upscale to 4K
ffmpeg -i <render>.mp4 -vf "scale=2160:3840:flags=lanczos" -c:v libx264 -crf 16 -preset slow content_4k.mp4

# 4. Studio intro + content + studio outro, joined with 0.8s dissolves through white
#    (white lead-in before the question card, final frame held after the last word)
```

The studio intro and outro clips are brand assets kept on Drive, not in this repository.
