# PROMPTS — Every Step Worked

Week ending 2026-12-11 · `ai-` track.

Deterministic Remotion scenes throughout. No image prompts, no stills, no
human-supplied media. Cost $0.00.

| # | Composition | Props from |
|---|---|---|
| B00 | `ClaudeComposerAsk` | authored |
| B01 | `BrutalistHesitantWriter` | authored · `seed: ai-every-step-worked-b01` |
| B02 | `ClaudeBarChart` | `reliability_results.json` → `collapse_at_99` |
| B03 | `CardSet` | `reliability_results.json` → `required` |
| B04 | `PairedBars` | `reliability_results.json` → `retries` |
| B05 | `StageRail` | authored |
| B06 | `ClaudeComposerAsk` | authored |
| B07 | `HaiTitleOutro` | authored |

**Zero new components.**

## Data reconciliation

Numeric props are rewritten from `reliability_results.json` before rendering;
all matched on this build.

**Prose figures were then checked by hand as a separate pass**, and that pass
earned its keep: the cards and one narration line stated the required
reliabilities as flat ratios — "one failure in four hundred", "one in two
thousand" — where the exact figures are 1-in-390 and 1-in-1,950. The second
overstates by 2.5%, in the direction that makes the argument sound stronger.
Both now say "about". Recorded in `FACTCHECK.md`.

The numeric pass cannot see numbers inside sentences. That is the standing
lesson from 2026-11-13 and it keeps paying.

## B04's left-hand bar is deliberately constant

Every row shows the same 36.6% for "no retries", because the permanent share
only affects what a *retry* can recover — with no retries it is irrelevant by
construction. The repetition is the argument: the terracotta bar shrinks down
the stack until it meets a bar that never moved.

Same device as the training-serving skew reel, where the offline-test bar was
identical on every row.

## Component item counts

All at counts these components have shipped at before: `ClaudeBarChart` four
bars, `CardSet` two cards, `PairedBars` five rows with `total: null`,
`StageRail` three stages. Checked rather than assumed — a fixed per-item
dimension at an unfamiliar count is what caused A25 and A26.

## Render

```bash
ART_CONCURRENCY=6 python3 runtime/scripts/remotion_scenes.py <reel>
python3 runtime/scripts/compile.py <reel> --height 2160 --out <reel>
python3 runtime/qc/final_frame_check.py <reel> --mp4 <reel>/<slug>.mp4
```

Concurrency 6 on the author's instruction ("more concurrency"); reset to stock
afterwards. `--height 2160` is not optional (A20). Chain commands; never drive
a build from a scratchpad script (A23). Write all four GATE F documents before
the first compile. Never edit the beat sheet while a render for that reel is
in flight (A27). After any interrupted session, count the build processes
before compiling (A28).
