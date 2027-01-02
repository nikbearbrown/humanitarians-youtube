# SHOTLIST — Your Unique Count Is A Guess

Week ending 2027-01-01 · `ai-` track · 8 beats · master 16:9 3840×2160.

SHOW authored before narration. Durations are the measured Kokoro `am_onyx`
MP3s — the master clock.

| # | Act | Scene | Audio | What the viewer WATCHES |
|---|---|---|---|---|
| B00 | ASK | `ClaudeComposerAsk` | 21.40s | Greeting (`Goddag, Jainil`) · yesterday 50,000, today 50,500 |
| B01 | BLUF | `BrutalistHesitantWriter` | 14.43s (+0.8 lead) | Types **measurement**, deletes it, types **estimate** |
| B02 | SETUP | `ClaudeBarChart` | 21.56s | Four bars, every one under one percent |
| B03 | BODY | `DigitDiff` | 25.75s | 250,000 against 246,669, aligned in mono, diverging digits in terracotta |
| B04 | BODY | `DistributionShape` | 34.58s | The growth distribution, the decline region filled terracotta |
| B05 | LAND | `StageRail` | 25.55s | Find out if it is exact · ask for exact on small slices · never report a small delta |
| B06 | HANDOFF | `ClaudeComposerAsk` | 26.34s | Run your own count twice |
| B07 | OUTRO | `HaiTitleOutro` | 3.65s | Title restate · `@HumanitariansAI` |

**Total ~173.3s + 0.8s lead — about 2:54.** Master minimum 2:00 ✓ · Short cap
3:00 ✓. The Short carries no endcard, so both cuts are the same length.

## The spine

Cold open → BLUF → the estimate is good → the error never moves → the
difference is noise → what to do → handoff → outro.

## B02 exists to be reassuring

Four bars, all under one percent, no accent. This is the only beat in the
reel that is not an argument — it is the concession. If the estimate were
bad, the reel would be trivial and nobody would need it. The narration says
so out loud: *"If the story ended here there would be no video."*

## B03 is the turn

`DigitDiff` puts 250,000 and 246,669 in mono, one above the other, with the
shared prefix in ink and everything from the first disagreeing digit in
terracotta. The gap is 3,331.

Then the caption does the work the picture cannot: *"Run the query five times
and you get that second number five times."* The estimate is a deterministic
function of the rows, so it is not a noisy reading that averages out over a
quarter of reporting. It is one fixed wrong answer attached to that day
forever.

## B04 is the reel

Two days, each estimated with that sub-one-percent error, subtracted. The
errors do not cancel, because the two days are different sets.

A true **+1.00%** move, measured **240** times, spreads from **−1.00% to
+3.59%**. The terracotta region is everything below zero: **13.8%** of the
time, a day that genuinely grew is reported as a decline.

The readout underneath carries the four numbers that matter, because a
silhouette alone would let a viewer estimate the shape and not the stakes.

## B01's word swap

**measurement** → **estimate**. One word, so the trigger fires (A11), and it
is the entire thesis: nobody told the analyst the query stopped counting.

## Honest about where this is pessimistic

The growth experiment uses **independent** user sets for the two days. Real
consecutive days overlap heavily, which correlates the two errors and would
make the real-world spread **narrower** than measured here. The mechanism and
the direction hold; the magnitude is the pessimistic case. Stated in
`FACTCHECK.md` and not on screen.

## Accent discipline

One terracotta moment per beat: B01 the replaced word · B02 none, by design ·
B03 the diverging digits · B04 the decline region · B05 the third stage · B06
the armed send · B07 the period.

## Fill (GATE V)

`ClaudeBarChart` at four, `DigitDiff` at its fixed two, `DistributionShape`
with a 28-point curve and four stats (its schema maximum), `StageRail` at
three. B01 and B07 carry `qc.sparse` waivers.
