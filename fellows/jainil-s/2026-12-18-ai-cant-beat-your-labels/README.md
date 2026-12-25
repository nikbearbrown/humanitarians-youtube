# Your Model Can't Beat Your Labels

**Track:** educational (STEM / AI) · **Week ending:** 2026-12-18

> Wrong labels do not just cost you accuracy. They cap what your evaluation
> can report, and then training to convergence drags the model down to meet
> that cap — after it already knew better.

Two cuts delivered separately: a 16:9 master at 3840×2160 (2:45) and a 9:16
Short at 2160×3840 (2:50). **No video files are in this repo** — this is the
record of how they were built and why each claim holds.

## The argument

### 1. The ceiling is on your measurement, not your model

If a share *e* of your **test** labels is wrong, a model that is right about
everything still scores `1 - e`. Not because it erred — because the answer key
did.

Measured by scoring the generating rule itself against corrupted labels:

| Wrong test labels | Closed form | Measured |
|---|---|---|
| 2% | 98.00% | 98.06% |
| 5% | 95.00% | 95.06% |
| 10% | 90.00% | 89.86% |
| **20%** | **80.00%** | **80.01%** |
| 30% | 70.00% | 70.06% |

Worst disagreement across the sweep: **0.0014**.

### 2. Trained to convergence, the model lands at its label quality

Train on the corrupted labels, then score against **clean** ones to see what
the model genuinely knows:

| Noise | Ceiling | What it actually knows |
|---|---|---|
| 2% | 98.0% | 97.58% |
| 5% | 95.0% | 94.42% |
| 10% | 90.0% | 88.61% |
| 20% | 80.0% | 76.28% |
| 30% | 70.0% | 64.48% |

At, or just under, the quality of its labels — and further under as the noise
climbs. Which looks like a law of nature.

### 3. It is not a law. It is something the model throws away.

Same 20% noise, **815** wrong labels in 4,000, watched across training:

| Step | Clean accuracy | Wrong labels fitted |
|---|---|---|
| 100 | **93.84%** | 7.61% |
| 1,000 | 86.31% | 36.56% |
| 2,000 | 79.55% | 72.15% |
| 4,000 | **76.28%** | 98.40% |
| 30,000 | 76.13% | 100% |

**By step 100 the model is at 93.84% on clean labels — fourteen points above
the 80% its own test set could ever report.** It has learned the rule and is
ignoring the exceptions.

Then it keeps training, fits every one of the 815 mistakes, and gives up
**17.7 points** of real accuracy doing it. It stays there out to 30,000 steps.

The model was better than measurable, briefly, and the scoreboard could never
have told you.

## Reproduce it

```bash
python label_noise_evidence.py
```

Seed `20261218`, **numpy only**. The MLP's forward and backward passes are
hand-written — about 25 lines. No sklearn, no torch, nothing downloaded.

## Beats

| # | Act | Scene | What it does |
|---|---|---|---|
| B00 | ASK | `ClaudeComposerAsk` | 95% labeller agreement, 97% target — pick one |
| B01 | BLUF | `BrutalistHesitantWriter` | types **better**, deletes it, types **worse** |
| B02 | SETUP | `ClaudeBarChart` | The ceiling: 98 → 70 |
| B03 | BODY | `PairedBars` | Ceiling against what the model actually knows |
| B04 | BODY | `DoubleDescentCurve` | The two lines crossing. The reel exists for this beat |
| B05 | LAND | `StageRail` | Measure the labels · stop early · distrust the score |
| B06 | HANDOFF | `ClaudeComposerAsk` | Double-label 200 rows and find your own ceiling |
| B07 | OUTRO | `HaiTitleOutro` | Title restate · @HumanitariansAI |

## Built for this reel

**Nothing.** `DoubleDescentCurve` is reused as a generic two-series curve —
every label in it is a prop and no subject text is baked in.

## Honesty notes

- **Label errors here are independent and uniform; real ones are not.** The
  examples people mislabel are the hard ones, and they cluster near the
  decision boundary. That makes the ceiling argument stronger and the
  memorisation curve harder to predict. Not modelled, and not claimed.
- **The 4,000-step x-axis is a crop, and the reel says so.** The curve is flat
  from 4,000 to 30,000 (76.28% → 76.13%); a linear axis to 30,000 would
  compress the whole argument into the left-hand eighth of the plot.
- **Nothing is claimed about noisy validation sets.** The prescription is
  "stop when held-out stops improving". Whether a *corrupted* held-out set can
  still see the peak was not measured, so it is not asserted.
- **No remedy is recommended.** Label smoothing, loss correction and weight
  decay all exist. None were measured here, so none are prescribed.
- **A rounding was caught before recording.** An earlier draft said the model
  "lands at roughly its label quality"; at 30% noise the gap is 5.5 points,
  which "roughly at" does not describe.
- **Scope.** 20 features, 4,000 train rows, 20,000 clean test rows, one
  architecture, one seed. The mechanism is general; the percentages are this
  construction's.

Full ledger in `FACTCHECK.md`, method and prior work in `SOURCES.md`, build
record in `FRICTIONAL.md`.
