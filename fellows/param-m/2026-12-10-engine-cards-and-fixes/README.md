# Physics Engine: 22 formula cards, four bug fixes, a safer Verified, symbolic scoring

**Date:** 10 Dec 2026 · **Repo:** [`jashshah127/humanitariansai`](https://github.com/jashshah127/humanitariansai), `physics-engine/` ·
**Pull request:** [jashshah127/humanitariansai#26](https://github.com/jashshah127/humanitariansai/pull/26) · **Base:** `d56ca20` (9 Dec)

## Why

The team's test battery (9 Dec, live app) solved 15 of 23 physics problems. Six of the misses
were problems the engine had no formula card for, and a separate hand-run found the engine
reading "mass −4 kg" as 4 kg and still badging the answer Verified. This work adds the missing
cards, fixes that bug and a second one found while testing, makes the benchmark's symbolic
scoring run for the first time, and maps the frozen DEV split to show where cards are still missing.

## What changed

| | Before (`d56ca20`) | After |
|---|---|---|
| Formula cards | 33 | **55** |
| Cards with an independent check (`verify_fn`) | 13 | **35** |
| CI checks (`eval/ci_check.py`) | 41 | **56**, all passing |
| DEV problems answered correctly with a hand-written parse (not an accuracy number) | 9 / 83 | **29 / 83** |
| Battery physics problems replayed offline from recorded parses | — | **23 / 23** |

**1. Cards for the battery's six "no card" misses (7 cards).** Each is tested against the
battery's worked answer, a value printed in OpenStax *University Physics*, a case that must
decline when an input is missing, and a check that the nearest existing card's problems route
exactly as before.

| Card | Battery case | Battery answer | Textbook check |
|---|---|---|---|
| `EM-CAP-PARALLEL-IDENTICAL` | P021 capacitors in parallel | 4 µF, 0.08 J | Vol. 2 Ex. 8.9 |
| `EM-CAP-PARALLEL-THREE` | — | — | Vol. 2 Ex. 8.5 |
| `EM-ELEC-SPHERE-POTENTIAL` | P020 charge on a soap bubble | 1.11×10⁻¹⁰ C | Vol. 2 Ex. 7.11 |
| `EM-CIRC-OHM-DC` | P023 R in a box with L and C, on DC | 1 kΩ | Vol. 2 Ex. 9.8a |
| `WAVE-STRING-FIXED` | P018 wave speed on a violin string | 200 m/s | Vol. 1 Ex. 16.7 |
| `MECH-DYN-INCLINE-UP` | P017 brick sliding up an incline | 0.245 s | Vol. 1 Ex. 6.14 (friction flipped) |
| `WAVE-ECHO-BEAT` | P022 beats from a fork and its echo | 3.19 Hz | Vol. 1 Ex. 17.8, 17.7 |

**2. Cards from the DEV split (15 cards).** A hand reading of all 83 DEV problems
([`eval/dev_gap_analysis.md`](https://github.com/parammadan/humanitariansai/blob/param-engine-cards/physics-engine/eval/dev_gap_analysis.md), in the PR)
sorts each into covered / coverable by a new card / out of reach. The 15 cards cover the most
general coverable ones: string tension and hanging mass, energy in a sound tube, Q from energy
decay, lossless transmission line, solenoid and gapped-toroid inductance, open/closed pipe
length, Doppler pass-by and source speed, distance from a point source, stopping force after a
fall, work to separate an isolated capacitor's plates, pressure on a charged shell, and a
capacitor filled with a leaky dielectric. Each is
tested against the DEV answer, hand-computed values with other numbers, missing inputs,
out-of-range inputs, and no-stealing cases; a deliberate mutation test confirmed the checks bite.
The TEST split was never opened, and no problem text is committed (CC-BY-NC-SA).

**3. Live bug: dropped minus signs (battery V004, V005).** "Mass −4 kg" was read as 4 kg and
answered Verified; the existing negative-input rule never saw the minus. The grounding check
now compares the parse with the problem's own text: if the problem writes a minus and the
parse reads a positive value, the answer is **Needs review** and the message says *"the problem
writes a minus sign before m1, but it was read as positive"*. 27 cases make sure ranges ("4-6 kg"),
subtraction, exponents, dates and charge magnitudes raise nothing.

**4. Bug on `main`: no answer at 13° and 37°.** The projectile and slide-down cards returned
nothing at common angles (exact sin(37π/180) stalled SymPy). Numeric angles now use floats;
symbolic angles stay exact. OpenStax Ex. 6.14 (13°) now gives the printed 0.29 m/s².

**5. Grounding understands harmonic words and written roots.** "Fundamental" grounds
`n_harmonic = 1` (only for that variable), and values written as √3/12, \frac{1}{8}, 2π ground
their numeric value, so battery P017/P018 can be Verified when the parse is right. Overtone
words stay unverified, because their meaning differs for closed pipes.

**6. Symbolic answer scoring runs.** The benchmark's LaTeX comparison was "written but not
executed". It now runs (antlr4 added to requirements so CI runs it), after fixing silent misreads:
`g(m_1-m_2)` as a function call, `e^{-bt}` and `\pi` as plain symbols, unit text as variables,
the engine's `I`, `E`, `Q` as SymPy's imaginary unit and Euler's number. 24 cases.

**8. Verified was too easy for tiny answers.** The final check accepted any equation residual
below 0.0001. A capacitance near 10⁻¹² F that was 50% wrong leaves a residual near 4×10⁻¹³, so it
was badged Verified. The check is now relative to the size of the numbers in the equation:
1% off fails at every scale, and exact answers still pass.

**9. Bug on `main`: "5 A" read as unitless.** The missing-unit rule skipped "A" after a number
(to ignore the word "a"), so a current written as "I = 5 A" was flagged as having no unit.
Uppercase A now counts as amperes.

**10. Written expressions in the parse.** If the model returns `"sqrt(3)/12"` or `"2*pi"` as a
value, the parser now reads it as a number. Anything that looks like code stays a symbol.

**11. The battery, replayed without a model.** The 23 physics problems' recorded parses
run through the engine offline, in CI: 23/23 pass. Naming rules now let five *other* reasonable
parses (the model keeping the problem's own letters) reach the right card. Twenty counter-cases
make sure no existing problem routes differently. One (P017's `t1`) was left alone on purpose,
because it could mean several different times; that fix belongs in the parse prompt.

**7. README restored.** The engine README had been replaced on 15 Oct by grade-mode patch
instructions; the overview is back and current.

## Not yet known

- **Live behaviour.** Cards are tested with fixed parses. Whether the live parser emits their
  variable names shows only in the next battery run.
- **The 29/83 is not an accuracy number.** The parses were written by hand after reading the
  answers; real misses come mostly from parsing. The honest number needs the benchmark run.
- **Baseline and benchmark runs** still need a model key (free tier is enough).
- **Dataset issues found:** DEV CE-21's printed answer is 10× off its own formula; CE-54's
  printed answer uses a long-solenoid formula on a coil as long as it is wide.

Credit: the battery, the grounding check, the sanity rules and the card conventions this builds
on are the team's work (Atharva Dalvi, Shailly, Maitry Dave, Harsh Gujarati, Dhruv; project
lead Jash Shah).
