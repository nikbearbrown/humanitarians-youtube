# PROMPTS — cross-validation

No generative image or video models were used. Every frame is rendered from code: Remotion components with the props below, and Manim scenes in `scenes.py`. Narration is Kokoro TTS (voice `am_liam`) reading `narration_text` verbatim.

## Narration (verbatim, per beat)
- **B00:** Kia ora. I'm Liam, in for Kumar Karthik. Your spectral classifier scores ninety-eight percent in cross-validation. Then you test it on new samples, and it falls apart. What went wrong? Usually it isn't the model. It's the split.
- **B01:** When your data has replicates, random folds don't give honest scores. They give inflated ones. The fix is in how you split.
- **B02:** Here's a typical dataset: twelve samples, five spectra from each. Random five-fold cross-validation shuffles individual spectra. So the same sample usually ends up on both sides, with some of its spectra in training and some in testing. Grouped cross-validation keeps every spectrum from a sample together, in one fold.
- **B03:** Does it matter? Here's a nearest-neighbour classifier on synthetic spectra, where every sample has its own fingerprint. With random folds, a test spectrum's closest match is its own replicate, so accuracy hits one hundred percent. Split by sample, and it drops to about seventy. That's what new samples will actually see.
- **B04:** There's a second leak: tuning. Try twenty settings, keep the best cross-validation score, and that score is biased upward. Here, the groups don't differ at all, yet the best of twenty still reports about seventy percent. Nested cross-validation fixes this. An inner loop picks the setting using training samples only, and the outer loop tests it. Result: fifty percent. The truth.
- **B05:** Here's the verdict. Split by sample, patient, or batch, never by individual spectrum. Do all your tuning inside an inner loop. And report exactly how you split, so readers can trust the number.
- **B06:** Your turn. Check whether any sample appears in both your training and test folds. If one does, your score is too high.
- **B07:** Cross-validation done right. I'm Liam, in for Kumar Karthik.

## Remotion props (key fields)
- **B00 ClaudeComposerAsk:** greeting "Kia ora, Liam"; segment "CV Done Right"; output: "Replicates leaked across folds" / "Split by sample, not by spectrum" / "Tune inside, test outside".
- **B01 BrutalistHesitantWriter:** text "Random CV\nfolds give\nhonest\nscores."; trigger "honest" → "inflated"; mono 245, lineSpacing 0.9, seed "cv-bluf".
- **B05 ClaudeVerdictArtifact:** title "Cross-Validation"; heading "Split by sample, tune inside"; 6 lines as in beat_sheet.json.
- **B06 ClaudeComposerAsk:** "Your turn."; `/check whether any sample appears in both my train and test folds`.
- **B07 ClaudeTitleOutro:** title "Cross-Validation Done Right"; slug cross-validation.

## Manim computation (scenes.py)
- Data: 120-point spectra; 12 samples (alternating class) × 5 replicates; shared bands at −3, 0, 3; per-sample fingerprint = N(0, 0.3) amplitudes on 6 bands; class band at 1.5 (amplitude 0.5, or 0 for the B04 null data); noise SD 0.03.
- B03: 1-nearest-neighbour (Euclidean); random 5-fold vs group 6-fold; 30 datasets (seeds 0–29).
- B04: nearest-centroid on 20 random 8-wavenumber subsets; non-nested = max grouped-CV score; nested = outer group 6-fold, inner group 5-fold selection; 30 null datasets.
