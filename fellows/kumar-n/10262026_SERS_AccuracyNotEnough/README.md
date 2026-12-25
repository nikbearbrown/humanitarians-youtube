# Why Accuracy Isn't Enough

Why a 95%-accurate detector can catch nothing, and what to report instead.

## About

When positives are rare, accuracy hides the cases that matter. A detector that calls all 100 samples clean, 5 of them contaminated, is 95% accurate and catches none. A working detector on synthetic data (1,000 samples, 50 contaminated) has lower accuracy than doing nothing (84% vs 95%) yet catches 41 of 50. The reel splits results into a confusion matrix (sensitivity 82%, specificity 84%), shows that the threshold trades one against the other, traces the ROC curve (AUC 0.91), and ends on precision: at 82% sensitivity only about one alarm in five is real.

| | |
|---|---|
| **Video** | `10262026_SERS_AccuracyNotEnough.mp4` |
| **Toolkit slug** | `accuracy-not-enough` |
| **Length** | 1:53 |
| **Format** | 16:9, 1920×1080 |
| **Narrator** | Liam, in for Kumar Karthik (Kokoro TTS, `am_liam`) |
| **Greeting** | Shalom, Liam |
| **Series** | SERS STEM explainers (standalone; six topics, Dec 2026) |

## Structure

| Beat | Act | Lane | On screen |
|------|-----|------|-----------|
| B00 | Ask | Remotion | `/explain is 95% accuracy good if only 5% of samples are positive?` |
| B01 | BLUF | Remotion | "A 95% / accuracy is / always / enough." → *always* retyped as *not* |
| B02 | The do-nothing detector | Manim | 10×10 dot grid, 5 contaminated; "call every sample clean" → 95% accurate, 0 of 5 caught |
| B03 | The confusion matrix | Manim | Cells colour in as counts appear (41 / 9 / 154 / 796); sensitivity 82%, specificity 84%; accuracy 84% vs do-nothing 95% |
| B04 | The threshold | Manim | Two score curves; threshold 1.0 → 2.5 (accuracy 96%, sensitivity 30%) → 0.5 (90% caught, 297 false alarms) |
| B05 | ROC | Manim | ROC curve traced from every threshold; do-nothing point at the corner; AUC 0.91; precision 21% |
| B06 | Verdict | Remotion | "Count the misses" + six lines |
| B07 | Handoff | Remotion | `/show the confusion matrix for my classifier, not just accuracy` |
| B08 | Outro | Remotion | Title card · @KumarKarthik |

## Sources

1. Fawcett, T. (2006). An introduction to ROC analysis. *Pattern Recognition Letters* 27(8), 861–874. doi:10.1016/j.patrec.2005.10.010
2. Saito, T., & Rehmsmeier, M. (2015). The precision-recall plot is more informative than the ROC plot when evaluating binary classifiers on imbalanced datasets. *PLoS ONE* 10(3), e0118432. doi:10.1371/journal.pone.0118432

Full claim-by-claim verification is in [`FACTCHECK.md`](FACTCHECK.md).

## Fact-check notes

- The detector and its scores are **synthetic** (950 clean ~ N(0,1), 50 contaminated ~ N(2,1), numpy seed 11), as stated on screen.
- Every count, rate, ROC point and the AUC (0.907) is computed in `scenes.py`; none are hand-typed.
- B04's curves are kernel smooths of the actual scores, each scaled to its own peak (stated on screen).
- No claim is made that any one threshold, or AUC 0.91, is good or bad in general.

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
R=examples/_test/accuracy-not-enough

# Static pre-flight on the Manim scenes
T=$(mktemp -d); cp $R/scenes.py "$T/"
for S in B02_TheTrap B03_TheMatrix B04_TheThreshold B05_ROC; do
  PYTHONPATH="$PWD/manim" python3 runtime/qc/static_scene_check.py "$T/scenes.py" --class "$S"
done

python3 runtime/scripts/generate_audio_kokoro.py $R   # fresh beat sheet only
ART_FACTS=0 ./art run $R                              # review cut + QC gates
./art final $R                                        # final master
```

`./art final` also needs a `SHOTLIST.md` in the toolkit's reel folder (kept there, not in this repo folder) and zero MAJOR defects. Output: `renders/accuracy-not-enough.mp4`.

> Once audio exists, patch `beat_sheet.json` field-by-field. Replacing the whole file wipes the stamped `audio_file` / `actual_duration_s` values.

## Credits

- **Narration:** synthetic voice (Kokoro TTS, `am_liam`), presented as "Liam, in for Kumar Karthik."
- **Visuals:** all code-rendered (Remotion components and Manim scenes). No third-party footage, images, or music.
- **AI use:** scripts, scenes, and fact-checks were written with Claude and reviewed by the author. See `PROMPTS.md`.
- **Handle:** @KumarKarthik
