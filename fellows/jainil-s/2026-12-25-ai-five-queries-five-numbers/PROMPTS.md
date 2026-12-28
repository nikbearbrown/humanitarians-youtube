# PROMPTS — Five Queries, Five Numbers

Week ending 2026-12-25 · `ai-` track · **second explainer of the week.**

Deterministic Remotion scenes throughout. No image prompts, no stills, no
human-supplied media. Cost $0.00.

| # | Composition | Props from |
|---|---|---|
| B00 | `ClaudeComposerAsk` | authored · two figures from `answers` |
| B01 | `BrutalistHesitantWriter` | authored · `seed: ai-five-queries-five-numbers-b01` |
| B02 | `ClaudeBarChart` | `answers[*].value`, sorted ascending |
| B03 | `PairedBars` | `answers` — each variant against the Q1 baseline |
| B04 | `CardSet` | `cost_of_each_decision` + `table_facts` |
| B05 | `StageRail` | authored |
| B06 | `ClaudeComposerAsk` | authored |
| B07 | `HaiTitleOutro` | authored |

**Zero new components.**

## Why there are two explainers this week

The pipeline work is blocked, so Jainil added a second explainer rather than
losing the week. He chose this topic from three vetted options; the other two
(calibration, birthday collisions) stay on the list.

## Data reconciliation

`build_sheet.py` derives every numeric prop from `query_spread_results.json`
at build time. Verified again afterwards against the finished sheet: PASS for
both B02's five bars and B03's four row pairs.

Prose figures read back by hand separately.

## Prop preflight

```bash
python3 runtime/scripts/check_props.py <reel>
```

Clean on the first pass. Both `ClaudeComposerAsk` beats set `folderLabel`
explicitly (A30).

## Component item counts — checked, not assumed

| Component | This reel | Previously shipped at |
|---|---|---|
| `ClaudeBarChart` | 5 bars | 2–7 |
| `PairedBars` | 4 rows | 4, 5, 6 |
| `CardSet` | 2 cards | 2, 3 |
| `StageRail` | 4 stages | 3, 4 |

## B02 is sorted ascending, on purpose

The five answers are drawn smallest to largest rather than in query order.
Query order would bury the point; ascending order makes the order-lines bar
visibly leave the group, which is the shape of the argument.

The y-axis is **not** zero-suppressed. Four of the five answers sit between
91k and 102k, so a truncated axis would exaggerate their differences — and
those differences are precisely what the reel goes on to call arguments
rather than answers.

## B03's first row is supposed to look like one bar

Calendar: 99,516 against 99,479. At this scale the two bars are
indistinguishable, and that **is** the finding. The caption carries it:
*"Three of these are arguments. One of them is the answer."*

## B04 labels an untested claim as untested

The right-hand card and the narration both say the calendar effect cancels
*on this table*, because orders are uniform in time, and that a month-end
spike would break it. **That second part was not measured.** The narration
says so explicitly — "measure it rather than take my word for it" — rather
than letting a reasoned guess sit next to four measured figures without a
label.

## Short

`--no-endcard`, per this channel's standing practice (A31). The Short ends
on B07 and runs the same length as the master.

## Render

```bash
ART_CONCURRENCY=6 python3 runtime/scripts/remotion_scenes.py <reel>
python3 runtime/scripts/compile.py <reel> --height 2160 --out <reel>
python3 runtime/qc/final_frame_check.py <reel> --mp4 <reel>/<slug>.mp4
```

`--height 2160` is not optional (A20). All four GATE F documents before the
first compile. Never edit a beat sheet while its render is in flight (A27).
