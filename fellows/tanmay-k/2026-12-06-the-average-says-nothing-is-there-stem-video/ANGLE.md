# Week 34 topic video: research and ANGLE (proposal, 2026-12-06)

**Status: Angle A chosen by Tanmay (2026-12-06, "proceed"; Short length 2:25 kept). Built as proposed: narration signed at Gate P 2026-12-06 (`PEDAGOGY.md`), both films compiled (`PROOF-REVIEW.md`). The exploratory table in section 3 is superseded by `MEASUREMENTS.md`.**

**Topic:** `claude-for-design/youtubers-phase-transition-free-energy` (library film "Phase Transition: Free Energy", Medhavy, 13 beats, Kokoro af_kore).
**Formats (house rule):** one 16:9 long film (3840x2160) and one 9:16 Short (2160x3840), each its own script. Working title below; Tanmay may rename.

## 1. What the library film is, and the starting point
A generic "ask Claude for a simulation" template: ten beats say things like "the core behaviour of phase transition" and "the prediction holds", with one slider (temperature). It contains no physics, no measured number and no named model. That is the starting point; everything below is ours.

## 2. Research: what is true and checkable (to be sourced line by line in FACTCHECK)
- **Free energy.** A system at fixed temperature settles where its free energy is lowest, balancing energy against entropy (F = E - TS). A phase transition is where the shape of that landscape changes.
- **Landau picture (1937).** Near the transition the free energy as a function of an order parameter m can be written f(m) = a(T - Tc) m^2 + b m^4. Above Tc there is one valley at m = 0; below Tc the valley splits into **two equal valleys at +m and -m**, and the system must end up in one of them (symmetry breaking).
- **Ising model.** A square grid of spins, each +1 or -1, neighbours prefer to agree (energy -J per agreeing pair). The 2D version was solved exactly by Onsager (1944): **Tc = 2J / ln(1 + sqrt 2) = 2.2692 J/kB**. Yang (1952) gave the exact spontaneous magnetization, m = (1 - sinh^-4(2J/kT))^(1/8) below Tc.
- **Sharp only in the limit.** A true singular transition exists only for an infinite system; any finite grid is smooth.
- **Water is not the Ising model.** Ice-water is a first-order transition; the 2D Ising transition at zero field is continuous. The film must say it uses Ising as a clean worked example of the free-energy picture, not as a model of water.
Sources to cite (verify before Gate P): Onsager, Phys. Rev. 65 (1944); Yang, Phys. Rev. 85 (1952); Landau and Lifshitz, *Statistical Physics* (Landau theory); Newman and Barkema, *Monte Carlo Methods in Statistical Physics* (Metropolis algorithm, finite-size effects).

## 3. Exploratory measurement (superseded: the run of record in MEASUREMENTS.md, 5 seeds, verified against exact enumeration, has 2126 / 628 / 230 / 85 flips and |m| 0.919 / 0.913 / 0.911 / 0.911)
(my own C program, Metropolis, periodic grid, J = 1, h = 0; not yet the run of record)
At **T = 2.0** (below Tc = 2.269), 400,000 sweeps per size, started all up:

| grid | mean of m | mean of |m| | sign flips of m | Yang exact |m| |
|---|---|---|---|---|
| 4x4 | 0.03 | 0.920 | 2109 | 0.911 |
| 6x6 | -0.02 | 0.914 | 603 | 0.911 |
| 8x8 | 0.02 | 0.913 | 188 | 0.911 |
| 10x10 | -0.22 | 0.911 | 91 | 0.911 |

At T = 1.5, grids from 8x8 up stayed on one side for the whole run (no flips), the 4x4 grid flipped 32 times.
**Reading:** the grid is almost completely ordered at every moment (|m| about 0.91, matching the exact value), yet the **long-run average of m is near zero** on the small grids, because the grid keeps flipping between the two valleys. The flips get rarer as the grid grows (roughly threefold fewer per two added rows in the run of record, MEASUREMENTS.md). On a large grid the average stops being near zero because the grid never crosses: the symmetry is broken in practice.

