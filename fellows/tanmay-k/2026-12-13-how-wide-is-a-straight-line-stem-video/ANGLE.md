# Week 35 topic video: research and ANGLE (2026-12-13)

**Status: Angle A chosen by Tanmay (2026-12-13, "A: How wide a line"); measured (`MEASUREMENTS.md`); Gate P signed 2026-12-13 (`PEDAGOGY.md`). The plan below is the plan as written before the runs; the numbers in the film come from the run of record, not from this file.**

**Topic:** `claude-for-design/kolmogorov-turbulence-spectrum` (library film "Kolmogorov Turbulence: The -5/3 Power Law Hidden in Chaos", Medhavy, 13 beats, Kokoro af_kore). Decision record: `TOPIC-DECISION.md`.
**Formats (house rule):** one 16:9 long film (3840x2160) and one 9:16 Short (2160x3840), each its own script. Working title below; Tanmay may rename.

## 1. What the library film is, and the starting point
A generic "ask Claude for a simulation" template with one slider ("main slider from 0.01 to 10"). It states the title claim and no number, no range, no equation, no named method. That is the starting point; everything below is ours.

## 2. Research: what is true and checkable (to be sourced line by line in FACTCHECK; `[VERIFY]` until then)
- **Kolmogorov 1941 (K41).** In fully developed turbulence, away from the large scales where energy is put in and the small scales where it is turned into heat, energy passes down from big eddies to small ones at a steady rate. Dimensional reasoning then gives the energy spectrum E(k) = C eps^(2/3) k^(-5/3), where eps is the energy transfer rate and C is a constant (measured values are near 1.5). `[VERIFY: C range and source]`
- **A range, not a law everywhere.** The k^(-5/3) form is claimed only in the **inertial range**: between the energy-containing scale L and the dissipation scale (Kolmogorov scale, eta). Its width grows with Reynolds number, roughly L/eta ~ Re^(3/4). `[VERIFY: exponent and statement, Pope or Frisch]`
- **Known departures.** Intermittency makes measured exponents of higher-order quantities depart slightly from K41; and spectra from simulations show a "bottleneck" bump just before the dissipation range. `[VERIFY: bottleneck, Pope / Donzis and Sreenivasan]`
- **2D is different.** 2D turbulence has an inverse energy cascade near k^(-5/3) and a k^(-3) enstrophy range (Kraichnan). Our film is 3D only; it says so once.
- **How to see it in a spectrum.** Plot k^(5/3) E(k) (the "compensated spectrum"): a true -5/3 range is a flat plateau. This is the standard check and the most readable picture for the viewer.
Sources to cite (verify before Gate P): Kolmogorov, Dokl. Akad. Nauk SSSR 30 (1941); Frisch, *Turbulence: The Legacy of A. N. Kolmogorov*; Pope, *Turbulent Flows*; Orszag and Patterson (1972) for the pseudo-spectral method; Kraichnan (1967) for 2D only.

## 3. Measurement plan (nothing run yet; this is what the angle commits to)
- **Our own solver:** 3D incompressible Navier-Stokes, periodic cube, pseudo-spectral, 2/3 dealiasing, RK2 or RK4, **low-wavenumber forcing** to hold the flow statistically steady. Written by us (Python 3.12 + numpy FFT, or C), no third-party solver or data.
- **Resolutions:** 32^3, 64^3 and 96^3 or 128^3, with viscosity chosen so the grid resolves the dissipation scale (k_max * eta about 1 or more). 8 GB RAM sets the ceiling: stay at 128^3 and below; 256^3 is out of scope.
- **Outputs (MEASUREMENTS.md):** time-averaged E(k) over a statistically steady stretch; compensated spectrum; Re_lambda for each run; the fitted slope inside a stated window and how it moves as the window moves; the width of the plateau (in decades of k) per resolution, with spread over time blocks or seeds.
- **Checks before any claim:** energy budget (input = dissipation in steady state); the Taylor-Green or decaying test against a known result; convergence with resolution; the same spectrum computed two ways.
- **Compute discipline:** one job at a time, under `nice`, memory checked before launch (the Week 34 out-of-memory lesson); do not run two heavy jobs at once.
- **Fallback if the plateau is not visible at our Re:** that is a finding, not a failure. The film says how wide the straight stretch is at the Re we can afford, and what the theory predicts for larger Re (a statement, not a measurement).

