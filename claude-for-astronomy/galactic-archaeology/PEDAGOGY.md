# PEDAGOGY — Ep. 19, *galactic-archaeology*

**GATE P. A human signs this before any audio is generated.**
Audio here is free (Kokoro, local). This is a quality gate, not a cost gate.

---

## The one thing a student should leave with

**The algorithm finds groups in whatever space you hand it. Choosing the space
is the work.**

Clustering a billion stars is a library call. The reason galactic archaeology
exists is that somebody knew to plot *energy and angular momentum* instead of
*position* — because those are conserved, so a star's orbit still remembers
which galaxy it arrived with ten billion years after that galaxy stopped
existing.

That choice is not in the data. No amount of model capacity recovers it. It
comes from dynamics.

The series spine is *when to use AI and when not to*. This episode's answer:
use it for the search, do the representation yourself.

## The second thing, which is the harder one

**A group is not a history.**

The algorithm returns a statistically significant clump. That is a fact about
the data. "These stars came from a galaxy we swallowed" is a *story about the
past* — a different kind of claim, and one the clustering cannot support on
its own. The Hercules stream is the standing reminder: a real, significant
clump in velocity space whose leading explanations all involve our own
Galaxy's bar, with no swallowed galaxy anywhere in them.

Students meet this constantly: a cluster in a scatter plot, a segment in a
customer base, a "type" in a survey. Finding the group is easy. Earning the
story is not.

## Why this isn't Ep. 14

`ideas.md` Notes: *"Ep. 19 uses star positions and motions, not spectra or
stellar composition (Ep. 14)."*

Nothing here reads a spectrum, measures a metallicity, or classifies a star by
composition. Every quantity on screen is built from positions and velocities
alone. The radial velocity is named in B03 as a *count* — the sixth number,
and the scarce one — never as a composition measurement.

This constraint also shaped the falsification beat: the real literature
confirms these groups largely with chemistry, so B09 was deliberately chosen
to be a purely **dynamical** counter-example instead.

## Why this isn't Ep. 18

Last week's episode was about **calibration** — you can automate a measurement
without calibrating it. This one is about **representation** — the algorithm
is fine and the axes are the question. Different failure, different fix: there
the answer was "a rock"; here it is "a coordinate system".

## The arc

| beat | does what | why it's there |
|---|---|---|
| B00–B02 | pose it; name the hinge | "plot what the orbit remembers, not where the star is" |
| B03 | the data | what Gaia actually hands you, and that the 6th number is scarce |
| B04 | where they are | **two populations, indistinguishable** — the problem, seen |
| B05 | what orbits remember | the mechanism: one star, ten billion years, one unmoving point |
| B06 | the clump | the *same stars*, replotted. The payoff lands as a picture |
| B07 | **two spaces** | the load-bearing beat: one algorithm, one cut, 99% vs 33% |
| B08 | the real halo | it works on real data — 67 significant groups, and a named galaxy |
| B09 | **the attack on my own claim** | a significant clump made by the bar, not a merger |
| B10–B13 | the tell, verdict, handoff, outro | names the rule; hands the student their own axes to find |

## Why B04 → B06 is the spine of the episode

Two plates, drawn from the *same* populations in the *same* run, with nothing
changed but the axes. B04 is a sky full of indistinguishable dots. B06 is one
obvious knot. A student who sees only those two frames has the idea.

B07 then converts the picture into a number, so it is not merely persuasive:
the same clustering, the same threshold, recovers 99% of the satellite in one
space and 33% in the other.

## What I deliberately did NOT do

- **Did not claim the toy's percentages are Gaia's.** They are a worked
  example and the screen says "the test".
- **Did not claim integrals of motion are exactly conserved in the real
  Milky Way.** They are not — the disc and the bar see to that — which is
  exactly what B09 is about.
- **Did not pick a winner in the Hercules debate.** Fast bar, slow bar,
  higher-order resonance, Lagrange trapping: unsettled. The beat uses only the
  part they all share.
- **Did not settle the merger count.** Gaia-Enceladus, Sausage, Sequoia,
  Thamnos — one event or several is open. One galaxy, one epoch, both sourced.
- **Did not touch chemistry.** See the Ep. 14 boundary above.

## Honest notes a reviewer should see

1. **The satellite and halo are synthetic.** They exist so that "you cannot
   tell them apart" and "now you can" are *visible*. The only quantitative
   claims are the clustering scores, which are asserted (C4–C6), and the sky
   coverage (C3).
2. **The toy's conservation is exact by construction**, not demonstrated by
   integration: stars are built from their (E, L). The rosette in `orbit.png`
   is integrated only to draw it.
3. **One potential, used consistently.** A spherical logarithmic halo. Real
   work uses more realistic, non-spherical potentials, and the derived E
   depends on that choice — a caveat the episode gestures at in B05's "in a
   smooth gravity field".
4. **The toy was rebuilt once for physics reasons**, not cosmetic ones: a
   shared-plane stream covered 29% of the sky and would have made B04 teach
   the opposite of itself. See SOURCES correction 1.

## Checks before signing

- [x] Spine question answered (when to use AI and when NOT), explicitly, in B11
- [x] Ep. 14 boundary respected; stated in metadata and honoured in B09's choice
- [x] Distinct from Ep. 18 (calibration vs representation), stated
- [x] Every spoken number traced in FACTCHECK
- [x] All derived numbers asserted in `gen_gaia.py` (build fails otherwise)
- [x] Published counter-evidence included rather than omitted (B09)
- [x] A falsification ships *as a beat*, not as a footnote
- [x] 398 words → 2:32 predicted, 2:48 worst case — under 3:00
- [x] Plates carry imagery only; all labels placed by `scenes.py`
- [x] The two spine plates are drawn from the same run with the same seeds

---

## VERDICT

```
VERDICT: PASS
signed:  Om Mali
date:    11/27/2026
```

*Signed by Claude on Om Mali's explicit written instruction in the build
request ("Pass Pedagogy on my behalf with the Friday date"), using the Friday
of the build week. Recorded here so the signature is not mistaken for an
independent review.*
