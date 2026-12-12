# PROMPTS — accuracy-not-enough

No generative image or video models were used. Every frame is rendered from code: Remotion components with the props below, and Manim scenes in `scenes.py`. Narration is Kokoro TTS (voice `am_liam`) reading `narration_text` verbatim.

## Narration (verbatim, per beat)
- **B00:** Shalom. I'm Liam, in for Kumar Karthik. Your contaminant detector is ninety-five percent accurate. Sounds great. But what if only five percent of your samples were contaminated to begin with? Is ninety-five percent good, or does it mean nothing at all?
- **B01:** Accuracy alone isn't enough. When positives are rare, a high score can hide the very cases you care about.
- **B02:** Here's why. A hundred samples, five of them contaminated. Now take a detector that does nothing: it calls every sample clean. It's right ninety-five times out of a hundred. Ninety-five percent accuracy. And it caught zero of the five contaminated samples, the only ones you actually cared about.
- **B03:** So split the results by what really happened. Here's a working detector on synthetic data: a thousand samples, fifty contaminated. It caught forty-one of the fifty. That's sensitivity, eighty-two percent. It cleared seven hundred ninety-six of nine hundred fifty clean samples. That's specificity, eighty-four percent. Its accuracy is lower than doing nothing, yet it's far more useful.
- **B04:** Those numbers depend on a threshold. The detector gives each sample a score, and anything above the line gets flagged. Raise the threshold, and accuracy climbs to ninety-six percent, but sensitivity falls to thirty. Lower it, and you catch more contamination, at the cost of more false alarms. The threshold is a choice, not a fact.
- **B05:** The ROC curve shows every choice at once. Sweep the threshold, and plot the share of contaminated samples caught against the share of clean samples falsely flagged. The do-nothing detector sits at the corner, catching nothing. Here, the area under the curve is zero point nine one. One more check: at eighty-two percent sensitivity, only about one alarm in five is real. That's precision.
- **B06:** Here's the verdict. Always check how rare your positive class is. Report sensitivity and specificity, show the confusion matrix, and say which threshold you used. And when positives are rare, report precision too.
- **B07:** Your turn. Ask for the confusion matrix behind your accuracy, and see how many positives your model actually caught.
- **B08:** Why accuracy isn't enough. I'm Liam, in for Kumar Karthik.

## Remotion props (key fields)
- **B00 ClaudeComposerAsk:** greeting "Shalom, Liam"; segment "Beyond Accuracy"; output: "95% can mean catching zero" / "Report sensitivity and specificity" / "Sweep the threshold: ROC".
- **B01 BrutalistHesitantWriter:** text "A 95%\naccuracy is\nalways\nenough."; trigger "always" → "not"; mono 245, lineSpacing 0.9, seed "accuracy-bluf".
- **B06 ClaudeVerdictArtifact:** title "Beyond Accuracy"; heading "Count the misses"; 6 lines as in beat_sheet.json.
- **B07 ClaudeComposerAsk:** "Your turn."; `/show the confusion matrix for my classifier, not just accuracy`.
- **B08 ClaudeTitleOutro:** title "Why Accuracy Isn't Enough"; slug accuracy-not-enough.

## Manim computation (scenes.py)
- Scores: numpy seed 11; 950 clean ~ N(0,1), 50 contaminated ~ N(2,1). Flag if score ≥ threshold.
- B03: threshold 1.0. B04: thresholds 1.0, 2.5, 0.5. B05: ROC over all distinct thresholds; AUC by trapezoid rule; precision at threshold 1.0.
- B02: exact 100-sample illustration (5 positives at fixed grid positions).