## 4. Candidate angles (chosen: A)
| | Angle | Verdict |
|---|---|---|
| **A** | **"How Wide Is a Straight Line?"**: a power law is a claim about a range; measure that range at three resolutions, see it widen with Reynolds number, and see the fitted exponent move with the window | **Chosen** |
| B | "The Slope You Fit Depends on Where You Look" | Becomes one beat of A (the window sweep) |
| C | "Energy Goes Down the Stairs" (shell model of the cascade) | Not chosen; could be a later week |

## 5. A: "How Wide Is a Straight Line?" (slug `how-wide-is-a-straight-line`)
**Claim:** a power law is a statement about a range. The -5/3 line in a turbulence spectrum holds only between two scales, that range is narrow at modest Reynolds number and widens as Re grows, and the exponent you read off depends on where you place the window.
**Hook (an action with a result; numbers to be filled from MEASUREMENTS, not before):** "I fitted a straight line to a spectrum from my own turbulence simulation and asked for the slope. Then I moved the window by [N] steps and asked again." (the two slopes, and how far apart, from the run of record.)
**Teachable move for the viewer:** before trusting an exponent, ask over what range it holds, and see whether the plot is flat once you divide the line out (compensate it).
**Shape (derived from the subject, not a question list):** one spectrum that **widens**. Start at 32^3 where the "line" is a few points, then 64^3, then the largest we can afford; the same solver at each size, the same compensated plot, the plateau growing. The window sweep (the fitted slope against window position) is the middle beat; the theory (L/eta) is the explanation near the end, not the opening.
**Beats (about 10 to 12):** cold open (slope read twice, two answers); what a spectrum is (energy by eddy size); the claimed line; what the fit says; moving the window; flattening it (compensated plot); growing the grid (the plateau widens); the ends of the range (what bends it); the exact claim (inertial range only); what this does and does not say (our solver, finite grid, 3D only, not weather or a wind tunnel); the viewer's own check.
**Short:** one arc: two slopes from one line, the plateau, the plateau widening, the viewer's check.
**Tone:** first person, learning register; own measurements first, theory as explanation; no claim beyond our solver.

## 6. Uniqueness (five axes: claim, teachable move, shape, hook, vocabulary)
- **Fellows:** no fellow film on turbulence, cascade, Kolmogorov or power-law ranges (see TOPIC-DECISION.md for method and its limits). Re-run the sweep, with a content check on moved branches, before staging.
- **Library:** the only version is the generic template.
- **Our earlier films (Weeks 15 to 34):** none uses turbulence, cascade, Reynolds, power-law range, spectrum fit or compensated plot. **Two echoes to audit**: Week 20 ("a quantum sphere is never the size it looks") also says a number depends on the regime you measure it in (cross-section against energy); Week 33 ("the input grew by one digit") says to measure cost against the right variable. Ours is a different claim (a fitted exponent depends on the chosen range, and the range widens with Re), a different object and a different move (compensate and check the plateau), but run a uniqueness lint on the drafts and compare the Week 20 and 33 narration for shared phrases before Gate P.
- **Vocabulary to watch in the lint:** "range", "window", "line", "slope", "regime", "depends on where you look".

## 7. Risks and decisions for Tanmay
1. **Physics scope:** every claim is about our solver on finite periodic grids, below the largest resolution we run; K41 is stated as the theory, intermittency and the bottleneck bump are named, and 2D is named as different. No claim about weather, aircraft or real flows.
2. **Evidence risk:** at 128^3 the Reynolds number may be too low for a flat plateau. The angle survives that (it becomes "here is how narrow it is"), but the hook and the numbers must come from the run of record, not from this file.
3. **Compute:** forced 3D turbulence at 128^3 is the heavy job of the week. Plan the run length, memory and checkpoints before launching it (see section 3).
4. **Channel-safety:** library folder is a generic template; our film uses none of it; library title not used.
5. **Watch items:** no politics; no third-party visuals or data; check "range / window / regime" language against Weeks 20 and 33 before Gate P.
