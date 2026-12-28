# Week 35 FACTCHECK: "How Wide Is a Straight Line?" (draft 2026-12-13)

Every claim the film may make, marked **model** (our measurement, `MEASUREMENTS.md`), **textbook** (a published result) or **derived** (arithmetic on the others). Status: `OK` = checked against a source named here; `VERIFY` = a search backed it from secondary sources only, so check the primary source or page before Gate P. Nothing here is marked verified from memory.

Searches and page reads run 2026-12-13. Pope and Frisch (books) not opened.

## Textbook claims
Verification pass 2026-12-13 (web search plus pages read in full by a fetch agent, and the Kolmogorov 1941 translation read from its text layer). **Pope and Frisch are books; neither was opened.** Statuses: `OK` = confirmed against the paper or its abstract named here; `OK (secondary)` = confirmed on a reference page that cites the primary source; `PARTIAL` = part confirmed, part not; `VERIFY` = not confirmed, check before Gate P or leave out of the film.

| # | Claim | Status | Source and what was actually checked |
|---|---|---|---|
| T1 | Kolmogorov's 1941 theory: for scales large compared with the viscous scale, the transfer of energy from larger to finer motions does not depend on viscosity ("second hypothesis of similarity"); this gives a law for velocity differences B_dd(r) = C (eps r)^(2/3), C an absolute constant | PARTIAL | Kolmogorov, *Dokl. Akad. Nauk SSSR* 30, 301 (1941); English translation, Proc. R. Soc. Lond. A 434, 9-13 (1991), translated by V. Levin. **Read from the PDF text layer:** the second hypothesis is stated in words as above, and a law B_dd(r) = C eps r^... is derived for r large compared with lambda, with "C an absolute constant". The text extraction garbles the exponents, so the 2/3 powers are **not read off the file**; they are the standard form (see T1b) |
| T1b | The k^(-5/3) energy spectrum is the Fourier-space equivalent of that structure-function law; it was first stated independently by Obukhov (1941) | OK (secondary) | Wikipedia "Energy cascade" (fetched): "first stated independently by Alexander Obukhov in 1941" and "equivalent to a Fourier transform of Kolmogorov's 1941 result". **The Kolmogorov paper itself does not mention a spectrum** (no "spectr" in its text). Film wording: "Kolmogorov's theory says", never "Kolmogorov wrote the spectrum is" |
| T2 | The constant in the 3D spectrum E(k) = C eps^(2/3) k^(-5/3) is about 1.5 to 1.6; not computable from first principles | OK | Donzis and Sreenivasan, J. Fluid Mech. 657, 171-188 (2010), abstract (fetched): "a Reynolds-number-independent constant of approximately 1.58 in the three-dimensional spectrum"; Wikipedia "Energy cascade": C = 1.5 observed, citing Pope (2000). Say "about one and a half" |
| T3 | The one-dimensional constant averages about 0.53 (standard deviation about 0.055) over experiments | OK | Sreenivasan, Phys. Fluids 7(11), 2778-2784 (1995): average 0.53, sd 0.055, from the abstract as returned by search. **Not used in the film** (the film uses the 3D constant only); the (55/18) conversion is unchecked, so do not state it |
| T4 | The law applies only in the inertial range: scales large compared with the viscous (Kolmogorov) scale and small compared with the energy-containing scale | OK (secondary) | Lower bound: Kolmogorov 1941 ("r large in comparison with lambda"). Upper bound: R. Araki and W. J. T. Bos, *Inertial range scaling of inhomogeneous turbulence*, J. Fluid Mech. (arXiv:2210.14516v3), define the inertial range as L^-1 << k << eta^-1, with L the length of the largest, energy-containing scales (read 2026-12-13 from the open-access PDF, section 2). A research paper, not Pope or Frisch; page not checked. |
| T5 | Scale separation L/eta grows as Re^(3/4) | OK (derived, measured) | eta = (nu^3/eps)^(1/4) confirmed on Wikipedia "Kolmogorov microscales" and, as eta = nu^(3/4) eps^(-1/4), in Araki and Bos (above). The scaling eps ~ U^3/L is the form proposed by Taylor (1935), written eps = C_eps U^3/L, in W. D. McComb and R. B. Fairhurst (arXiv:1712.05300, introduction, read 2026-12-13); they report that C_eps becomes constant at Taylor-Reynolds numbers above about 50 (Sreenivasan, as cited there), so it is an approximation at our Re_lambda of 17 to 47. L/eta = (uL/nu)^(3/4) = Re^(3/4) by algebra. **Our own runs agree within about 10%** (MEASUREMENTS, M7). The film may say "grows as the Reynolds number to the three quarters". |
| T6 | A usable inertial range of a decade or two needs L/eta of order 10^3 or more, i.e. Re_lambda in the hundreds to thousands | VERIFY | Order of magnitude from a secondary source only. **Film wording: "far larger than twenty-nine", no threshold** |
| T7 | Compensated spectrum k^(5/3) E(k): a -5/3 range appears as a flat stretch | OK | Definition; direct consequence of T1b |
| T8 | In simulations the compensated spectrum has a bump ("bottleneck") near the end of the inertial range, which weakens as Reynolds number rises | OK | Donzis and Sreenivasan 2010 abstract (fetched): "The data conclusively show that the bottleneck effect decreases with the Reynolds number"; simulations "up to 4096^3 and R_lambda about 1000". Our runs are at too low Re to show it, so the film does not claim to have seen it |
| T9 | Intermittency makes higher-order exponents depart slightly from K41 | VERIFY | Frisch; not checked. **Leave out of the film**, or one clause with no number |
| T10 | 2D turbulence has an inverse energy cascade near k^(-5/3) and a k^(-3) enstrophy range | OK | Kraichnan, Phys. Fluids 10 (1967): abstract confirmed in search. Later work questions details; one sentence only |
| T11 | Our method: pseudo-spectral solution of periodic turbulence | OK | Orszag and Patterson, Phys. Rev. Lett. 28, 76-79 (1972), "Numerical simulation of three-dimensional homogeneous isotropic turbulence" (citation confirmed; later papers describe it as the periodic spectral method). The 2/3 dealiasing rule's own citation was **not verified**: do not cite a dealiasing paper |
| T12 | Re_lambda = u' lambda / nu with lambda = sqrt(15 nu u'^2 / eps) | OK (definition) | The definition we use; the relation Re_lambda = sqrt(15 Re_L) is **not used**: our own numbers differ by about 20% (Re_L = 99 gives 38.5 vs measured 47.2), so the film does not quote it |

