# PLAN — why-more-data-doesnt-always-mean-a-better-model (cli-explainer)

**Status: APPROVED 2026-12-05** (decisions 1–3 as suggested: diabetes data; title kept with "barely" + real numbers; 50-split medians for every more-data claim; flags A–F approved).
Voice `af_bella` (Bella), persona none, narrator identity "Supriya". Title "Why More Data Doesn't Always Mean a
Better Model". Same depth standard as the last reels.

## The dataset (decision 1)

**Real, bundled with scikit-learn, works offline:** the diabetes dataset of Efron, Hastie, Johnstone and Tibshirani
("Least Angle Regression", Annals of Statistics, 2004). **442 real patients**, ten baseline measurements each (age,
sex, BMI, blood pressure, six blood-serum measurements) and a disease-progression score one year later (25 to 346).

## What the real demo found (`py/*.out`, each run twice, byte-identical)

Three models, rigid to fully flexible: a **straight line**, a **tree limited to 3 levels**, and a **tree with no
limit** (it can give every training patient their own answer, i.e. memorise). Scored by the **average miss**: how far
the prediction lands from the real score, on average.

1. **The picture** (`fit_bmi.py`, BMI only, 30 patients to learn from, 412 held back; split seed 6):

   | model | miss on the 30 it learned from | miss on 412 new patients |
   |---|---|---|
   | straight line | 53.0 | **52.1** |
   | tree, 3 levels | 38.7 | 58.9 |
   | tree, no limit | **10.7** | **70.5** |

   The unlimited tree is a jagged staircase through the training points; the line is a straight trend. Both curves
   are the real fitted models, drawn from their predictions on a BMI grid (saved in `fit_bmi.out`).
   **Real noise, visible:** three training patients with exactly the same BMI (27.0) have scores **277, 67 and 109**.
   Nothing in BMI explains that, and no curve can hit all three (which is why the tree's training miss isn't 0 here).
2. **More data** (`more_data.py`, all ten measurements; **median over 50 different random splits**):

   | patients to learn from | straight line: train → new | tree, no limit: train → new | tree, 3 levels: new |
   |---|---|---|---|
   | 30 | 34.8 → 55.1 | **0.0** → 65.8 | 61.7 |
   | 100 | 42.3 → 46.3 | **0.0** → 63.6 | 54.0 |
   | 300 | 42.9 → **44.6** | **0.0** → **63.4** | 50.2 |

   - The unlimited tree is **perfect on its training patients every time (0.0)**: it memorises them.
   - **Ten times the data barely helped it:** new-patient miss 65.8 → 63.4, about 2 points. With 300 patients it
     still misses by more than the straight line trained on 30 (63.4 vs 55.1).
   - The same data **helped the line a lot** (55.1 → 44.6). Its train/new gap closed (42.9 vs 44.6) because a line
     can't memorise.
   - Limiting the tree to 3 levels (the standard fix) helps: 50.2 with 300 patients.
   - The line beats the unlimited tree on new patients in 50 of 50 splits at 100 and 300 patients, 43 of 50 at 30.

## Sources (primary, read at source)

| | Source | Used for |
|---|---|---|
| S1 | scikit-learn `load_diabetes` description; Efron, Hastie, Johnstone, Tibshirani, *Annals of Statistics* 32(2), 2004 | the data |
| S2 | James, Witten, Hastie, Tibshirani, *An Introduction to Statistical Learning* (2nd ed., official free PDF), §2.1–2.2: overfitting means models "follow the errors, or noise, too closely"; "When a given method yields a small training MSE but a large test MSE, we are said to be overfitting the data… picking up some patterns that are just caused by random chance"; "a fundamental property of statistical learning that holds regardless of the particular data set" | the mechanism |
| S3 | scikit-learn 1.6 User Guide §3.1 (cross-validation): a model that repeats the labels it has seen "would have a perfect score but would fail to predict anything useful on yet-unseen data. This situation is called overfitting"; hold out a test set | the test, the definition |
| S4 | scikit-learn §1.10 (decision trees): trees "can create over-complex trees that do not generalize the data well. This is called overfitting… setting the maximum depth of the tree [is] necessary to avoid this problem" | trees, the fix |
| S5 | scikit-learn §3.5 (learning curves): when scores converge low "we will probably not benefit much from more training data"; when training is much better than validation, "adding more training samples will most likely increase generalization" | when more data helps, and when it doesn't |

## Beats (15, about 430 words; target under ~175s so the 9:16 is full-length)

