# SHOTLIST - week12 (Dec 07) (Native-Appearance Emulation)

8 beats. Landscape 3840x2160 master, composed at 1920x1080 and rendered at scale 2.

| Beat | Renderable pattern | What lands on screen |
|---|---|---|
| B00 | `ClaudeComposerAsk` | The report question: whether the composite-to-native attention gap is a rendering mismatch that can be modeled. |
| B01 | `BrutalistHesitantWriter` | Corrects an attack overclaim to a render-calibration claim and holds the boundary. |
| B02 | `SkillTeardownPipeline` | Native calibration renders, affine color fit, masked spatial blur, and the four-view gate. |
| B03 | `ClaudeDefinitions` | Defines patch-token attention mass, patch RGB MAE, and grid-mask IoU. |
| B04 | `ExecutedData` | Color-grid error `21.45 -> 8.42`, structured residuals, and frozen-patch `58.32 -> 25.39`. |
| B05 | `ClaudeVerdictArtifact` | Frozen-patch gap `0.0091`, `run_003` native mean `0.3647`, emulator gap `0.1568` vs raw `0.0124`, with the non-attack boundary. |
| B06 | `ClaudeComposerAsk` | The diagnosis-first plan: residual analysis, calibration-only refit, four-view gate before retraining. |
| B07 | `TitleRestateOutro` | The report title and Physical AI descriptor. |

All selected patterns were checked with `./art scenes --check`; each is `RENDERABLE 16:9`. `TitleRestateOutro` is the brand-agnostic Claude-style outro selected for this fellow report (`ClaudeTitleOutro` is locked to `@NikBearBrown`).
