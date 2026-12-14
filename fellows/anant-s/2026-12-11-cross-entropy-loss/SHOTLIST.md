# SHOTLIST — Cross-Entropy Loss, How a Model Gets Graded

| Beat | Act | Lane | Component / scene | Shot type × source | Fill |
|---|---|---|---|---|---|
| B00 | ASK | Remotion | `ClaudeComposerAsk` (Hello, Liam), with three result lines | GRAPHIC × remotion | machine |
| B01 | BLUF | Remotion | `BrutalistHesitantWriter`: "on right or wrong" → "on its bet on the truth" | GRAPHIC × remotion | machine |
| B02 | FRAMEWORK | Manim | `B02_OneQuestion`: "The cat sat on the …", three probability bars, right answer tagged, wrong bars dimmed | GRAPHIC × own | machine |
| B03 | FRAMEWORK | Manim | `B03_TheCost`: MathTex L = −ln p with box spotlights, its curve, worked −ln 0.7 = 0.357 | GRAPHIC × own | machine |
| B04 | WORKED_EXAMPLE | Manim | `B04_ThreeAnswers`: −ln p curve, three answers ride to 0.9 / 1/3 / 0.01, losses and × 44 | GRAPHIC × own | machine |
| B05 | MECHANISM | Manim | `B05_WhyTheLog`: −ln p vs squared error (≤ 2), then slope arrows 0.99 vs 0.039 on a confidently wrong model | GRAPHIC × own | machine |
| B06 | WORKED_EXAMPLE | Manim | `B06_TrainingRun`: 150 points in 3 clusters, loss curve from ln 3, accuracy plateau at step 24 | GRAPHIC × own | machine |
| B07 | FALSIFIABILITY | Manim | `B07_OneWrongLabel`: the surest point relabelled; one 11.2 bar vs a stack of 181 typical points; 18% ring | GRAPHIC × own | machine |
| BVDT | VERDICT | Remotion | `ClaudeVerdictArtifact`, six lines | GRAPHIC × remotion | machine |
| BHTF | YOUR_TURN | Remotion | `ClaudeComposerAsk` (Your turn.), prompt plus three check lines | GRAPHIC × remotion | machine |
| BOUT | OUTRO | Remotion | `ClaudeTitleOutro` (locked) | GRAPHIC × remotion | machine |

The pantry is empty by design: every visual is computed (EXECUTABLE-EVIDENCE.md). There are no stills and no AI footage.

**Motion languages** (budget: no single one in more than about 40% of beats):
- Type-on: B00, BHTF.
- Hesitant type: B01.
- Bars growing: B02.
- Spotlight walk: B03.
- Dots riding a curve: B04.
- Split curves plus side-by-side arrows: B05.
- Curves drawing over steps: B06.
- Bar vs stack build: B07.
- Artifact-in: BVDT.
- Outro: BOUT.

**Library-first (GATE L).** The body beats are bespoke data plots driven by `evidence.json`, the same lane as the series' earlier films (Manim with the house chassis). The bookends use the registered Claude compositions.