## Model claims (our solver, `MEASUREMENTS.md`)
| # | Claim | Status | Evidence |
|---|---|---|---|
| M1 | Our solver passes seven self-tests (energy conservation of the nonlinear term to 1e-17, Taylor-Green exact initial energy and dissipation, second-order time convergence, exact forcing power, and others) | OK | `experiment/test_solver.py`, all PASS |
| M2 | Three grids, 32, 64, 96 cubed, at Re_lambda 17.5, 32.7, 47.2, all at kmax*eta = 1.5 | OK | MEASUREMENTS run table |
| M3 | Energy budget closes: mean dissipation 0.998, 1.010, 1.052 against 1.0 injected; residual under 0.1% of input | OK | MEASUREMENTS |
| M4 | No grid shows a -5/3 plateau; the widest stretch flat to +/-10% is at most 1.33 in k (two shells), on the shoulder of the forcing peak | OK | `analyse.py` plateau rule fixed before the results |
| M5 | The fitted slope depends strongly on the window: on the 64^3 run it runs from -2.7 (window starting at k = 3) to -6.6 (starting at k = 10); never reaches -1.67 | OK | MEASUREMENTS window table; spread over time blocks 0.01 to 0.05 |
| M6 | At the same window position the slope is less steep on the larger grid: at k1 = 3, -4.50, -2.67, -1.77 | OK, with caveat | The k1 = 3 window sits next to the forcing band; the 96^3 run is the least converged (5 averaging units, energy drifting). The same ordering holds at every window start (MEASUREMENTS). Say "moves toward -5/3", never "reaches" |
| M7 | L/eta is 12.9, 20.9, 28.6 and follows Re_L^(3/4) within about 10% | OK | MEASUREMENTS scale-separation table |
| M8 | The range from L down to eta spans a factor of 13 to 29 on our grids, at most about 1.5 decades | derived | From M7 |

## Claims the film must NOT make
- That our runs show, confirm or approach a -5/3 range. They do not show one.
- That the 96^3 slope of -1.77 "reaches" K41; it is one window next to the forcing band, with a spread of 0.12.
- Any statement about weather, aircraft, rivers, a wind tunnel or any real flow.
- A precise Re_lambda at which a plateau appears (T6 is order of magnitude).
- Anything about 2D turbulence beyond the one sentence in T10.
- That 128^3 would have shown the plateau; it was not run.

## Status after Gate P (signed 2026-12-13)
Checked after Gate P (2026-12-13) against two open-access arXiv papers: T4 (upper bound) and T5 (eps ~ u^3/L). Still open: T6 (threshold for a usable range) was not found in an open source; Pope and Frisch (books) were not opened, so T4 and T5 rest on research papers, not the textbooks. The film words around T6 (B07 shows only measured ratios and the standard scaling; no threshold is stated). T9 is not in the narration. Page and section numbers inside the cited papers were not checked.
