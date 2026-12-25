# FACTCHECK: Week 34 topic video, "The Average Says Nothing Is There" (draft 1, 2026-12-06)

Every claim in the long film (`READ-ALOUD.md`) and the Short (`READ-ALOUD-SHORT.md`), with its source. **Sources:** our own program (`experiment/ising.c`, run of record `experiment/results.txt`, summarised and checked in `MEASUREMENTS.md`: 120 runs, 5 seeds, 400,000 measured sweeps each, verified against exact enumeration on the 4x4 grid) and standard texts: Onsager, Phys. Rev. 65, 117 (1944); Yang, Phys. Rev. 85, 808 (1952); Landau and Lifshitz, *Statistical Physics* (Part 1); Newman and Barkema, *Monte Carlo Methods in Statistical Physics* (1999). **Scope labels:** MEASURED (our program), MODEL (true of the 2D Ising model), TEXTBOOK (standard physics, cited). Page and section numbers inside these sources were not checked (the books and paywalled papers were not available to read); the formulas and numbers themselves were recomputed here, and each row says so. Those rows are marked "page not checked".

| Beat | Claim | Source | Label / verdict |
|---|---|---|---|
| B00, S01 | a four by four grid run for four hundred thousand sweeps has a long-run average of its score close to zero | MEASUREMENTS.md, T 2.0: 4x4 means of m between -0.03 and 0.04 over 5 seeds | MEASURED, OK |
| B00, B02 | at one moment the grid is almost completely lined up; average of the score ignoring sign 0.919 | MEASUREMENTS.md: mean |m| 0.919 (exact enumeration 0.9189) | MEASURED, OK |
| B01, S02 | the program holds a grid of up/down spins, neighbours prefer to match, heat shakes them at random | `ising.c`: Metropolis updates, J = 1, periodic grid | MEASURED (method), OK |
| B01, S03 | score = share up minus share down; -1 all down, +1 all up, 0 even | definition of m in `ising.c` | OK |
| B01, S02 | phase transitions: a material going from ordered to disordered as it heats up | standard description of the order-disorder transition | TEXTBOOK, OK-scope (one kind of transition) |
| B02 | a sweep gives every spin a chance to flip; temperature 2.0 is below the critical point | `ising.c`; Onsager Tc = 2.2692 | OK |
| B03, S04 | two humps at the ends; fewer than one sweep in a hundred near the middle | combined histogram of the five 4x4 runs at T 2.0: 0.88 percent of sweeps within 0.15 of zero; 96 percent beyond 0.5 | MEASURED, OK ("near the middle" = within 0.15 of zero, written in MEASUREMENTS.md at drafting) |
| B03 | "an average can describe a place nobody visits" | follows from the two rows above | OK (the film's wording) |
| B04, S05 | a system at fixed temperature drifts toward lower free energy, trading energy against disorder (F = E - TS) | Landau and Lifshitz, Statistical Physics; any thermodynamics text | TEXTBOOK, OK; page not checked |
| B04, S05 | the histogram turned upside down (negative logarithm of how often) gives the free energy for each score, up to a constant | F(m) = -kT ln P(m) + constant, the standard link between a probability distribution of an order parameter and its free energy; Newman and Barkema | TEXTBOOK, OK; page not checked |
| B04, S05 | the grid sits in one valley and hops to the other | the sign-change count in B05 | MEASURED, OK |
| B04, B08 | above the critical temperature there is one valley | the 16x16 histogram at T 2.6 peaks at zero (combined bins); Landau picture | MEASURED + TEXTBOOK; OK-scope (a 4x4 grid at T 2.6 still shows two end peaks, so the claim is for the larger grid; B08 uses 16x16) |
| B05 | 2,126 sign changes in 400,000 sweeps on 4x4 at T 2.0, about once in 190 sweeps | MEASUREMENTS.md (mean of 5 seeds; 400,000 / 2,126 = 188) | MEASURED, OK |
| B05 | over a long run the grid spends about as long in each valley, so the average cancels | symmetry of the model with no field (up/down exchange), and the mean m near zero | MODEL, OK-scope (small grids) |
| B06, S06 | 628, 230, 85, 34, 3 sign changes at 6, 8, 10, 12, 16 on a side; none in some runs at 16 | MEASUREMENTS.md (means of 5 seeds; 16x16 min 0, max 7) | MEASURED, OK |
| B06, S06 | roughly three times rarer for each two rows added | ratios 3.4, 2.7, 2.7, 2.5 to 12x12; 11 over four rows (about 3.4 per two) | MEASURED, OK-scope (a trend; counts small at the top; stated as a trend, not a law) |
| B06, S06 | on a big grid the run barely crosses, so the average stops being zero | 16x16 means of m range from -0.50 to 0.91 across seeds | MEASURED, OK |
| B07 | all 65,536 arrangements of the 4x4 grid counted; exact averages match the runs to within four ten-thousandths | MEASUREMENTS.md verification (mean |m| differences 0.0001 to 0.0004) | MEASURED, OK |
| B07 | Onsager found the critical temperature in 1944, 2.269 in these units (2/ln(1+sqrt 2)) | Onsager 1944; recomputed 2.26919 | TEXTBOOK, OK; page not checked |
| B07 | Yang found the spontaneous alignment below it in 1952; at T 2.0 it is 0.911 | Yang 1952; recomputed (1 - sinh^-4(1))^(1/8) = 0.9113 | TEXTBOOK, OK; page not checked |
| B07 | grids from 8x8 up give 0.911 | MEASUREMENTS.md: 0.911 at 8, 10, 12, 16 | MEASURED, OK (agreement with an infinite-system result, not a proof) |
| B08 | at T 2.6 the average is honest (one hump at zero, 16x16); alignment ignoring sign 0.73 (4x4) and 0.30 (16x16) | MEASUREMENTS.md: 0.730 and 0.304; combined histogram | MEASURED, OK |
| B08 | a random grid still shows a little leftover alignment, smaller on a bigger grid | the 0.73 to 0.30 values; expected 1/L-type scaling not claimed | MEASURED, OK (the 1/L scaling is NOT stated in the film) |
| B09, S06 | the Ising model is a clean worked example, not water: ice melting into water is a different kind of transition, with a jump; the Ising transition at zero field is smooth | first-order versus continuous transitions, any statistical-physics text; Onsager | TEXTBOOK, OK; a standard distinction cited generally, no page checked |
| B09 | not a real magnet; no conclusion about any material; nothing claimed at the critical temperature; one update rule, square grids | scope statements of MEASUREMENTS.md | OK |
| B10 | plotting how often each value shows up, not just the average, reveals two humps if they exist | the film's own method, shown in B03 | OK (a method, not a claim about any dataset) |
| S07 | the long film checks the program against the exact answer, shows the hot side and ends with a task | B07, B08, B10 | OK |

**Not claimed:** anything about water or any real magnet; anything at the critical temperature; an exact law for the hop rate; the 1/L scaling above the critical temperature; anything about another update rule or another lattice; that two humps appear in any real-world dataset.
**Risk checks (Tanmay):** *channel safety*: no phrase, picture or structure in these scripts comes from the library film or any other video (shared five-word runs with earlier films: the channel's sign-on and sign-off only); *physics scope*: every physics sentence above is labelled model or textbook and the limits are said in B09 and S06.
**Watch:** "hump", "valley", "hop" and "sweep" are the film's own words, each defined on first use.
