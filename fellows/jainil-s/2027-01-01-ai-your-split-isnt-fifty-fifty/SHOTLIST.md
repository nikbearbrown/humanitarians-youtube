# SHOTLIST — Your Split Isn't Fifty-Fifty

Week ending 2027-01-01 · `ai-` track · 8 beats · master 16:9 3840×2160.

SHOW authored before narration. Durations are the measured Kokoro `am_onyx`
MP3s — the master clock.

| # | Act | Scene | Audio | What the viewer WATCHES |
|---|---|---|---|---|
| B00 | ASK | `ClaudeComposerAsk` | 21.42s | Greeting (`Sveiki, Jainil`) · 50.3 to 49.7, plus thirteen percent, ship it? |
| B01 | BLUF | `BrutalistHesitantWriter` | 14.87s (+0.8 lead) | Types **new**, deletes it, types **identical** |
| B02 | SETUP | `ClaudeBarChart` | ~21s | Three bars: 75.2% → 28.5% → 0.0% |
| B03 | BODY | `ClaudeBarChart` | 28.67s | Three bars: expected 50, salted 50.0, unsalted at double |
| B04 | BODY | `CardSet` | 31.82s | **Fresh salt** vs **Same split as last time** |
| B05 | LAND | `StageRail` | ~22s | Salt the hash · check overlap · expect imbalance |
| B06 | HANDOFF | `ClaudeComposerAsk` | 21.16s | Check your own overlap |
| B07 | OUTRO | `HaiTitleOutro` | 3.82s | Title restate · `@HumanitariansAI` |

**Total 162.3s — 2:42.3.** Master minimum 2:00 ✓ · Short cap 3:00 ✓, with
17.7s of margin.

The first cut came in at **2:59.8** against that 3:00 cap. Two-tenths of a
second is not margin, so B02 and B05 were tightened and re-voiced. Nothing
was cut from the argument; the same claims are made in fewer words.

## The spine

Cold open → BLUF → the check everyone runs → the check nobody runs → what it
costs → what to do → handoff → outro.

## B01 carries the whole reel

**new** → **identical**. *"Every experiment you run gets an identical
split."* If the hash only ever sees the user id, it cannot know which
experiment it is for, so the same people land in treatment forever. One word,
so the trigger fires (A11).

## B03 is the measurement that should not be possible to get wrong

Salted: 50.0% of users share an arm across two experiments, which is what
independence looks like. Unsalted: **100.0%**. Not ninety-eight, not a
near-miss — every single user, by construction, because the hash input never
changed.

## B04 is why it matters

Experiment one leaves a +8% lift on its treatment group. Experiment two's
real effect is +5%. Reuse the split and you measure **+13.37%**, which is
**2.7×** the truth, because your treatment group is the group already ahead.

The caption is the part that should worry people: *"Nothing about the split
looks wrong. The sizes still match."* Every health check you have passes.

The +8% carryover is **stipulated**, and the narration says "say experiment
one left a lasting eight percent lift" rather than presenting it as measured.
The direction of the bias is structural; the size is whatever yours is.

## B05 accents the first stage

Unusual for this series. The list descends in importance rather than
ascending: the fix for the expensive failure is the cheapest item on it, a
string concatenation. `activeNote` says exactly that.

## Accent discipline

One terracotta moment per beat: B01 the replaced word · B02 the 1,000-user
bar · B03 the unsalted bar at double · B04 the **Same split** card · B05 the
first stage · B06 the armed send · B07 the period.

## Fill (GATE V)

`ClaudeBarChart` at three (twice), `CardSet` at two, `StageRail` at three —
every count proven. B03 was first built as `PairedBars` at two rows, which
filled 42% against a 55% floor and was refused; see `PROMPTS.md`. B01 and B07
carry `qc.sparse` waivers.
