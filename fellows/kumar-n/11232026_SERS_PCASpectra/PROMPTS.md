# PROMPTS — pca-spectra

No generative image or video models were used. Every frame is rendered from code: Remotion components with the props below, and Manim scenes in `scenes.py`. Narration is Kokoro TTS (voice `am_liam`) reading `narration_text` verbatim.

## Narration (verbatim, per beat)
- **B00:** Szia. I'm Liam, in for Kumar Karthik. A Raman spectrum is hundreds of numbers, one intensity at every wavenumber. Yet papers squeeze a whole dataset into a single scatter plot. How does PCA do that, and what is that plot really showing?
- **B01:** PCA doesn't find the chemistry. It finds the variance, the directions where your spectra differ most. Sometimes that's the chemistry. Sometimes it isn't.
- **B02:** Start with one spectrum. Pick two wavenumbers and read off the intensity at each. That pair of numbers is a point. Do it for every spectrum, and the dataset becomes a cloud. Here, two groups already sit apart. Use all two hundred wavenumbers, and each spectrum is a point in two hundred dimensions.
- **B03:** PCA looks for the direction where the cloud is most spread out. That's PC1. PC2 is the next-widest direction, at right angles to the first. Rotate the cloud onto those two axes, and you have a score plot. Run the same idea on all two hundred wavenumbers, and the groups separate along PC1, which here carries about eighty-five percent of the variance.
- **B04:** But a score plot only shows that the groups differ. The loading shows why. It's the PC1 direction drawn back as a spectrum. Bands with a large loading, positive or negative, are the ones driving the split. Here, a positive band is stronger in group A, and a negative band is stronger in group B.
- **B05:** Now the catch. Give every sample a baseline offset of a different size, larger than the chemical difference. PCA puts that offset on PC1, and the two groups pile on top of each other. The chemistry drops to PC2. Remove the baseline first, and the groups split cleanly on PC1 again. PCA ranks variation by size, not by meaning.
- **B06:** Here's the verdict. PCA turns each spectrum into a point and finds the directions of greatest variance. Scores show how samples group; loadings show which bands drive it. But biggest isn't the same as meaningful, so preprocess first, and check the loadings.
- **B07:** Your turn. Plot your PC1 loading next to your mean spectrum, and ask whether those bands make chemical sense.
- **B08:** PCA for spectra in one picture. I'm Liam, in for Kumar Karthik.

## Remotion props (key fields)
- **B00 ClaudeComposerAsk:** greeting "Szia, Liam"; segment "PCA in One Picture"; output: "Each spectrum is one point" / "PC1 = widest spread; loadings say why" / "Biggest isn't always the chemistry".
- **B01 BrutalistHesitantWriter:** text "PCA\nfinds the\nreal\nchemistry."; trigger "chemistry" → "variance."; mono 235, lineSpacing 0.9, seed "pca-bluf".
- **B06 ClaudeVerdictArtifact:** title "PCA for Spectra"; heading "Variance, not meaning"; 6 lines as in beat_sheet.json.
- **B07 ClaudeComposerAsk:** "Your turn."; `/plot my PC1 loading next to my mean spectrum`.
- **B08 ClaudeTitleOutro:** title "PCA for Spectra in One Picture"; slug pca-spectra.

## Manim computation (scenes.py)
- Data: x ∈ [−5, 5], 200 points; common bands at −3.5, −0.5, 3.2; group bands at ν₁ = −2 (A 1.0 / B 0.55) and ν₂ = 1 (A 0.45 / B 0.95); scale 1 ± 0.08; noise SD 0.02; numpy seed 7.
- PCA: centre, then SVD. Signs fixed so group A sits at +PC1.
- B05: offsets ~ U(0, 1.0) per sample; baseline removal = linear fit to the first and last 15 points, subtracted.
