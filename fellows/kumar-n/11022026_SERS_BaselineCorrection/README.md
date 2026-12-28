# How Baseline Correction Finds the Background

How asymmetric least squares separates background from peaks, and why every baseline is a choice.

## About

Most Raman spectra sit on a sloping background, and software removes it in one click. The reel shows how. An ordinary smooth fit gets pulled up into the peaks. Asymmetric least squares (ALS) fixes this by giving points above the curve a tiny weight and points below it full weight, then refitting until the curve settles under the peaks. Two knobs control it: λ (stiffness) and p (asymmetry). Too small a λ eats the peaks; too large misses the background's curve. That's why a paper should report the method and its settings.

| | |
|---|---|
| **Video** | `11022026_SERS_BaselineCorrection.mp4` |
| **Toolkit slug** | `baseline-correction` |
| **Length** | 1:26 |
| **Format** | 16:9, 1920×1080 |
| **Narrator** | Liam, in for Kumar Karthik (Kokoro TTS, `am_liam`) |
| **Greeting** | Hei, Liam |
| **Series** | SERS STEM explainers (standalone; six topics, Dec 2026) |

## Structure

| Beat | Act | Lane | On screen |
|------|-----|------|-----------|
| B00 | Ask | Remotion | `/explain how does baseline correction know what's background?` |
| B01 | BLUF | Remotion | "Baseline / correction / is / automatic." → *automatic* retyped as *a choice* |
| B02 | The problem | Manim | Synthetic spectrum; a symmetric smooth fit rises about 0.26 into the peaks |
| B03 | The asymmetry trick | Manim | Real ALS iterations (rounds 1, 2, 3, 5); dots dim above the curve, bright below; λ and p labelled |
| B04 | The knob that matters | Manim | One baseline at λ = 10 (eats peaks), 10⁸ (too stiff), 10³ (hugs the background) |
| B05 | Verdict | Remotion | "Every baseline is a choice" + six lines |
| B06 | Handoff | Remotion | `/check what baseline settings did I actually use?` |
| B07 | Outro | Remotion | Title card · @KumarKarthik |

## Sources

1. Eilers, P. H. C., & Boelens, H. F. M. (2005). *Baseline Correction with Asymmetric Least Squares Smoothing.* Leiden University Medical Centre report
2. Baek, S.-J., Park, A., Ahn, Y.-J., & Choo, J. (2015). Baseline correction using asymmetrically reweighted penalized least squares smoothing. *Analyst* 140, 250–257. doi:10.1039/C4AN01061B
3. Sheehy, G., et al. (2023). Open-sourced Raman spectroscopy data processing package implementing a baseline removal algorithm validated from multiple datasets acquired in human tissue and biofluids. *J. Biomed. Opt.* 28(2), 025002

Full claim-by-claim verification is in [`FACTCHECK.md`](FACTCHECK.md).

## Fact-check notes

- The spectrum is **synthetic** (sloping + broad background, five Gaussian peaks, 200 points) and labelled so on screen.
- Every baseline is computed by a genuine ALS implementation in `scenes.py`; none are hand-drawn.
- The p range "typically 0.001–0.1" is Baek et al.'s stated recommendation.
- "A paper should report the method and its settings" is stated as good practice, supported by Sheehy et al.'s call for standardised processing.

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
R=examples/_test/baseline-correction

# Static pre-flight on the Manim scenes
T=$(mktemp -d); cp $R/scenes.py "$T/"
for S in B02_TheProblem B03_Asymmetry B04_TheKnob; do
  PYTHONPATH="$PWD/manim" python3 runtime/qc/static_scene_check.py "$T/scenes.py" --class "$S"
done

python3 runtime/scripts/generate_audio_kokoro.py $R   # fresh beat sheet only
ART_FACTS=0 ./art run $R                              # review cut + QC gates
./art final $R                                        # final master
```

`./art final` also needs a `SHOTLIST.md` in the toolkit's reel folder (kept there, not in this repo folder) and zero MAJOR defects. Output: `renders/baseline-correction.mp4`.

> Once audio exists, patch `beat_sheet.json` field-by-field. Replacing the whole file wipes the stamped `audio_file` / `actual_duration_s` values.

## Credits

- **Narration:** synthetic voice (Kokoro TTS, `am_liam`), presented as "Liam, in for Kumar Karthik."
- **Visuals:** all code-rendered (Remotion components and Manim scenes). No third-party footage, images, or music.
- **AI use:** scripts, scenes, and fact-checks were written with Claude and reviewed by the author. See `PROMPTS.md`.
- **Handle:** @KumarKarthik
