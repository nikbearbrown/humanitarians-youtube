# Cross-Validation Done Right

Why random folds inflate scores on replicate spectra, and how grouped and nested cross-validation fix it.

## About

Spectroscopy datasets usually hold several spectra per sample. Random k-fold splits individual spectra, so near-copies of a sample land on both sides of the split. On synthetic spectra, the same nearest-neighbour model scores 100% with random folds and 71% with grouped folds. A second leak is tuning: on data with no real group difference, keeping the best of 20 settings still reports 70%, while nested cross-validation gives 51%, about chance. Split by sample, patient or batch; tune inside, test outside; and report how you split.

| | |
|---|---|
| **Video** | `11092026_SERS_CrossValidation.mp4` |
| **Toolkit slug** | `cross-validation` |
| **Length** | 1:31 |
| **Format** | 16:9, 1920×1080 |
| **Narrator** | Liam, in for Kumar Karthik (Kokoro TTS, `am_liam`) |
| **Greeting** | Kia ora, Liam |
| **Series** | SERS STEM explainers (standalone; six topics, Dec 2026) |

## Structure

| Beat | Act | Lane | On screen |
|------|-----|------|-----------|
| B00 | Ask | Remotion | `/explain why my model scores 98% in CV but fails on new samples` |
| B01 | BLUF | Remotion | "Random CV / folds give / honest / scores." → *honest* retyped as *inflated* |
| B02 | Splitting the data | Manim | 12 × 5 grid of replicate spectra; random 5-fold leaves 9 of 12 samples on both sides (boxed); grouped split keeps columns whole |
| B03 | Does it matter? | Manim | Accuracy bars: random folds 100% vs grouped folds 71% (same model, same data) |
| B04 | The second leak: tuning | Manim | Outer/inner loop blocks; on no-difference data, best of 20 settings 70% vs nested CV 51% |
| B05 | Verdict | Remotion | "Split by sample, tune inside" + six lines |
| B06 | Handoff | Remotion | `/check whether any sample appears in both my train and test folds` |
| B07 | Outro | Remotion | Title card · @KumarKarthik |

## Sources

1. Guo, S., Bocklitz, T., Neugebauer, U., & Popp, J. (2017). Common mistakes in cross-validating classification models. *Analytical Methods* 9, 4410–4417. doi:10.1039/C7AY01363A
2. Varma, S., & Simon, R. (2006). Bias in error estimation when using cross-validation for model selection. *BMC Bioinformatics* 7, 91. doi:10.1186/1471-2105-7-91

Full claim-by-claim verification is in [`FACTCHECK.md`](FACTCHECK.md).

## Fact-check notes

- All data are **synthetic**; percentages are means over 30 generated datasets, stated on screen.
- Every classifier, fold assignment and accuracy is computed in plain numpy in `scenes.py`.
- The cold open's "98%" is a hypothetical viewer score, not a measured result.
- B02's leak count (9 of 12) comes from one illustrative split, not an average.
- B04's result matches the direction of Varma & Simon's null-data findings (tuned CV score optimistic; nested CV close to the truth).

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
R=examples/_test/cross-validation

# Static pre-flight on the Manim scenes
T=$(mktemp -d); cp $R/scenes.py "$T/"
for S in B02_TheSplit B03_TheLeak B04_Nested; do
  PYTHONPATH="$PWD/manim" python3 runtime/qc/static_scene_check.py "$T/scenes.py" --class "$S"
done

python3 runtime/scripts/generate_audio_kokoro.py $R   # fresh beat sheet only
ART_FACTS=0 ./art run $R                              # review cut + QC gates
./art final $R                                        # final master
```

`./art final` also needs a `SHOTLIST.md` in the toolkit's reel folder (kept there, not in this repo folder) and zero MAJOR defects. Output: `renders/cross-validation.mp4`.

> Once audio exists, patch `beat_sheet.json` field-by-field. Replacing the whole file wipes the stamped `audio_file` / `actual_duration_s` values.

## Credits

- **Narration:** synthetic voice (Kokoro TTS, `am_liam`), presented as "Liam, in for Kumar Karthik."
- **Visuals:** all code-rendered (Remotion components and Manim scenes). No third-party footage, images, or music.
- **AI use:** scripts, scenes, and fact-checks were written with Claude and reviewed by the author. See `PROMPTS.md`.
- **Handle:** @KumarKarthik
