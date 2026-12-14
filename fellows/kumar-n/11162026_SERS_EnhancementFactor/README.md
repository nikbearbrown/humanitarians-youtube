# The Enhancement Factor: SERS's Slipperiest Number

Why reported SERS enhancement factors differ by orders of magnitude.

## About

An enhancement factor (EF) is a ratio: SERS signal per molecule over normal Raman signal per molecule. The intensities are measured; the molecule counts are estimated, and the hardest is how many molecules sit on the enhancing surface. With one fixed, illustrative set of intensities, changing only that count moves the EF from 5×10³ to 5×10⁷. There is also more than one EF (substrate, analytical, single-molecule): typical averages run 10⁴–10⁶, single-molecule maxima reach about 10¹⁰, and papers quote anything from 10⁴ to 10¹⁴. State which EF you mean, how you counted, and your excitation wavelength, and never compare an average with a maximum.

| | |
|---|---|
| **Video** | `11162026_SERS_EnhancementFactor.mp4` |
| **Toolkit slug** | `enhancement-factor` |
| **Length** | 1:42 |
| **Format** | 16:9, 1920×1080 |
| **Narrator** | Liam, in for Kumar Karthik (Kokoro TTS, `am_liam`) |
| **Greeting** | Zdravo, Liam |
| **Series** | SERS STEM explainers (standalone; six topics, Dec 2026) |

## Structure

| Beat | Act | Lane | On screen |
|------|-----|------|-----------|
| B00 | Ask | Remotion | `/explain why SERS enhancement factors differ by orders of magnitude` |
| B01 | BLUF | Remotion | "An EF is / something / you / measure." → *measure* retyped as *estimate* |
| B02 | An EF is a ratio | Manim | EF = (I_SERS / N_SERS) ÷ (I_RS / N_RS) assembled; intensities underlined (measured), counts boxed (estimated) |
| B03 | Same spectra, different count | Manim | Fixed illustrative data; EF bar on a log axis: 5×10³ (all molecules) → 5×10⁵ (monolayer) → 5×10⁷ (hot spots only) |
| B04 | Which enhancement factor? | Manim | Three definition cards; log axis: average 10⁴–10⁶, max single-molecule ~10¹⁰, quoted 10⁴–10¹⁴ |
| B05 | Verdict | Remotion | "State your count, name your EF" + six lines |
| B06 | Handoff | Remotion | `/check how my EF's surface molecule count was estimated` |
| B07 | Outro | Remotion | Title card · @KumarKarthik |

## Sources

1. Le Ru, E. C., Blackie, E., Meyer, M., & Etchegoin, P. G. (2007). Surface enhanced Raman scattering enhancement factors: a comprehensive study. *J. Phys. Chem. C* 111(37), 13794–13803. doi:10.1021/jp0687908

Full claim-by-claim verification is in [`FACTCHECK.md`](FACTCHECK.md).

## Fact-check notes

- B03's intensities and counts are **illustrative**, labelled on screen; the EF arithmetic is computed in `scenes.py`.
- B03's four-decade spread is wider than Le Ru et al.'s "up to 2 orders of magnitude" for typical counting choices, because it includes the extreme hot-spot-only count.
- B04's magnitudes are placed at the ranges Le Ru et al. report, and the caption cites them.
- The cold open's "a million vs ten billion" is a hypothetical framing, not a reference to specific papers.

## Files

| File | What it is |
|------|------------|
| `beat_sheet.json` | Beat-by-beat script: narration, components, props, and stamped audio durations |
| `scenes.py` | Manim scenes for the body beats |
| `FACTCHECK.md` | Every narrated or on-screen claim, its source, and a verdict |
| `FRICTIONAL.md` | Dated process log for this piece of work |
| `PROMPTS.md` | Narration, on-screen prompts, and how AI was used to make the reel |

## Build

Requires the `brutalist.art` toolkit (Kokoro TTS + Remotion + Manim). From the toolkit root:

```bash
R=examples/_test/enhancement-factor

# Static pre-flight on the Manim scenes
T=$(mktemp -d); cp $R/scenes.py "$T/"
for S in B02_TheRatio B03_TheDenominator B04_WhichEF; do
  PYTHONPATH="$PWD/manim" python3 runtime/qc/static_scene_check.py "$T/scenes.py" --class "$S"
done

python3 runtime/scripts/generate_audio_kokoro.py $R   # fresh beat sheet only
ART_FACTS=0 ./art run $R                              # review cut + QC gates
./art final $R                                        # final master
```

`./art final` also needs a `SHOTLIST.md` in the toolkit's reel folder (kept there, not in this repo folder) and zero MAJOR defects. Output: `renders/enhancement-factor.mp4`.

> Once audio exists, patch `beat_sheet.json` field-by-field. Replacing the whole file wipes the stamped `audio_file` / `actual_duration_s` values.

## Credits

- **Narration:** synthetic voice (Kokoro TTS, `am_liam`), presented as "Liam, in for Kumar Karthik."
- **Visuals:** all code-rendered (Remotion components and Manim scenes). No third-party footage, images, or music.
- **AI use:** scripts, scenes, and fact-checks were written with Claude and reviewed by the author. See `PROMPTS.md`.
- **Handle:** @KumarKarthik
