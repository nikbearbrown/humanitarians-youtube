# PROMPTS — Your Unique Count Is A Guess

Week ending 2027-01-01 · `ai-` track · **first of three explainers.**

Deterministic Remotion scenes throughout. No image prompts, no stills, no
human-supplied media. Cost $0.00.

| # | Composition | Props from |
|---|---|---|
| B00 | `ClaudeComposerAsk` | authored · two figures from `growth` |
| B01 | `BrutalistHesitantWriter` | authored · `seed: ai-your-unique-count-is-a-guess-b01` |
| B02 | `ClaudeBarChart` | `levels[*].rel_error_pct`, absolute |
| B03 | `DigitDiff` | `determinism` |
| B04 | `DistributionShape` | `growth.histogram` |
| B05 | `StageRail` | authored · caption from `memory` |
| B06 | `ClaudeComposerAsk` | authored |
| B07 | `HaiTitleOutro` | authored |

**Zero new components**, and two used here for the first time by me.

## GATE L — one hit taken, one declined

**`DigitDiff` taken.** Documented as "two numbers that should be identical,
with the exact character where they stop agreeing picked out". That is
precisely the exact-versus-estimate beat: 250,000 against 246,669, aligned in
mono so the eye lands on where they part.

**`SettlingBar` declined.** It looked like a fit for the determinism beat —
repeated readings of one measurement. Reading its header showed the opposite
semantics: "ONE measurement, redrawn as it settles… the value you read on day
1 is not the value that day ends up having". That is the 2026-09-18 revision
argument. This reel's claim is that the number **never** changes. Same
mistake shape as `RareEventGrid` on 2026-12-25 — a component whose picture
fits and whose argument does not.

Declining is not a PUNT. Nothing is missing from the library, so nothing goes
to `TEMPLATE-MISSES.md`.

## `DistributionShape` needed data the evidence did not emit

The component takes a `curve` of normalised heights plus `markFrom`/`markTo`
as **fractions of plot width** (read from the source, not assumed). The
evidence script originally emitted only summary statistics for the growth
experiment, so it was extended to emit a 28-bin histogram over a fixed
−1.5% to +3.5% domain, plus the fraction where zero falls.

Trials were raised from 120 to 240 at the same time, so the silhouette is not
drawn from three samples a bin.

## Data reconciliation

`build_sheet.py` derives every numeric prop from `distinct_results.json` at
build time. Prose figures read back by hand separately — that pass is what
caught the B04 overstatement recorded in `FACTCHECK.md`.

## Prop preflight

```bash
python3 runtime/scripts/check_props.py <reel>
```

Clean on the first pass, including the two components new to this reel. Both
`ClaudeComposerAsk` beats set `folderLabel` explicitly (A30).

## Component item counts — checked, not assumed

| Component | This reel | Schema / history |
|---|---|---|
| `ClaudeBarChart` | 4 bars | shipped at 2–7 |
| `DigitDiff` | 2 rows | schema is `.length(2)`, exactly two |
| `DistributionShape` | 28-point curve, 4 stats | schema allows 4–80 curve, max 4 stats |
| `StageRail` | 3 stages | shipped at 3, 4 |

`DistributionShape`'s `stats` array is at its **maximum** of four. A fifth
would be silently dropped by the schema rather than rejected, so the count is
deliberate rather than incidental.

## One beat was re-recorded after the first render

B04's narration originally ended "bigger than the change" where the measured
spread is the same size as the change. Caught in the prose pass, corrected,
re-voiced and re-rendered before any cut was delivered. Recorded in
`FACTCHECK.md` rather than silently fixed.

## Render

```bash
ART_CONCURRENCY=6 python3 runtime/scripts/remotion_scenes.py <reel>
python3 runtime/scripts/compile.py <reel> --height 2160 --out <reel>
python3 runtime/qc/final_frame_check.py <reel> --mp4 <reel>/<slug>.mp4
```

`--height 2160` is not optional (A20). **All four GATE F documents before the
first compile** — this reel's first compile was refused for a missing
SHOTLIST, which is the gate working. Deleting a beat's media file is what
forces a re-render; clearing the provenance stamp alone is not enough. The
Short is built `--no-endcard` (A31).
