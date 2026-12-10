# SOURCES — Ep. 20, *trajectory-search*

---

## Primary — the physics this reel implements

**Standish, E. M., "Keplerian Elements for Approximate Positions of the
Major Planets."** JPL Solar System Dynamics.
→ The 1800–2050 element set and secular rates in `traj.ELEM`. Every planet
position in the episode comes from here. (F1)

**Bate, Mueller & White, *Fundamentals of Astrodynamics*; Vallado,
*Fundamentals of Astrodynamics and Applications*.**
→ The universal-variable Lambert formulation and the Stumpff functions
C2/C3 in `traj.lambert()`, and the element-set/Kepler's-equation route used
to check it in `traj.tof_from_elements()`. (F2)

**ESA Advanced Concepts Team — GTOP database.**
<https://www.esa.int/gsp/ACT/projects/gtop/>
→ The multiple-gravity-assist problem formulation this build implements:
legs as Lambert arcs, flybys as a shared-periapsis two-hyperbola solve, cost
as summed v∞ plus flyby Δv. ESA's own recommendation out of that work was to
use **differential evolution** for space trajectory design — i.e. a global
method, which is what B07/B08 demonstrate the need for. The GTOP *Cassini2*
page lists the best known solution at **8.405 km/s** (Schoen, Sept 2008),
improving an 8.530 km/s entry from May 2008 — margins of a hundred metres
per second, found years apart, in a landscape of the kind B07 draws.
→ Not quoted on screen. It is the reason the episode's experiment is posed
the way it is. (F5, F7)

**GTOC — Global Trajectory Optimisation Competition**, originated in ESA's
ACT from an idea by Dario Izzo.
→ Background only; no number taken.

---

## Context — read, used to shape the script, not put on screen

**NASA, Cassini mission pages** (trajectory, gravity assists, navigation).
<https://science.nasa.gov/mission/cassini/gravity-assists>
→ Launch 15 Oct 1997, Venus/Venus/Earth/Jupiter flybys, Saturn arrival
1 Jul 2004, 6.7-year VVEJGA. Kohlhase: *"Cassini's mass was so large that we
couldn't have gotten to Saturn without VVEJGA."* (F12)

**Caltech alumni / NASA APPEL, on Gary Flandro and the Grand Tour.**
<https://www.alumni.caltech.edu/awardees/2018-5-27-gary-flandro-ms60-phd67>
→ The ~175-year outer-planet alignment; Neptune flight cut from ~30 years to
12. (F13)

**Porkchop-plot background** — Wikipedia's *Porkchop plot*; NASA Trajectory
Browser user guide; Menzio & Colombo (AAS 18-621) on porkchop analysis.
→ Confirmed the standard definition (contours of C3 over departure ×
arrival, each point one Lambert solution) and the standard caveat (pure
two-body patched conics; planetary and third-body perturbations ignored).

**KTH mission-design report**, Earth–Mars Lambert optimum: departure
1 Nov 2026, arrival 4 Sep 2027.
→ Used **only** as an external cross-check on this build's solver, which
lands one day away. A student report, treated as corroboration and not as
authority, and its number is not on screen. (F3)

---

## Corrections and decisions logged (DOUBLE-CHECK LAW)

1. **The episode's original thesis was wrong, and the data said so.** The
   first design was "the global optimum is a knife edge; prefer a robust
   one", built on an Earth–Mars porkchop. Computed, that landscape is a
   broad bowl: a ±10-day launch slip costs 183 m/s at the optimum, and the
   most slip-tolerant alternative saves only 25 m/s. There was no knife edge
   to find. The episode was rebuilt around what the computation did show.

2. **Mercury replaced Mars as the destination** for the same reason — it is
   where a flyby stops being an optimisation and becomes the difference
   between possible and impossible (18.60 → 13.66 km/s; 376× → 78× in mass
   ratio).

3. **The expected "direct is easy, assisted is hard" contrast is not real.**
   Local descent fails on *both* landscapes. The honest contrast is
   feasibility (100% vs 7.7%) and cost, and the shared result is that
   downhill does not work on either. The script says that.

4. **The direct-landscape descent rate is not quoted**, because it moved
   28/600 → 1/600 → 12/600 as the grid step changed. Only the two
   grid-stable numbers are spoken. (F7)

5. **The assisted departure window was widened** from 18 months to 2.5
   years. The first run put its "global" minimum in the very last departure
   column — a grid boundary reported as a minimum. Caught by looking at the
   plate, not by any gate.

6. **The flyby Δv is charged at periapsis, not at infinity.** The
   at-infinity form is simpler and would have made every assisted route look
   more expensive — i.e. would have biased the comparison *toward* the
   episode's conclusion. The Oberth-correct form is used.

7. **`fuel.png` was redrawn from a log axis to a linear one.** On a log axis
   an exponential is a straight line, which reads as "proportional" — the
   exact opposite of the beat. Every number on it had been correct.

8. **`land.png`'s colour ramp was inverted.** It ran opacity up with cost,
   so cheap routes rendered near-white and were indistinguishable from the
   cream cells that mean "no route exists" — the two things the plate exists
   to separate, in almost the same colour.

9. **`assist.png` was redrawn.** The resultant speeds were free-floating
   bars beside the triangles meant to produce them, so the construction
   never visibly closed.

10. **Voyager's Grand Tour was dropped from the falsification beat.**
    Sources disagree on 1964 vs 1965 and on 175 vs ~180 years. A
    falsification built on a number that drifts between sources is weaker
    than one this build recomputes, so B09 uses the 1000 km clearance test
    instead.

11. **"Degrees" is spelled out.** EB Garamond has no degree sign; Ep. 09
    rendered a missing glyph as stray digits.

12. **No model names, no version numbers, no counts that drift.** Nothing in
    this episode dates, by design — the physics and the arithmetic are the
    whole content.

---

## Spend

```
$0.00
```

Kokoro `af_bella` (local) · Manim CE · Remotion · PIL · numpy. No key is read
by any step of this build. Fellow Tier throughout.
