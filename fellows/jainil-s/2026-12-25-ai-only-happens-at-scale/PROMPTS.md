# PROMPTS — It Only Happens At Scale

Week ending 2026-12-25 · `ai-` track.

Deterministic Remotion scenes throughout. No image prompts, no stills, no
human-supplied media. Cost $0.00.

| # | Composition | Props from |
|---|---|---|
| B00 | `ClaudeComposerAsk` | authored · one figure from `detection[1000]` |
| B01 | `BrutalistHesitantWriter` | authored · `seed: ai-only-happens-at-scale-b01` |
| B02 | `ClaudeBarChart` | `detection[*].closed_form` |
| B03 | `PairedBars` | `scale_gap[*]` |
| B04 | `CardSet` | `rule_of_three[1000]` |
| B05 | `StageRail` | authored |
| B06 | `ClaudeComposerAsk` | authored |
| B07 | `HaiTitleOutro` | authored |

**Zero new components.**

## GATE L — a library hit that was declined

`./art scenes "a grid of rows where a rare defect occurs in only a few,
sample size vs detection"` returned **`RareEventGrid`** as its top landscape
hit, and it is a genuinely good component: a population of cells with a
handful marked, exactly the picture this subject suggests.

It was **not used.** Its props are `truePositives` and `falsePositives`, and
its documented purpose is *"the whole base-rate argument in one picture: the
false alarms visibly swamp the real case."* That is the 2026-09-18 reel's
argument. This reel has no classifier, no false positives and no base-rate
claim; wiring it to that component would have dragged the old framing in
visually even though the narration never makes it.

A library hit is a lead, not an instruction. Declining one because it carries
the wrong argument is a different thing from a PUNT — nothing is missing from
the library, so nothing is logged to `TEMPLATE-MISSES.md`.

## Data reconciliation

`build_sheet.py` *is* the reconciliation pass — every numeric prop is derived
from `rare_event_results.json` at build time rather than typed and checked
afterwards. Verified again after the fact against the finished sheet: PASS.

Prose figures were read back by hand separately, because the numeric check
cannot see numbers inside sentences.

## Prop preflight — run before the render, not after

```bash
python3 runtime/scripts/check_props.py <reel>
```

Clean on the first pass this week. Last week the same check found five errors
in two reels that had **already rendered and already passed GATE V**, because
zod strips unknown prop keys silently and the beats came out well-composed
with a third of the writing missing (A29). It also catches a prop left at a
default that is somebody else's `@handle` (A30) — both `ClaudeComposerAsk`
beats here set `folderLabel` explicitly.

## Component item counts — checked, not assumed

| Component | This reel | Previously shipped at |
|---|---|---|
| `ClaudeBarChart` | 5 bars | 2–7 |
| `PairedBars` | 5 rows | 4, 5, 6 |
| `CardSet` | 2 cards | 2, 3 |
| `StageRail` | 3 stages | 3, 4 |

All inside ranges these components have rendered at before (A16, A21, A25,
A26 are all that family).

## B03's bars are deliberately unreadable on one side

The `a` series runs 0.01 to 3.0; the `b` series is a constant 40. At that
ratio the ink bar is invisible against the terracotta for the first rows, and
**that is the point of the beat** — the test column is not small, it is
effectively zero. The caption carries the meaning for anyone who cannot read
a one-pixel bar.

## Render

```bash
ART_CONCURRENCY=6 python3 runtime/scripts/remotion_scenes.py <reel>
python3 runtime/scripts/compile.py <reel> --height 2160 --out <reel>
python3 runtime/qc/final_frame_check.py <reel> --mp4 <reel>/<slug>.mp4
```

Concurrency 6 on the author's standing preference for this run; reset to
stock afterwards. `--height 2160` is not optional (A20). All four GATE F
documents before the first compile. Never edit a beat sheet while its render
is in flight (A27).

**The Short is built with `--no-endcard`.** This channel's Shorts end on the
outro beat, not on an appended silent card. See A31.
