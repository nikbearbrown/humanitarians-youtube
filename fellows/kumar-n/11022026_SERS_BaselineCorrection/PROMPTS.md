# PROMPTS — baseline-correction

No generative image or video models were used. Every frame is rendered from code: Remotion components with the props below, and Manim scenes in `scenes.py`. Narration is Kokoro TTS (voice `am_liam`) reading `narration_text` verbatim.

## Narration (verbatim, per beat)
- **B00:** Hei. I'm Liam, in for Kumar Karthik. Most Raman spectra sit on a sloping background, and software removes it with one click. But how does an algorithm know which part is background, and which part is peak?
- **B01:** It's tempting to treat baseline correction as an automatic step. It isn't. Every baseline is a choice, set by parameters you pick.
- **B02:** Here's the problem. Your peaks sit on a broad, sloping background, from fluorescence or the substrate. Fit an ordinary smooth curve through the data, and the peaks pull it upward. Subtract that, and you've cut into the peaks you wanted to keep.
- **B03:** Asymmetric least squares fixes this with one trick. Fit a smooth curve, then give points above it a tiny weight, because they're probably peaks, and points below it full weight. Refit, and repeat. In a few rounds, the curve settles underneath the peaks and hugs the background. Two knobs control it: lambda, the stiffness, and p, the asymmetry.
- **B04:** Those knobs matter. With lambda too small, the baseline bends up into the peaks and eats them. Too large, and it can't follow the real curve of the background. The right value sits in between, and it depends on your data. That's why a paper should report the method and its settings.
- **B05:** Here's the verdict. Asymmetric least squares finds the background by trusting points below the curve and distrusting points above it. Refinements like arPLS set those weights from the noise itself. But every version has knobs, so choose them deliberately and report them.
- **B06:** Your turn. Open your last analysis and find the baseline settings. If you can't find them, neither can your reader.
- **B07:** How baseline correction finds the background. I'm Liam, in for Kumar Karthik.

## Remotion props (key fields)
- **B00 ClaudeComposerAsk:** greeting "Hei, Liam"; segment "Baseline Correction"; command `/explain how does baseline correction know what's background?`; output: "A plain fit gets pulled into peaks" / "ALS distrusts points above the curve" / "Two knobs: stiffness and asymmetry"; folderLabel @KumarKarthik.
- **B01 BrutalistHesitantWriter:** text "Baseline\ncorrection\nis\nautomatic."; trigger "automatic" → "a choice"; mono, fontSize 235, lineSpacing 0.9, seed "baseline-bluf".
- **B05 ClaudeVerdictArtifact:** title "Baseline Correction"; heading "Every baseline is a choice"; 6 lines as in beat_sheet.json.
- **B06 ClaudeComposerAsk:** greeting "Your turn."; command `/check what baseline settings did I actually use?`.
- **B07 ClaudeTitleOutro:** title "How Baseline Correction Finds the Background"; slug baseline-correction.

## Manim computation (scenes.py)
- Synthetic spectrum: 200 points on x ∈ [−5, 5]; background 0.6 + 0.12x + 0.7·G(−1.0, 2.6); five Gaussian peaks at −3, −1.2, 0.6, 2.2, 3.6.
- ALS: solve (W + λDᵀD) z = W y with D the second-difference matrix; update w = p where y > z, else 1−p.
- B02: λ=1e5, p=0.5, 1 pass (symmetric). B03: λ=1e3, p=0.01, rounds 1/2/3/5. B04: p=0.01, λ ∈ {1e1, 1e8, 1e3}.
