# Raman vs. Fluorescence: Picking a Laser

Why a Raman spectrum can sit under a giant hump, and how the laser wavelength trades signal against background.

## About

Raman gives sharp, narrow peaks; fluorescence gives a broad hump that can be far stronger and bury them. Raman intensity scales roughly as 1/λ⁴, so moving from 532 nm to 785 nm keeps about 21% of the signal, and 1064 nm about 6%, while needing a less sensitive InGaAs detector. Shorter wavelengths are brighter but excite more fluorescence; 1064 nm mostly suppresses fluorescence but is faint and slow. That's why 785 nm is the most common choice.

| | |
|---|---|
| **Video** | `11302026_SERS_RamanLaserChoice.mp4` |
| **Toolkit slug** | `raman-laser-choice` |
| **Length** | 1:28 |
| **Format** | 16:9, 1920×1080 |
| **Narrator** | Liam, in for Kumar Karthik (Kokoro TTS, `am_liam`) |
| **Greeting** | Salve, Liam |
| **Series** | SERS STEM explainers (standalone; six topics, Dec 2026) |

## Structure

| Beat | Act | Lane | On screen |
|------|-----|------|-----------|
| B00 | Ask | Remotion | `/explain why does my Raman spectrum have a giant hump?` |
| B01 | BLUF | Remotion | "Shorter / wavelength / means / better." → *better* retyped as *brighter* |
| B02 | Two kinds of light | Manim | Sharp Raman peaks; a broad fluorescence hump rises and buries them (illustrative) |
| B03 | The fourth power | Manim | 1/λ⁴ bars: 532 nm = 1.00, 785 nm ≈ 0.21, 1064 nm ≈ 0.06; InGaAs detector note |
| B04 | Three lasers | Manim | Stacked spectra: 532 buried, 785 clear, 1064 faint; 785 boxed (illustrative) |
| B05 | Verdict | Remotion | "Signal versus background" + six lines |
| B06 | Handoff | Remotion | `/suggest which laser fits my sample?` |
| B07 | Outro | Remotion | Title card · @KumarKarthik |

## Sources

1. Edinburgh Instruments, "Lasers for Raman Spectroscopy" (technical note) — *vendor source*
2. Laser Focus World, "How to choose a laser for Raman spectroscopy" (trade article, supporting)
3. Spectroscopy Online, "1064 nm Raman: the right choice for biological samples?" (trade article, supporting)

Full claim-by-claim verification is in [`FACTCHECK.md`](FACTCHECK.md).

## Fact-check notes

- The 0.21 and 0.06 factors are arithmetic under the λ⁻⁴ rule only, labelled so on screen: (532/785)⁴ = 0.211 and (532/1064)⁴ = 0.0625.
- Real instrument response also depends on detector efficiency and optics, which the reel flags for 1064 nm.
- B02 and B04 spectra are illustrative and labelled on screen.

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
R=examples/_test/raman-laser-choice

# Static pre-flight on the Manim scenes
T=$(mktemp -d); cp $R/scenes.py "$T/"
for S in B02_TwoLights B03_FourthPower B04_ThreeLasers; do
  PYTHONPATH="$PWD/manim" python3 runtime/qc/static_scene_check.py "$T/scenes.py" --class "$S"
done

python3 runtime/scripts/generate_audio_kokoro.py $R   # fresh beat sheet only
ART_FACTS=0 ./art run $R                              # review cut + QC gates
./art final $R                                        # final master
```

`./art final` also needs a `SHOTLIST.md` in the toolkit's reel folder (kept there, not in this repo folder) and zero MAJOR defects. Output: `renders/raman-laser-choice.mp4`.

> Once audio exists, patch `beat_sheet.json` field-by-field. Replacing the whole file wipes the stamped `audio_file` / `actual_duration_s` values.

## Credits

- **Narration:** synthetic voice (Kokoro TTS, `am_liam`), presented as "Liam, in for Kumar Karthik."
- **Visuals:** all code-rendered (Remotion components and Manim scenes). No third-party footage, images, or music.
- **AI use:** scripts, scenes, and fact-checks were written with Claude and reviewed by the author. See `PROMPTS.md`.
- **Handle:** @KumarKarthik
