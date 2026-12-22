# Weekly update — Nov 30 – Dec 5, 2026

**Project:** AI-Assisted Prostate Radiotherapy
**Project Manager:** Professor Srinivas Sridhar
**GitHub:** [@Srijitha21](https://github.com/Srijitha21)
**Fellow:** Srijitha G.
**Week:** Nov 30 – Dec 5, 2026 (whole week, submitted Dec 5, 2026)
**Repo:** https://github.com/Srijitha21/humanitarians-youtube/tree/main/fellows/srijitha-g/2026-12-05-radiotherapy-weekly-presentation

## Summary — what I worked on this week

I worked on the AI-assisted prostate radiotherapy project and completed the work below.

1. **I worked on the project all week — I reviewed the project and worked on the data and models**
   - I worked on understanding the project: automatic segmentation of organs at risk (OARs) and planning target volumes (PTVs) on CT for prostate cancer, with CT+MRI fusion, integrated into radflow.
   - I worked with the dataset details: 129 patients, 90 train / 13 val / 26 test, plus 23 held-out patients never seen by the models.
   - I worked on comparing the models: nnU-Net best (prostate Dice 0.898, 5-fold, 1,000 epochs/fold), also tested UNETR, Swin UNETR, TotalSegmentator (baseline only).
   - I worked on the main issue in the project: left/right hip-joint label confusion from mirroring augmentation flipping the image without flipping the label.

2. **I worked on understanding AICR access**
   - I spent time understanding AICR access: how the Massachusetts AI Compute Resource (AICR) cluster works, my project p2026_0013_neu, how to log in, how jobs and storage work on the cluster, and what I need to run the models there.
   - I verified my AICR access is working.
   - I worked on planning the checkpoint inventory: 10 checkpoints (5 organ + 5 target) to verify and back up. That verification is my next work — I did not claim a backup I have not done.

3. **I worked on preprocessing and ran it**
   - I built and ran the preprocessing code: resample target 1.5 × 1.5 × 2.5 mm, CT windowing -100 to 300 HU, scale to 0–1.
   - I ran it on a sample CT volume (256 × 256 × 80): before windowing HU -1501.4 to 1268.8, mean 36.2; after windowing 0.000 to 1.000, mean 0.393.
   - I tested the evaluation code for the 23 held-out patients on dummy data: Dice 0.947, HD95 1.50. This was a code test, not a result on real patients.
   - Code I worked on: `run_week1_demo.py`, function `window_ct()`, and `evaluate_heldout.py`.
   - Report I produced: `preprocessing_demo_2026-12-05.md`.

## Links to the work

- Frictional log (this folder): `FRICTIONAL.md`
- Preprocessing demo script: `run_week1_demo.py`
- Evaluation code: `evaluate_heldout.py`
- Preprocessing report: `preprocessing_demo_2026-12-05.md`
