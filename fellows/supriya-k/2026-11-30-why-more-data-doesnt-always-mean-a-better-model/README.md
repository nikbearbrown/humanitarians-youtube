# Week 18: Why More Data Doesn't Always Mean a Better Model

**Date:** 2026-11-30

## Videos
Final masters are on Google Drive (not in git, per repo policy): https://drive.google.com/drive/folders/1hc5iSRgrSYF35AxXHg4GGKxZyQFdrHN7

| File | SHA-256 |
|---|---|
| 2026-11-30-why-more-data-doesnt-always-mean-a-better-model.mp4 (16:9) | 8383a3eb08c4e6ac26bcbe690e3a42bb4a9ea71739f264f2cd7dd4be0e64f9db |
| 2026-11-30-why-more-data-doesnt-always-mean-a-better-model-vertical.mp4 (9:16) | 466e1be28f9ceed793cf22756a283c9121ca61c8a597aec86c6241dea7ee19ba |

Verify: `shasum -a 256 <file>` and compare to the hash above.

## Contents
beat_sheet.json, scenes.py (Python), py/ (real demo scripts + saved
outputs: the scikit-learn diabetes dataset, three models from a straight
line to an unlimited decision tree, a fit on 30 patients' BMI with the
real fitted curves saved for the picture, and the same models trained on
30, 100 and 300 patients over 50 random splits), PLAN.md, PEDAGOGY.md
(signed), FACTCHECK.md, NARRATION-SCRIPT.md, FRICTIONAL.md.

Why a model can ace the data it learned from and fail on new data: on 442
real diabetes patients, an unlimited decision tree fitted to 30 patients'
BMI is a staircase through every point (average miss 10.7 on those 30)
and misses new patients by 70.5, while a straight line misses them by
52.1. Three patients with the same BMI score 277, 67 and 109 -- the noise
the tree learns as a rule. With all ten measurements and ten times the
data, the memorizing tree improved by only about 2 points (65.8 to 63.4,
median of 50 splits) and still did worse than a straight line trained on
30 patients (55.1). Every claim is checked against its source, and every
demo actually runs -- verified deterministic and reproducible.

## Built with
brutalist.art (cli-explainer skill, no persona (voice: Kokoro af_bella))
