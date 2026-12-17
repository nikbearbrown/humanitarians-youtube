# SHOTLIST — Dropout, Training With Missing Pieces

| Beat | Act | Lane | Component / scene | Shot type × source | Fill |
|---|---|---|---|---|---|
| B00 | ASK | Remotion | `ClaudeComposerAsk` (Hello, Liam), with three result lines | GRAPHIC × remotion | machine |
| B01 | BLUF | Remotion | `BrutalistHesitantWriter`: "makes a network worse" → "helps a network generalize" | GRAPHIC × remotion | machine |
| B02 | FRAMEWORK | Manim | `B02_TooBig`: a drawn network beside 20 noisy points and its swinging fit; train 0.0063, test 0.58 | GRAPHIC × own | machine |
| B03 | MECHANISM | Manim | `B03_CoinFlips`: six recorded dropout masks switch a different half of the neurons off each step | GRAPHIC × own | machine |
| B04 | MECHANISM | Manim | `B04_Bookkeeping`: MathTex out = m·h/(1 − p) with spotlights; 1.6-or-0 tiles; running mean → 0.8 | GRAPHIC × own | machine |
| B05 | WORKED_EXAMPLE | Manim | `B05_WithDropout`: the two fits side by side, then 10 paired results with medians 0.106 → 0.069 | GRAPHIC × own | machine |
| B06 | MECHANISM | Manim | `B06_ManyNetworks`: five thinned networks, their average and the full network nearly on it | GRAPHIC × own | machine |
| B07 | FALSIFIABILITY | Manim | `B07_HowMuch`: train and test error across dropout rates 0–0.9; p = 0.9 breaks upward | GRAPHIC × own | machine |
| BVDT | VERDICT | Remotion | `ClaudeVerdictArtifact`, six lines | GRAPHIC × remotion | machine |
| BHTF | YOUR_TURN | Remotion | `ClaudeComposerAsk` (Your turn.), prompt plus three check lines | GRAPHIC × remotion | machine |
| BOUT | OUTRO | Remotion | `ClaudeTitleOutro` (locked) | GRAPHIC × remotion | machine |

The pantry is empty by design: every visual is computed (EXECUTABLE-EVIDENCE.md). There are no stills and no AI footage.

**Motion languages** (budget: no single one in more than about 40% of beats):
- Type-on: B00, BHTF.
- Hesitant type: B01.
- Network plus fit draw-on: B02.
- Mask flicker over steps: B03.
- Spotlight walk plus running counter: B04.
- Side-by-side fits, then paired dots landing: B05.
- Curves converging: B06.
- Sweep dots landing: B07.
- Artifact-in: BVDT.
- Outro: BOUT.

**Library-first (GATE L).** The body beats are bespoke data plots driven by `evidence.json`, the same lane as the series' earlier films (Manim with the house chassis). The bookends use the registered Claude compositions.
