# PROMPTS — Your Model Can't Beat Your Labels

Week ending 2026-12-18 · `ai-` track.

Deterministic Remotion scenes throughout. No image prompts, no stills, no
human-supplied media. Cost $0.00.

| # | Composition | Props from |
|---|---|---|
| B00 | `ClaudeComposerAsk` | authored · one figure from `ceiling[0.05]` |
| B01 | `BrutalistHesitantWriter` | authored · `seed: ai-cant-beat-your-labels-b01` |
| B02 | `ClaudeBarChart` | `label_noise_results.json` → `ceiling[*].closed_form` |
| B03 | `PairedBars` | `sweep[*]` — ceiling vs clean-label accuracy |
| B04 | `DoubleDescentCurve` | `memorisation.curve` — two series, 12 points each |
| B05 | `StageRail` | authored |
| B06 | `ClaudeComposerAsk` | authored |
| B07 | `HaiTitleOutro` | authored |

**Zero new components.**

## Data reconciliation

`build_sheet.py` *is* the reconciliation pass. Every numeric prop is computed
from `label_noise_results.json` at build time rather than typed and checked
afterwards, so the two cannot drift. A separate script re-reads the finished
sheet and compares all 34 numeric props against the results file: PASS.

Prose figures were read back by hand as a separate pass, because the numeric
check is structurally blind to numbers inside sentences. That pass caught one
mismatch: the narration said "seventeen and a half points" where the caption
and the results file say **17.7**. Fixed before audio generation.

## GATE L — what the library already had

`./art scenes "two lines over training time crossing, one rising one falling"`
returned `DoubleDescentCurve` as a lead. Reading its props confirmed it is a
**generic two-series curve**: `points`, `trainPoints`, `thresholdX`, `refY`,
and every label — title, axis labels, series labels, callouts, caption — is a
prop with a default. No subject text is baked in (the failure mode `WantQuote`
had in X14).

So it is reused as-is. The topic it was first written for was double descent,
on 2026-10-09; nothing about that reel comes along with the component. This is
the library working as intended: a PUNT here would have been a new component
nobody needed.

## Component item counts — checked, not assumed

| Component | This reel | Previously shipped at |
|---|---|---|
| `ClaudeBarChart` | 5 bars | 2, 3, 4, 5, 6, 7 |
| `PairedBars` | 5 rows | 4, 5, 6 |
| `StageRail` | 3 stages | 3, 4 |
| `DoubleDescentCurve` | 12 + 12 points | schema allows 3–60 |

All inside ranges the components have rendered at before. That family of
components has hardcoded per-item dimensions and has refused three compiles
over it (A16, A21, A25, A26), so the counts are checked against history rather
than guessed.

## B04's one deliberate presentation choice

The x-axis stops at **4,000 steps**, not 30,000. The curve is flat from there
(76.28% → 76.13%), and a linear axis to 30,000 would squeeze the entire
argument into the left-hand eighth of the plot. The caption states the
truncation and the narration says the model "stays there all the way out to
thirty thousand", so nothing is hidden by the crop.

`logY` is set `false`. The component defaults it to `true` for error curves;
these are percentages and must be linear.

## Render

```bash
ART_CONCURRENCY=6 python3 runtime/scripts/remotion_scenes.py <reel>
python3 runtime/scripts/compile.py <reel> --height 2160 --out <reel>
python3 runtime/qc/final_frame_check.py <reel> --mp4 <reel>/<slug>.mp4
```

Concurrency 6 on the author's instruction, reset to stock afterwards.
`--height 2160` is not optional (A20). Chain commands (A23). All four GATE F
documents before the first compile. Never edit a beat sheet while its render
is in flight (A27). After an interrupted session, count build processes before
compiling (A28). The Short's endcard now carries its own `qc.sparse` waiver
and renders at delivery size (X16, X17).