## 4. Candidate angles
| | Angle | Verdict |
|---|---|---|
| **A** | **"The Average Says Nothing Is There"**: the average of the order parameter is about zero while every snapshot is ordered; the two valleys of the free-energy picture, measured; the flip rate collapses as the grid grows | **Recommended** |
| B | "A Transition That Needs Infinite Size": susceptibility peak grows with grid size | Good as one beat of A, thin alone |
| C | Hysteresis and supercooled water (first-order, metastability) | Different system and heavier to verify; save for a later week |
| D | Landau double-well alone (draw the potential, slide T) | Closest to the library template (a slider showing a curve); no new evidence |

## 5. Recommendation: A, "The Average Says Nothing Is There" (slug `the-average-says-nothing-is-there`)
**Claim:** when a system can settle into two equivalent states, its long-run average can be zero even though it is never near zero; the average hides the order, and how long you run decides what you see.
**Hook (an action with a result):** "I ran a small magnet for four hundred thousand steps and asked for its average. Zero. Then I looked at any single moment. It was ninety-one percent aligned."
**Teachable move for the viewer:** before reading a long-run average, ask whether the system has two or more equivalent resting states; look at the distribution (or the absolute value), not just the mean, and ask how long you would have to wait for the average to mean something.
**Shape (derived from the subject, not a question list):** one grid that **grows**. Start at 4x4 (the average wanders to zero), then 6, 8, 10 and 16 across the film; the same program at each size; the free-energy picture (one valley, then two) is drawn from the measured histogram of m at each size, not from the formula. Ends where the flips stop on the large grid, with the formula as the explanation, not the opening.
**Beats (about 10-12):** cold open (average zero, snapshot ordered); the rule of the grid; what the average hid (histogram with two humps); the free-energy valley (what "lower free energy" means, built from the histogram); the flip counted; growing the grid (flips collapse); the exact answer against our measure (|m| 0.911 on both); above Tc (one hump, the average is honest); what this does and does not say (not water; finite grid; one model); the viewer's own average.
**Short:** one grid, one arc: average zero, snapshot ordered, the two humps, the flips stopping as it grows.
**Tone:** first person, learning register; own measurements first, theory as explanation; no claim beyond Ising.

## 6. Uniqueness (five axes: claim, teachable move, shape, hook, vocabulary)
- **Fellows:** `git grep` over `fellows/` on all 105 cached remote refs for phase transition, free energy, Landau, Gibbs: only a quantum-materials video (one fact-check row about a disputed impurity result) and a project-planning phrase. No fellow has this topic. Branches pushed since 2026-11-29 are **not yet covered**; that gap must be closed by read-only GitHub API GETs before any build (Weeks 32 and 33 did this).
- **Library:** the only version of this topic is the `youtubers-` template; no Ising, magnetism or symmetry-breaking folder exists.
- **Our earlier films (Weeks 15 to 33):** no narration or angle file uses Ising, ferromagnet, symmetry breaking, order parameter, Landau, double well or supercooling. Nearest in spirit: Week 32 "the right variable from resistance, not charge" and Week 21/27 films about averages; to be checked with the lint on the drafts. The claim here (a mean can cancel across two states) and the object (a growing lattice) are not in them.

## 7. Risks and decisions for Tanmay
1. **Channel-safety:** Week 33 dropped `youtubers-` / `vox-` library folders as remakes of third-party channels. This folder holds only the generic Medhavy template, and our film would be entirely our own code, data and wording, but the folder name suggests a third-party source. **Your call**: proceed on that basis, or redraw.
2. **Physics scope:** the film must not say Ising is water or that real materials behave as the 2D model; the continuous (Ising) and first-order (water) difference is stated once.
3. **Evidence plan:** a committed-style `MEASUREMENTS.md` from our own C program (several seeds, 4 to 16+ grids, T below, near and above Tc, flip counts with spread), compared with Onsager and Yang; no outside data.
4. **Watch items:** no politics; no copied third-party visuals; "average" language checked against Weeks 21 and 27 before Gate P.
