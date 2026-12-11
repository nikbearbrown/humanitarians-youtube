# PROMPTS — enhancement-factor

No generative image or video models were used. Every frame is rendered from code: Remotion components with the props below, and Manim scenes in `scenes.py`. Narration is Kokoro TTS (voice `am_liam`) reading `narration_text` verbatim.

## Narration (verbatim, per beat)
- **B00:** Zdravo. I'm Liam, in for Kumar Karthik. One paper reports a SERS enhancement factor of a million. Another reports ten billion, on a similar substrate. Is one of them wrong? Not necessarily. They may simply be counting differently. So what is an enhancement factor, really?
- **B01:** An enhancement factor isn't something you simply measure. It's something you estimate, built on assumptions you need to state.
- **B02:** An enhancement factor is a ratio. Take the SERS signal per molecule, and divide it by the normal Raman signal per molecule. The two intensities come straight off the spectrometer. The two molecule counts don't. They're estimates, and the hardest one is the number of molecules actually sitting on the enhancing surface.
- **B03:** Watch what one assumption does. Keep the spectra fixed: these illustrative numbers never change. Count every molecule you dropped on the spot, and the enhancement factor is about five thousand. Count only a monolayer on the metal, and it's five hundred thousand. Count only the molecules in hot spots, and it's fifty million. Same data, four orders of magnitude apart.
- **B04:** It gets worse, because there's more than one enhancement factor. The substrate EF averages over the surface. The analytical EF skips the molecule count and compares signal per concentration. The single-molecule EF describes one molecule at one spot. Typical averages run from ten to the four to ten to the six. Single-molecule maxima reach about ten to the ten. Papers quote anything from ten to the four to ten to the fourteen.
- **B05:** Here's the verdict. An enhancement factor is only as good as its molecule count and its definition. So state which EF you mean, how you counted the molecules, and your excitation wavelength. And never compare an average with a maximum.
- **B06:** Your turn. Find the enhancement factor you last reported, and write down exactly how its molecule count was estimated.
- **B07:** The enhancement factor: SERS's slipperiest number. I'm Liam, in for Kumar Karthik.

## Remotion props (key fields)
- **B00 ClaudeComposerAsk:** greeting "Zdravo, Liam"; segment "The Slippery EF"; output: "EF = signal per molecule, SERS vs normal" / "The molecule count is an estimate" / "Several definitions, very different sizes".
- **B01 BrutalistHesitantWriter:** text "An EF is\nsomething\nyou\nmeasure."; trigger "measure" → "estimate."; mono 245, lineSpacing 0.9, seed "ef-bluf".
- **B05 ClaudeVerdictArtifact:** title "Enhancement Factor"; heading "State your count, name your EF"; 6 lines as in beat_sheet.json.
- **B06 ClaudeComposerAsk:** "Your turn."; `/check how my EF's surface molecule count was estimated`.
- **B07 ClaudeTitleOutro:** title "The Enhancement Factor: SERS's Slipperiest Number"; slug enhancement-factor.

## Manim computation (scenes.py)
- B03: EF = (I_SERS/N_SERS)/(I_RS/N_RS) with I_SERS 50,000, I_RS 2,000, N_RS 2×10¹⁰, N_SERS ∈ {10⁸, 10⁶, 10⁴} (illustrative).
- B04: log-axis positions at Le Ru et al. (2007) ranges: average 10⁴–10⁶, max SMEF ~10¹⁰, quoted 10⁴–10¹⁴.
