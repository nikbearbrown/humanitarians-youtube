# SHOTLIST — It Only Happens At Scale

Week ending 2026-12-25 · `ai-` track · 8 beats · master 16:9 3840×2160.

SHOW authored before narration. Durations are the measured Kokoro `am_onyx`
MP3s — the master clock.

| # | Act | Scene | Audio | What the viewer WATCHES |
|---|---|---|---|---|
| B00 | ASK | `ClaudeComposerAsk` | 21.29s | Greeting (`Moi, Jainil`) · the question types in · two output lines answer it |
| B01 | BLUF | `BrutalistHesitantWriter` | 12.57s (+0.8 lead) | Types **fine**, deletes it, types **untested** |
| B02 | SETUP | `ClaudeBarChart` | 19.86s | Five bars climbing 1.0% → 95.0% as the test grows |
| B03 | BODY | `PairedBars` | 26.96s | A constant terracotta bar at 40; the ink bar beside it barely exists |
| B04 | BODY | `CardSet` | 30.93s | **What you ran** vs **What you ruled out** |
| B05 | LAND | `StageRail` | 29.43s | Name the rate · size the test · or report the bound |
| B06 | HANDOFF | `ClaudeComposerAsk` | 21.70s | The prompt to paste: divide three by your row count |
| B07 | OUTRO | `HaiTitleOutro` | 3.75s | Title restate · `@HumanitariansAI` |

**Total 166.5s + 0.8s lead = 167.3s — 2:47.3.** Master minimum 2:00 ✓ ·
Short cap 3:00 ✓. The Short is the same length as the master: this channel's
Shorts carry **no appended endcard**, so both cuts end on B07.

## The spine

Cold open → BLUF → can the test even see it → why it reads as "at scale" →
**what a clean run actually proves** → what to do → handoff → outro.

## B04 is the reel

B02 and B03 build a feeling that the problem is just arithmetic about
sample size. B04 turns it into an accusation about evidence.

You ran a thousand rows. Zero failures. The strongest claim that supports, at
95% confidence, is **no worse than 1 in 334** — because zero out of a
thousand is a perfectly ordinary outcome for a defect that common. And 1 in
334, across 400,000 rows a week, is **about 1,200 failures**.

A clean test run is compatible with twelve hundred failures a week. That is
the rule of three, it is one line of arithmetic, and almost nobody runs it.

## B01's word swap

**fine** → **untested**. "The test came back clean, so the code is untested."
The sentence is the whole argument: a green run cannot tell a rare defect
from no defect. Single word, so the trigger fires (A11).

## B03 is supposed to look lopsided

The test column runs 0.01 to 3.0 against a constant 40 in production. For the
first rows the ink bar is a sliver. That is not a layout failure — it is the
beat. The caption carries the meaning: *"Nothing about the defect changed.
Only how many rows walked past it."*

## Staying off the 2026-09-18 reel

That reel was precision and recall on a rare positive class. This one is
detection by sampling. No classifier appears, nothing is trained, and the
`RareEventGrid` component — which would have drawn the base-rate picture —
was deliberately declined. See `PROMPTS.md`.

## Accent discipline

One terracotta moment per beat: B01 the replaced word · B02 the 1,000-row bar
· B03 the production bar that never moves · B04 the **What you ruled out**
card · B05 the third stage · B06 the armed send · B07 the period.

## Fill (GATE V)

All components at counts they have shipped at before. B01 and B07 carry
`qc.sparse` waivers, as on every prior reel. The Short is built with
`--no-endcard`, so there is no appended card to waive.
