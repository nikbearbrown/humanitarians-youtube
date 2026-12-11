# PCA for Spectra in One Picture

What a PCA score plot of spectra shows, what the loadings mean, and when PC1 isn't the chemistry.

## About

A spectrum is hundreds of numbers, so each spectrum is one point in a space with hundreds of dimensions. PCA finds the directions of greatest spread: PC1, then PC2 at right angles. Rotating the cloud onto them gives a score plot, and on a synthetic dataset the groups separate along PC1 (85.5% of the variance). The loading shows why, marking the bands that drive the split. The catch: give every sample a baseline offset larger than the chemistry and PCA puts the offset on PC1 (93.5%), pushing the chemistry down to PC2. Remove the baseline first and the groups split on PC1 again. PCA ranks variation by size, not meaning.

| | |
|---|---|
| **Video** | `11232026_SERS_PCASpectra.mp4` |
| **Toolkit slug** | `pca-spectra` |
| **Length** | 1:55 |
| **Format** | 16:9, 1920×1080 |
| **Narrator** | Liam, in for Kumar Karthik (Kokoro TTS, `am_liam`) |
| **Greeting** | Szia, Liam |
| **Series** | SERS STEM explainers (standalone; six topics, Dec 2026) |

## Structure

| Beat | Act | Lane | On screen |
|------|-----|------|-----------|
| B00 | Ask | Remotion | `/explain how does PCA turn hundreds of wavenumbers into one plot?` |
| B01 | BLUF | Remotion | "PCA / finds the / real / chemistry." → *chemistry* retyped as *variance* |
| B02 | One spectrum, one point | Manim | Synthetic spectra; intensities at two wavenumbers become dots; two groups appear |
| B03 | Finding the axes | Manim | Real PCA arrows; the cloud rotates into a score plot; dots move to the full 200-wavenumber scores (PC1 85.5%, PC2 6.8%) |
| B04 | What drives the split? | Manim | PC1 loading under the mean spectrum; + band (group A) and − band (group B) |
| B05 | The catch | Manim | Per-sample offsets take PC1 (93.5%); after baseline removal the groups split on PC1 (84.9%) |
| B06 | Verdict | Remotion | "Variance, not meaning" + six lines |
| B07 | Handoff | Remotion | `/plot my PC1 loading next to my mean spectrum` |
| B08 | Outro | Remotion | Title card · @KumarKarthik |

## Sources

1. Jolliffe, I. T., & Cadima, J. (2016). Principal component analysis: a review and recent developments. *Phil. Trans. R. Soc. A* 374, 20150202. doi:10.1098/rsta.2015.0202

Full claim-by-claim verification is in [`FACTCHECK.md`](FACTCHECK.md).

## Fact-check notes

- All data are **synthetic** (2 groups × 20 spectra, 200 points, numpy seed 7) and labelled on screen.
- Every arrow, score, loading and percentage is computed by SVD in `scenes.py`; score plots use equal aspect, so distances aren't distorted.
- The 85.5% figure applies only to this synthetic dataset, as the narration says ("here").
- The narration doesn't claim PC1 is never the chemistry: "Sometimes that's the chemistry. Sometimes it isn't."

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
R=examples/_test/pca-spectra

# Static pre-flight on the Manim scenes
T=$(mktemp -d); cp $R/scenes.py "$T/"
for S in B02_OnePoint B03_TheAxes B04_Loadings B05_TheCatch; do
  PYTHONPATH="$PWD/manim" python3 runtime/qc/static_scene_check.py "$T/scenes.py" --class "$S"
done

python3 runtime/scripts/generate_audio_kokoro.py $R   # fresh beat sheet only
ART_FACTS=0 ./art run $R                              # review cut + QC gates
./art final $R                                        # final master
```

`./art final` also needs a `SHOTLIST.md` in the toolkit's reel folder (kept there, not in this repo folder) and zero MAJOR defects. Output: `renders/pca-spectra.mp4`.

> Once audio exists, patch `beat_sheet.json` field-by-field. Replacing the whole file wipes the stamped `audio_file` / `actual_duration_s` values.

## Credits

- **Narration:** synthetic voice (Kokoro TTS, `am_liam`), presented as "Liam, in for Kumar Karthik."
- **Visuals:** all code-rendered (Remotion components and Manim scenes). No third-party footage, images, or music.
- **AI use:** scripts, scenes, and fact-checks were written with Claude and reviewed by the author. See `PROMPTS.md`.
- **Handle:** @KumarKarthik