| Beat | Type | Content |
|---|---|---|
| B00 INTRO | composer | "Hi, I am Supriya and this video is about why a model can ace the data it learned from, fail on new data, and why more data doesn't always fix it." |
| B01 PROBLEM | Manim | Real patients. A model that's perfect on the 30 it learned from (miss 0.0) misses new patients by 71 points (seed 6, all ten measurements: 0.0 → 71.4). A plain straight line: 53.8. |
| B02 CLI | composer | `claude "fit a straight line and an unlimited tree to 30 patients' BMI, then test both on everyone else"` |
| B03 CODE | code | `py/fit_bmi.py` / `models.py` excerpt |
| B04 OUTPUT | Manim | The real picture: 30 training dots; the line; the tree's staircase through the dots. Then the 412 held-back patients fade in and the staircase misses them. Train vs new miss: line 53.0 → 52.1; tree 10.7 → 70.5. |
| B05 MECHANISM | Manim | Each score is a real trend plus things BMI can't explain. Three patients, same BMI, scores 277, 67, 109. A flexible model learns that noise as if it were a rule; new patients don't share it (S2). |
| B06 THE TEST | Manim | The only honest test: patients the model never saw (S3). Training score measures memory, not skill. |
| B07 CLI (change) | composer | `claude "give each model 30, 100, then 300 patients, all ten measurements, and test on the rest; repeat over 50 splits"` |
| B08 CODE | code | `py/more_data.py` excerpt |
| B09 OUTPUT | Manim | The table as bars: line 55.1 → 46.3 → 44.6; unlimited tree train 0.0 always, new 65.8 → 63.6 → 63.4. |
| B10 THE TWIST | Manim | Ten times the data, about two points better, and still worse than the line trained on 30 (63.4 vs 55.1). |
| B11 WHY | Manim | The line can't memorise, so more patients pull it toward the real trend; the unlimited tree memorises the new patients too, noise included. The fix is to limit it: 3 levels → 50.2 (S4, S5). |
| B12 SUMMARY | Manim | Judge a model on data it hasn't seen. More data helps a model that has to generalise; a model that can memorise everything just memorises more. |
| B13 NEXT STEPS | composer | `claude "split my data, fit a simple and a flexible model, and show each one's error on the training part and on the held-back part"` |
| B14 OUTRO | outro | "Why more data doesn't always mean a better model. I am Supriya." |

## Decisions for you

1. **Dataset.** The scikit-learn diabetes data (442 real patients, Efron et al. 2004). **Approve?**
2. **The title, precisely.** For most overfitting, more data *does* help (S5); it helped the straight line a lot.
   What the demo shows is narrower and real: for a model that can memorise everything, 10× the data improved it by
   only about 2 points, and it still lost to the line. **Suggest** keeping the title, with narration that says
   "barely" and gives the numbers, and one line that more data helped the line.
3. **One split for the picture, 50 for the claim.** On the picture's split (seed 6) the unlimited tree improves more
   with data (71.4 → 58.7) than it typically does (median 65.8 → 63.4). **Suggest** the "more data" beats use the
   50-split medians only, and the single split only for the picture and B01.

## Flags (for FACTCHECK.md / PEDAGOGY.md)

- **A, the score's units.** The dataset calls it "a quantitative measure of disease progression" without units. The
  video says "points" on a 25–346 scale.
- **B, BMI-only training miss isn't 0** (10.7), because patients share BMI values with different scores. Shown as the
  noise example, not hidden.
- **C, the line overfits a little at 30 patients with ten measurements** (34.8 vs 55.1). The video says more data
  closed that gap.
- **D, the 3-level tree also loses to the line in the BMI picture** (58.9 vs 52.1). Shown as is.
- **E, one dataset, simple models.** The numbers are "these models, this data". The general claim rests on S2–S5.
- **F, 9 of the 412 held-back patients fall outside the training BMI range** (18.0–36.6). Both models simply extend
  flat or straight there. No special handling.

## Hard requirements (unchanged)

1. 16:9 + 9:16, genuine 4K, `--vbitrate 40M`, ffprobe; flag low bitrate, don't pad.
2. 9:16 fills every beat type; 16:9 under ~175s so the 9:16 is full-length.
3. Intro exactly "Hi, I am Supriya and this video is about …".
4. "Supriya" handle on every beat.
5. `2026-11-30-why-more-data-doesnt-always-mean-a-better-model.mp4` (3840×2160) and
   `2026-11-30-why-more-data-doesnt-always-mean-a-better-model-vertical.mp4` (2160×3840).

## Gates

1. Plan — **APPROVED** 2026-12-05.
2. Demo run (`py/*.out`, byte-identical re-run) — **done** 2026-12-05.
3. Narration (438 words) + `FACTCHECK.md` (18 claims, 5 sources, flags A–H) + `PEDAGOGY.md` — written 2026-12-05; **GATE P PASS** (Supriya, 2026-12-05; G, H no change). On-screen code reflowed (outputs unchanged).
4. Audio → measure: **159.88s** (438 words) — under the ceiling first time, no tightening; 164.38s with the 4.5s
   endcard → full-length 9:16.
5. `scenes.py` + `short/scenes.py` + test renders — done (`_sanity/`; Gates A/W/B clean). Fixes on the way: B05 text
   column pulled inside the safe edge; B03 code excerpt compacted to 16 lines so the code panel isn't clipped (the
   scoring comment moved to the file header; outputs re-run unchanged; excerpt now `models.py` lines 14–30).
6. 16:9 — **done 2026-12-05:** `2026-11-30-why-more-data-doesnt-always-mean-a-better-model.mp4` — 3840×2160, 24 fps,
   159.88s, **1.23 Mbps video** at `--vbitrate 40M` — **flagged, not padded; accepted as-is by Supriya 2026-12-05.** Gate V 0/0 on
   the master. Outro scale 1.1 (long title).
7. 9:16 — **done 2026-12-05:** `2026-11-30-why-more-data-doesnt-always-mean-a-better-model-vertical.mp4` — 2160×3840,
   24 fps, 164.38s (full length + endcard), **1.29 Mbps video** — **flagged, not padded; accepted as-is by Supriya 2026-12-05.**
   Gate V 0/0 on the clean master. Outro scale 1.1. END.png native 2160×3840 (same card as the last reels).

**Listen check: OK (Supriya, 2026-12-05):** "BMI" read as letters; "two hundred seventy-seven".
