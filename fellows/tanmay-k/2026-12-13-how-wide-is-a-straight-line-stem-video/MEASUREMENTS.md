# Week 35 measurements: forced 3D turbulence, three grids (run of record, 2026-12-13)

Our own solver (`experiment/solver.py`), run by `experiment/run.py`, analysed by `experiment/analyse.py`, drawn by `experiment/plot.py`. Python 3.12 + numpy/scipy FFT. No third-party solver, data or code.

## Method
- 3D incompressible Navier-Stokes, periodic cube of side 2*pi, pseudo-spectral, spherical 2/3 dealiasing (|k| <= N/3), integrating-factor RK2 (Heun), step size from a CFL rule (0.4).
- Forcing: constant power P_in = 1.0 injected in the band 1 <= |k| <= 2.5 (injection rate exact to 1e-12). Initial field: random solenoidal, energy 0.5, seed 1.
- Viscosity set per grid so that kmax * eta = 1.5 for eps near P_in: eta_target = 1.5 / kmax, nu = (eta^4 eps)^(1/3). The same resolution target on every grid, so only the Reynolds number changes.
- Averages: E(k) binned in integer shells, only complete shells (k <= floor(kmax - 0.5)); time-averaged, split into 4 time blocks for spread.

## Self-tests (`experiment/test_solver.py`, all pass)
Nonlinear term conserves energy (relative 1.0e-17); field stays divergence-free (8e-17 after 20 steps); sum of E(k) equals total energy to 1e-12; Taylor-Green initial energy 0.125 and dissipation 0.75 nu exact; -dE/dt equals dissipation at t = 0 to 2e-3 (first order in dt); RK2 error ratio 4.06 on halving dt (second order); forcing injects exactly P_in.

## Runs of record
| Grid | nu | Re_lambda | u_rms | eps (mean) | eta | kmax*eta | averaged over | budget residual / input |
|---|---|---|---|---|---|---|---|---|
| 32^3 | 0.07313 | 17.5 | 1.105 | 0.998 | 0.1407 | 1.50 | t = 20 to 40 (20 units) | 7.1e-06 |
| 64^3 | 0.02902 | 32.7 | 1.203 | 1.010 | 0.0701 | 1.50 | t = 20 to 40 (20 units) | 2.9e-06 |
| 96^3 | 0.01690 | 47.2 | 1.275 | 1.052 | 0.0463 | 1.48 | t = 9 to 14 (5 units) | -8.8e-04 |

Definitions: Re_lambda = u' lambda / nu with lambda = sqrt(15 nu u'^2 / eps); eta = (nu^3 / eps)^(1/4); u' = sqrt(2E/3); eps, E averaged over the second half of the run.

## Results
**Compensated spectrum C(k) = E(k) k^(5/3) / eps^(2/3).** A -5/3 range would be a flat stretch. Plateau rule fixed in advance: the widest k-range with k1 >= 3 over which max C / min C <= 1.2 (a +/-10% band).

| Grid | plateau k-range | ratio k2/k1 | peak of C | at k |
|---|---|---|---|---|
| 32^3 | none | 1.00 | 0.72 | 3 |
| 64^3 | 3 to 4 | 1.33 | 1.68 | 4 |
| 96^3 | 4 to 5 | 1.25 | 2.28 | 4 |

No grid has a flat stretch longer than two shells; those two shells are on the shoulder of the forcing peak. The spectrum peaks at k = 2 to 4 on every grid and then falls steadily.

**Window sweep.** Least-squares slope of log E against log k over [k1, 2 k1] (std over four time blocks in brackets):

| k1 | 3 | 4 | 5 | 6 | 7 | 8 | 10 | 12 | 15 |
|---|---|---|---|---|---|---|---|---|---|
| 32^3 (Re 17.5) | -4.50 (.07) | -6.18 (.06) | -6.51 (.08) | | | | | | |
| 64^3 (Re 32.7) | -2.67 (.05) | -3.81 (.04) | -4.26 (.03) | -4.73 (.02) | -5.34 (.01) | -5.91 (.02) | -6.58 (.05) | | |
| 96^3 (Re 47.2) | -1.77 (.12) | -2.92 (.06) | -3.26 (.04) | -3.60 (.05) | -4.02 (.02) | -4.44 (.03) | -5.08 (.05) | -5.81 (.05) | -6.48 (.05) |

For the K41 value -5/3 = -1.67. At every window position the slope is less steep on the larger grid; at k1 = 3 the sequence is -4.50, -2.67, -1.77. At no grid is there a window whose slope stays near -5/3 as the window moves.

Figure: drawn in the film (left: compensated spectrum, three grids; right: fitted slope against window start; forcing band shaded); the image is not staged, `experiment/analysis.json` holds the numbers behind it.

**Scale separation (measured from the same runs).** Integral scale L = (pi / (2 u'^2)) * sum E(k)/k over the time-averaged spectrum; Re_L = u' L / nu.

| Grid | L | eta | L/eta | Re_L | (L/eta) / Re_L^(3/4) |
|---|---|---|---|---|---|
| 32^3 | 1.814 | 0.1407 | 12.9 | 27 | 1.08 |
| 64^3 | 1.466 | 0.0701 | 20.9 | 61 | 0.96 |
| 96^3 | 1.324 | 0.0463 | 28.6 | 99 | 0.91 |

L/eta grows as Re_L^(3/4) within about 10% across the three grids (the last column is close to constant), as the textbook scaling says. The whole range from L down to eta spans a factor of 13 to 29, at most about 1.5 decades, before any room is left for a plateau between the energy-containing and dissipation ranges.

## Caveats (state these wherever the numbers are used)
1. **96^3 is the least converged run.** It was started on the schedule t = 0 to 30 (average from 15), stopped at t = 5.52 to save time, and resumed from its t = 5.505 checkpoint with the schedule t to 14, average from 9. Its average covers 5 time units (about 3 to 4 large-eddy turnovers) against 20 for the other grids. Mean energy drifted down across the window: 2.53 (t 5.5 to 7), 2.61 (7 to 9), 2.47 (9 to 11), 2.33 (11 to 14). The bump at k = 4 to 5 may be partly transient. Budget residual is 1e-03 of input, still small.
2. **Block spread understates the error:** time blocks are correlated; the std over four blocks is a lower bound. One seed per grid.
3. **The k1 = 3 window sits next to the forcing band** (k <= 2.5) and the energy-containing scales; the trend at k1 = 3 is real in these runs but is not by itself evidence of an inertial range.
4. **Reynolds numbers are low** (Re_lambda 17 to 47). A 128^3 run was planned and cancelled to save time (about 2.5 hours).
5. Model statements only: our solver, finite periodic grids, forced 3D flow, the three Re values above. Nothing is claimed about real flows, higher Re, or the -5/3 law at Re beyond these runs.
6. Wall time: 32^3 54 s; 64^3 1018 s; 96^3 903 s to t = 5.5 plus 1649 s resumed.
