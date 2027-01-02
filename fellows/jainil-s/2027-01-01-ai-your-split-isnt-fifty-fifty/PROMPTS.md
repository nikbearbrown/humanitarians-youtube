# PROMPTS — Your Split Isn't Fifty-Fifty

Week ending 2027-01-01 · `ai-` track · **second of three explainers.**

Deterministic Remotion scenes throughout. No image prompts, no stills, no
human-supplied media. Cost $0.00.

| # | Composition | Props from |
|---|---|---|
| B00 | `ClaudeComposerAsk` | authored |
| B01 | `BrutalistHesitantWriter` | authored · `seed: ai-your-split-isnt-fifty-fifty-b01` |
| B02 | `ClaudeBarChart` | `imbalance[*].share_over_1pct` |
| B03 | `ClaudeBarChart` | `reuse` |
| B04 | `CardSet` | `carryover` |
| B05 | `StageRail` | authored |
| B06 | `ClaudeComposerAsk` | authored |
| B07 | `HaiTitleOutro` | authored |

**Zero new components.**

## B03 was `PairedBars` and had to be changed, and I predicted this wrongly

The beat was first authored as `PairedBars` with **two** rows — a count that
component had never shipped at. I noted the risk here before rendering and
then guessed the direction wrong:

> "with fewer rows each one gets more vertical space rather than less, so the
> failure mode that has bitten this component family before runs the other
> way here"

It does not. `PairedBars` keeps its row geometry fixed and leaves the rest of
the frame empty, so two rows filled **42%** of the safe area against a 55%
floor and GATE V refused the compile.

Rebuilt as `ClaudeBarChart` with three bars — expected, salted, unsalted —
which carries the same comparison, fills the frame, and puts the reference
value on the chart as a bar rather than as a second series. The accent sits
on the unsalted bar at double the reference.

**The lesson is the one this repo keeps relearning:** reasoning about a
component's layout from its props is a guess. The only way to know is to
render it, and GATE V is where that happens.

## Data reconciliation

`build_sheet.py` derives every numeric prop from `split_results.json` at
build time. Prose figures read back by hand separately.

## Prop preflight

Clean on the first pass. Both `ClaudeComposerAsk` beats set `folderLabel`
explicitly (A30).

## Component item counts — checked, not assumed

| Component | This reel | Shipped at |
|---|---|---|
| `ClaudeBarChart` | 3 bars | 2–7 |
| `ClaudeBarChart` | 3 bars at B03 | 2–7 |
| `CardSet` | 2 cards | 2, 3 |
| `StageRail` | 3 stages | 3, 4 |

Every count now proven. `PairedBars` at two rows was tried and refused — see
above.

## B05 accents the FIRST stage, which is unusual

`activeIndex: 0`. Every other reel in this series accents a later stage,
because the prescription usually builds toward its most important step.

Here the most important step is the first one, and it is also the cheapest:
salt the hash with the experiment id. The `activeNote` reads *"this one is a
string concatenation"*. Accenting the third stage would have implied the list
escalates in importance, and it does not — it descends.

## B02 is the concession, not the argument

Three bars showing that imbalance at low traffic is expected behaviour. The
reel's point is that this is the check everyone runs and it will not catch
the real problem. Accenting the 1,000-user bar marks where the noise is
worst, not where the bug is.

## Render

```bash
ART_CONCURRENCY=6 python3 runtime/scripts/remotion_scenes.py <reel>
python3 runtime/scripts/compile.py <reel> --height 2160 --out <reel>
python3 runtime/qc/final_frame_check.py <reel> --mp4 <reel>/<slug>.mp4
```

`--height 2160` is not optional (A20). All four GATE F documents before the
first compile. The Short is built `--no-endcard` (A31).
