# FACTCHECK — Ep. 20, *trajectory-search*

*The Search Spends Your Margin.* · claude-hai · Pragmatist · STUDENTS

Every number spoken or shown is listed here with where it comes from. The
rule this reel is built on: **nothing appears on screen that the build
cannot recompute.** Nine claims (C1–C9) are asserted in
`assets/gen_traj.py`; if any one fails, no plate is written.

**What is measured and what is modelled** is stated for each claim. This
episode's quantities come from a patched-conic model — the same model every
preliminary mission design starts from — and the episode says so on screen
(B06's citation) rather than implying these are flight-ready numbers.

---

## F1 — The ephemeris is real, not a circular-orbit stand-in · **C1**

Planetary positions come from Standish's Keplerian elements for 1800–2050
(JPL Solar System Dynamics, "Approximate Positions of the Major Planets"),
with secular rates, and Kepler's equation solved by Newton iteration.

Checked over 11 years at 7-day steps, every planet's heliocentric distance
stays inside its true perihelion–aphelion range:

```
mercury  0.307 - 0.467 AU      venus    0.718 - 0.729 AU
earth    0.983 - 1.017 AU      mars     1.381 - 1.667 AU
```

At J2000 the code gives Earth at 0.9833 AU moving 30.29 km/s — correct for
early January, four days after perihelion, and above the 29.78 km/s mean
exactly as it should be. **Status: verified, asserted.**

---

## F2 — The Lambert solver is checked by an independent calculation · **C2**

Each cell of a porkchop is one Lambert solve: given two positions and a
flight time, find the transfer orbit. The implementation is the
universal-variable formulation (Bate–Mueller–White, as presented by
Vallado), bisected on ψ and vectorised over the whole grid.

A solver that is subtly wrong produces a perfectly plausible-looking
porkchop, so it is checked against a calculation that **shares no code with
it**: recover the classical elements from each end state and integrate the
mean anomaly between them with Kepler's equation.

```
40 Earth->Mars transfers, 140-380 days
flight time reproduced to       9.4e-06 s
both endpoints on one orbit to  2e-14   (relative, in a and e)
```

**Status: verified, asserted.**

---

## F3 — Cross-check against a published Earth–Mars optimum

An independent sanity check on the whole chain. Running the same code on the
2026 Earth–Mars window gives a minimum total characteristic Δv of
**5.609 km/s**, departing **31 October 2026**, arriving **7 September 2027**,
311-day flight, C3 = 9.2 km²/s².

A KTH mission-design report gives the optimum Earth–Mars Lambert solution in
that window as departure **1 November 2026**, Mars arrival **4 September
2027**. One day in departure and three in arrival, from an entirely separate
implementation.

**This number does not appear in the episode.** It exists only to show the
machinery lands where other people's machinery lands. Noted because an
agreement found and not reported is as much a choice as a disagreement
suppressed. **Status: verified, corroborating.**

---

## F4 — Direct Earth→Mercury costs 18.60 km/s · **C3** — B00, B06, B08

Grid: departures 1 Jan 2027 → 1 Jul 2029 at 4-day steps; times of flight
70–250 days at 1.5-day steps. **27,360 transfers**, all of which exist.

```
best        18.60 km/s   depart 5 Nov 2027, 116-day flight
```

"Total Δv" here means **v∞ at departure + v∞ at arrival**, both as speeds
relative to the planet. It is the standard two-impulse characteristic cost
that a porkchop grades. It is **not** a launch-vehicle C3 budget and **not**
an orbit-insertion budget, and the episode never calls it either.

**Status: computed, asserted.**

---

## F5 — One Venus flyby costs 13.66 km/s, saving 4.94 · **C4** — B00, B03, B06

Same departure window. Leg-1 times 80–320 days, leg-2 times 60–400 days,
both at 4-day steps: **1,162,800 itineraries**.

```
best        13.66 km/s   depart 2 Jul 2028
                         Venus at +164 d, Mercury at +108 d  (272 d total)
            saves 4.94 km/s against flying direct
```

The flyby model is the standard preliminary one — the same model ESA's GTOP
problems are posed on. Two hyperbolas share one periapsis radius; bisect for
the radius that supplies exactly the bend the two legs demand; charge the
speed change **at periapsis**:

```
dv = | sqrt(v_out^2 + 2mu/r_p) - sqrt(v_in^2 + 2mu/r_p) |
```

Charging at periapsis rather than at infinity is the honest form — the
Oberth effect makes it genuinely cheaper there, and the conservative choice
would have **overstated** the cost of every assisted route, biasing the
comparison toward the episode's own conclusion. **Status: computed,
asserted.**

---

## F6 — 92.3% of the assisted itineraries do not exist · **C5** — B00, B02, B06

Of 1,162,800 assisted itineraries, **89,566 are feasible (7.7%)**. The
remaining 92.3% are not expensive — they are **impossible**: the flyby
cannot bend v∞ far enough even grazing Venus at the 300 km floor. The direct
grid, by contrast, is **100% feasible** — on departure × time-of-flight axes
every cell is a real transfer.

This is why `land.png` draws infeasible cells as bare page and B06 teaches
that legend out loud. **Status: computed, asserted.**

---

## F7 — Local descent finds the best route 0 times in 600 · **C6** — B07, B08

Steepest-neighbour descent: look at the 2N axis neighbours, step to the best
improvement, stop when none exists. The plainest local optimiser there is,
and the control in this experiment rather than a strawman.

```
assisted landscape (3-D)        0 / 600 starts reached the best route
flattened 2-D view (descent.png) 17 / 600
direct landscape (2-D)          12 / 600
```

**A disclosure.** The *direct* figure is grid-dependent: it ran 28/600 at
2-day arrival steps, 1/600 at 3-day flight-time steps, and 12/600 at the
1.5-day steps finally used. It is a property of how finely the surface is
sampled as much as of the surface. **It is therefore not spoken and not put
on screen.** The two numbers the episode does use — 0/600 on the assisted
landscape and 17/600 on the flattened view — were stable across every grid
tried.

`descent.png` draws 24 of the 600 flattened-view starts: the first 24 of the
random sample, not chosen, not filtered, not re-seeded. **Status: computed,
asserted, with the grid sensitivity disclosed.**

---

## F8 — The median descent lands at 32.0 km/s · **C7** — B08

The median of the 600 assisted descents is **32.0 km/s** — worse than the
18.60 km/s of simply flying direct and ignoring Venus. So local search on
this landscape is not merely slower than global search; it returns an answer
worse than not attempting the manoeuvre at all. That is the claim B08 makes,
and it is the one the bars show. **Status: computed, asserted.**

---

## F9 — The winner skims Venus at 463 km; 1000 km costs 1,507 m/s · **C8** — B09

The 13.66 km/s route needs a periapsis **463 km** above Venus — close to the
model's own 300 km floor, which was a free parameter typed into the problem
statement.

Restrict the search to routes with at least **1000 km** of clearance and the
best available becomes **15.17 km/s**: **+1,507 m/s**.

Same search, same grid, same algorithm; one constraint changed. This is the
episode's falsification beat and it is **computed, not cited**. **Status:
computed, asserted.**

---

## F10 — The rocket equation: 376× versus 78× · **C9** — B03

```
m_wet / m_dry = exp(dv / (g0 Isp)),  Isp = 320 s
18.60 km/s  ->  376 x dry mass      13.66 km/s  ->  78 x
```

Isp 320 s is a storable bipropellant stage — one representative number, used
only to turn Δv into a mass ratio on one plate, and named in that plate's
citation. The *ratio* 4.8× is what the beat claims and it is insensitive to
the exact Isp: at 300 s it is 5.3×, at 340 s it is 4.4×. The claim "a
quarter less speed, five times less rocket" holds across the range.

No real spacecraft does a Mercury mission on one chemical stage from a
standing start — these are characteristic costs, not a vehicle design. The
plate's job is the **shape** of the curve. **Status: computed, asserted.**

---

## F11 — Five trillion itineraries — B00, B05

```
sum over k = 1..4 of (4^k) x 200 launch dates x 40^(k+1) times of flight
  = 5.276e12
```

Deliberately the **naive** count: four flyby bodies, up to four flybys, 200
launch dates, 40 flight-time steps per leg, no pruning and no feasibility
test. It is the number a pruning method has to beat, not a claim about how
anyone actually searches. B05 says "itineraries to rule out" for that
reason. `ideas.md` describes this topic as "AI searching trillions of
possible trajectories"; the arithmetic is shown rather than borrowed.
**Status: computed, stated as naive enumeration.**

---

## F12 — Cassini's VVEJGA route — context only, not on screen

NASA records Cassini launching **15 October 1997**, flying past Venus
(April 1998 and June 1999), Earth (August 1999) and Jupiter (December 2000),
and reaching Saturn **1 July 2004** — a **6.7-year** VVEJGA trajectory.
Mission designer Charles Kohlhase: *"Cassini's mass was so large that we
couldn't have gotten to Saturn without VVEJGA."*

Sources differ on the second Venus flyby date (21 vs 24 June 1999), so no
date is spoken. **This episode does not put Cassini on screen** — it was
used only to confirm that "a flyby can make an otherwise impossible mission
possible" is a real engineering fact and not a framing invented for the
video. Logged because it shaped the script.

---

## F13 — Voyager's Grand Tour — context only, not on screen

Gary Flandro, working at JPL as a student in the mid-1960s, identified an
outer-planet alignment recurring roughly **every 175 years** that made the
Grand Tour possible, cutting a flight to Neptune from about 30 years to 12.

Sources disagree on 1964 vs 1965 for the discovery and one contemporary
quote gives "about 180 years" rather than 175. Because the figure is not
crisp across sources, **no Voyager number is spoken or shown.** It was
considered for the falsification beat and dropped in favour of F9, which
this build can compute and re-verify itself.

---

## F14 — What the episode does NOT claim

- **Not** that global optimisers are unreliable. The opposite: B11 says
  global search is the right tool here and gradient intuition is useless.
- **Not** that 13.66 km/s is a Mercury mission's real budget. It is a
  patched-conic characteristic cost on a coarse grid, and the real article
  (MESSENGER, BepiColombo) uses many more flybys and far longer cruises.
- **Not** that 463 km over Venus is unsafe. It is close to the floor the
  model itself was given; the point is that the floor was a free parameter
  nobody argued about, not that the number is wrong.
- **Not** that the search "cheated". B10 says explicitly that it did not.

---

## Boundary check against `ideas.md` Notes

`ideas.md` fences Eps. 16–28 off from 01–15. This episode designs a
**spacecraft's own route through gravity fields**. It does not:

- detect or predict the orbit of a natural body (**Ep. 08**),
- choose a driving path on a surface (**Ep. 06**),
- avoid debris in Earth orbit (**Ep. 15**),
- design hardware (**Ep. 11**).

The nearest neighbour is **Ep. 17**, scheduling a telescope's night — also
an optimisation episode. They share no quantity: Ep. 17 schedules
observations in **time** against weather and moonlight with the instrument
fixed on the ground; this designs a path through **gravity**, where the
decision variables are dates and flight times and the cost is Δv. No plate,
number or source is shared with any earlier episode.
