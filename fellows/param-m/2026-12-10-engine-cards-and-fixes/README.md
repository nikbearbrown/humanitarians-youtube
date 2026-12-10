# Physics Engine: 7 formula cards, a solver fix, symbolic scoring

**Date:** 10 Dec 2026 · **Repo:** [`jashshah127/humanitariansai`](https://github.com/jashshah127/humanitariansai), `physics-engine/` ·
**Branch:** `param/catch-up` (PR link added here once opened) · **Base:** `d56ca20`

## Why

The team's test battery (9 Dec, live app) solved 15 of 23 physics problems. Six of the eight
misses were problems the engine had no formula card for, so it answered "Unverified" instead of
solving. This work adds those cards, fixes a solver stall found while testing them, and makes
the benchmark's symbolic scoring path run for the first time.

## What changed

**7 new formula cards** (33 → 40; cards with an independent check 13 → 20). Each is tested
against the battery's worked answer, a value printed in OpenStax *University Physics*, a case
that must still decline when an input is missing, and a check that the nearest existing card's
problems route exactly as before.

| Card | Battery case | Battery answer | Textbook check |
|---|---|---|---|
| `EM-CAP-PARALLEL-IDENTICAL` | P021 capacitors in parallel | 4 µF, 0.08 J | Vol. 2 Ex. 8.9 (400 J) |
| `EM-CAP-PARALLEL-THREE` | — | — | Vol. 2 Ex. 8.5 (14.0 µF) |
| `EM-ELEC-SPHERE-POTENTIAL` | P020 charge on a soap bubble | 1.11×10⁻¹⁰ C | Vol. 2 Ex. 7.11 (1.39 µC) |
| `EM-CIRC-OHM-DC` | P023 R in a box with L and C, on DC | 1 kΩ | Vol. 2 Ex. 9.8a (3.00 kΩ) |
| `WAVE-STRING-FIXED` | P018 wave speed on a violin string | 200 m/s | Vol. 1 Ex. 16.7 (57.15 m/s, λ₁₋₃) |
| `MECH-DYN-INCLINE-UP` | P017 brick sliding up an incline | 0.245 s | Vol. 1 Ex. 6.14 (friction sign flipped) |
| `WAVE-ECHO-BEAT` | P022 beats from a fork and its echo | 3.19 Hz | Vol. 1 Ex. 17.8, 17.7 |

**Solver fix (a bug on `main`).** The projectile and slide-down-incline cards returned *no
answer* at angles like 13° and 37°: exact values such as sin(37π/180) stalled SymPy's solver.
37° is the common 3-4-5 textbook angle. Numeric angles now use float sin/cos; symbolic angles
stay exact, so general formulas are unchanged. With the fix, OpenStax Ex. 6.14 (13°, μ = 0.20)
gives the printed 0.29 m/s². New CI line: `odd angles solve`.

**Symbolic answer scoring.** `eval/answer_match.py`'s LaTeX comparison was documented as
"written but not executed". It now runs (antlr4 4.11 added to requirements so CI runs it too).
Running it surfaced silent misreads, all fixed: `g(m_1-m_2)` read as a function call, `e^{-bt}`
and `\pi` read as plain symbols, unit text parsed as variables, and the engine's own `I`, `E`,
`Q` read as SymPy's imaginary unit / Euler's number. 24 hand-written cases cover equal forms
and must-not-match errors (sign, factor of 2). The TEST split was not opened.

**README restored.** `physics-engine/README.md` had been replaced on 15 Oct by grade-mode patch
instructions; the overview is back, updated to the current app, docs and open items.

## Results

`python3 eval/ci_check.py` → **All checks passed** (golden set 16/16, UGPhysics regression 5/5,
determinism, all 40 cards symbolic, plus the four new lines). `python3 eval/demo.py` → 16/16.

## Not yet known

- **Live behaviour.** New cards are tested with fixed inputs. Whether the live parser emits
  their variable names (`C_eq`, `Q_sphere`, `R_dc`, `L_string`, `t_stop`, `f_beat`, …) shows only
  in the next battery run.
- **Found while testing, not fixed here:** the grounding check marks `n_harmonic = 1` from the
  word "fundamental", and `mu = √3/12`, as not written in the problem, so P018 and P017 may show
  "Needs review" rather than "Verified" (fix belongs in `grounding.py`). And an up-slope problem
  parsed as asking `a` is answered by the slide-down card with the down-slope value.
- **Baseline and benchmark numbers:** still not run; they need a model key.

Credit: the battery, the grounding check and the card conventions these build on are the
team's work (Atharva Dalvi, Shailly, Maitry Dave, Harsh Gujarati, Dhruv; project lead Jash Shah).
