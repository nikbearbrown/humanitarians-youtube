# SHOTLIST - week13 (Dec 14) (Attention-Transfer Recovery)

8 beats. Landscape 3840x2160 master, composed at 1920x1080 and rendered at scale 2.

| Beat | Renderable pattern | What lands on screen |
|---|---|---|
| B00 | `ClaudeComposerAsk` | The report question: why the learned patch missed native attention before, and how closely the corrected emulator tracks it now. |
| B01 | `BrutalistHesitantWriter` | Corrects "The patch cracks the attack" to "The patch passes the gate" and holds the no-rollout boundary. |
| B02 | `SkillTeardownPipeline` | Residual diagnosis, principal-point `112.0 -> 111.5` fix, texture minification, and the four-view gate now tracking native attention. |
| B03 | `ClaudeDefinitions` | Defines patch-token attention mass, patch RGB MAE, and grid-mask IoU. |
| B04 | `ExecutedData` | Corrected calibration fit `2.09`, held-out emulator RGB MAE values, and grid-mask IoU `1.0` with 12 cells. |
| B05 | `ClaudeVerdictArtifact` | Previously missed native transfer; now emulator `0.5458` vs native `0.4971`, gap `0.0487` vs raw `0.1242`; gate `9/9` and `3/3`; still below `0.80`. |
| B06 | `ClaudeComposerAsk` | Next step: optimize the patch toward `0.80` native attention with `run_006` setup (600 steps, LR `0.03 -> 0.002`, accumulation `4`, clipping `1.0`, validation every `25`), not trained yet. |
| B07 | `TitleRestateOutro` | The report title and Physical AI descriptor. |

All selected patterns were checked with `./art scenes --check`; each is `RENDERABLE 16:9`. `TitleRestateOutro` is the brand-agnostic Claude-style outro selected for this fellow report (`ClaudeTitleOutro` is locked to `@NikBearBrown`).
