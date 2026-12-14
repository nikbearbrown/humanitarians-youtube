# FACTCHECK — Ep. 19, *galactic-archaeology*

Every number spoken or shown, traced either to a published source or to a line
of `assets/gaia.py` that `assets/gen_gaia.py` asserts. Nine claims are
asserted at generation time; if any fails, no plate is written.

Full citations in `SOURCES.md`.

---

## F1 — "nearly two billion stars … five hundred eighty-five million … only thirty-four million" (B03)

**Status: PUBLISHED.**

Gaia DR3 (ESA, 2022):

| quantity | value |
|---|---|
| total sources | ~1.8 billion |
| **five-parameter** astrometric solutions | **585,416,709** |
| six-parameter solutions (adds pseudo-colour) | 882,328,109 |
| sources with a **radial velocity** | **33,812,183** |

The narration says "full astrometry" for the five-parameter count and "the
sixth number" for the radial velocity. That is the real structure of the
dataset: position, parallax and two proper motions come from the spacecraft's
astrometry; the line-of-sight velocity needs a spectrum-derived Doppler shift
and is available for far fewer stars.

**Boundary care.** Naming the radial velocity does not take this episode into
Ep. 14's territory. The episode uses the *number*, never a composition, a
temperature or a classification. Nothing on screen reads a spectrum.

## F2 — the DR2 → DR3 jump (on screen, B03)

**Status: PUBLISHED, ratio DERIVED and asserted (C8).** DR2 carried
**7,224,631** radial velocities. 33,812,183 / 7,224,631 = **4.7×**.

## F3 — "you cannot tell them apart … 86% of sky cells" (B04)

**Status: TOY, asserted (C3).** The synthetic satellite lands in **86%** of
12 × 6 equal-area sky cells — a shell, not a patch.

This is the toy reproducing a real, cited property rather than inventing one:
Helmi et al. (2018) and later reviews describe Gaia-Enceladus debris as
covering nearly the entire sky. The *number* 86% belongs to the simulation and
the screen does not attribute it to Gaia.

**A modelling error caught and fixed.** The first version gave the satellite
one shared orbital plane with a tight inclination spread. That is a coherent
*stream*, and it traced a band across the sky — **29%** of cells — which would
have made the beat teach the opposite of itself. The real Gaia-Enceladus is
the other kind of object: its defining signature is that the orbits are nearly
**radial**, so angular momentum is low, `Lz` sits near zero, and stars pass
through the inner Galaxy from every direction. Rebuilt that way, the toy gets
both the tight integrals-of-motion clump *and* genuine sky coverage. The
physics fixed the plate; the plate did not fix the physics.

## F4 — "its energy and its angular momentum never change" (B05)

**Status: EXACT, not simulated.**

In any spherically symmetric potential, energy and the full angular-momentum
vector are constants of the motion. `gaia.py` uses a logarithmic halo,
Φ(r) = v₀² ln r with v₀ = 220 km/s, which is spherical and gives a flat
rotation curve.

**The stars are constructed FROM their (E, L)**, so conservation here is exact
by construction rather than demonstrated by numerical integration — there is
no integration error to quote. The rosette in `orbit.png` *is* integrated, by
quadrature, purely to draw the picture.

**What the real Galaxy does.** The Milky Way is not spherical — there is a
disc and a bar — so energy and `Lz` are only *approximately* conserved, and
`L⊥` less so. The narration says "in a smooth gravity field", not "in the
Milky Way", and B09 is precisely the beat about what the bar does to this.

## F5 — "a third … twenty-eight percent … ninety-nine and ninety" (B07)

**Status: TOY EXPERIMENT, asserted (C4, C5, C6).** The episode's worked
example, and its central claim.

One algorithm (single-linkage), **one threshold** (0.15 in standardised
coordinates), the **same stars**, run in two spaces:

| space | completeness | purity | cluster size |
|---|---|---|---|
| energy + angular momentum (E, Lz, L⊥) | **99%** | **90%** | 288 |
| position (x, y, z) | **33%** | **28%** | 306 |

Both spaces are standardised to zero mean and unit variance per axis first, so
the shared threshold means the same thing in each and neither space gets an
advantage from its units. The scored cluster is the one with the best F1
against true membership — the most generous possible reading of what the
algorithm found in that space.

**A methodological trap, recorded.** Cutting the dendrogram by cluster *count*
(`criterion="maxclust"`) measures nothing here: single linkage answers by
chaining everything into one giant cluster plus singletons, giving 100%
completeness at ~15% purity in **both** spaces. The distance cut asks the
question the method is actually for — what is connected at this density — and
it is the same cut in both spaces.

**Not claimed:** that these percentages describe real Gaia data, or that
single linkage is the best available method. They describe this toy, and the
screen labels the beat as a test.

## F6 — "sixty-seven significant groups … about an eighth of the sample" (B08)

**Status: PUBLISHED.**

Lövdal et al. (2022), A&A 665, A57 — a halo sample within 2.5 kpc of the Sun
built from Gaia EDR3 astrometry plus ground-based radial velocities, clustered
by **single linkage in (E, Lz, L⊥)** and scored with a statistical
significance test. Result: **67 clusters above 3σ**, holding about **12%** of
the stars in the halo sample. The same work separates 232 velocity-space
subgroups with HDBSCAN.

The method in the episode's own toy is deliberately the same family as the
one in this paper.

**Also true, and on screen in SOURCES rather than narration:** the DR3
follow-up (Dodd et al. 2022) reports **89** clusters. The narration quotes the
67 because it names the EDR3 study whose method the toy mirrors.

## F7 — "a galaxy that hit us ten billion years ago" (B08)

**Status: PUBLISHED.**

Helmi et al. (2018), *Nature* 563 — Gaia-Enceladus. The abstract describes the
inner halo as dominated by debris from an object that at infall was "slightly
more massive than the Small Magellanic Cloud", with a mass ratio around 4:1
against the Milky Way, and places the merger around **10 Gyr** ago.

**Care taken.** The narration says "about ten billion years" and nothing more
precise. The event is also called Gaia-Sausage-Enceladus, and whether it was
one merger or several distinct events (Sequoia, Thamnos) remains open. The
episode names one galaxy and one epoch, both of which are what the source
says, and claims nothing about the count of events.

## F8 — "the Hercules stream … the leading explanation is our own galaxy's bar" (B09)

**Status: PUBLISHED, AND EXPLICITLY CONTESTED — which is why it is the beat.**

The Hercules stream is a well-established overdensity in local velocity space.
The leading explanations are **resonances with the Galactic bar**: Dehnen's
2:1 outer Lindblad resonance for a fast bar; corotation trapping for a slower
bar; higher-order (4:1, 5:1) outer Lindblad resonances in N-body work;
Lagrange-point trapping. A metallicity-based study argues against the
fast-bar picture and favours a decelerating slow bar.

**The origin is not settled**, and the narration says "the leading
explanation" rather than naming a mechanism. What the episode needs is only
the part every one of these papers agrees on: this clump is **internal
dynamics, not an accreted galaxy** — so a significant clump in velocity space
is not by itself evidence of a merger.

This is the episode's own falsification test and it ships as a beat, not a
footnote.

## F9 — "same stars, same instant, nothing added" (B02, B06)

**Status: TRUE BY CONSTRUCTION.** `sky.png` and `iom.png` are drawn from the
*same* two populations in the same run of `gen_gaia.py`, with the same seeds.
Nothing is filtered, re-weighted or re-drawn between them. Only the axes
change — which is the entire episode.

---

## Claims deliberately NOT made

- **Nothing about spectra, metallicity or composition.** `ideas.md` draws the
  Ep. 19 / Ep. 14 boundary exactly there. Every quantity on screen is built
  from positions and velocities. In the real literature these groups are often
  *confirmed* with chemistry; the episode does not go there, and its own
  falsification beat is purely dynamical.
- **Not claimed that the toy's percentages are Gaia's.** They are a worked
  example and labelled as a test.
- **Not claimed that integrals of motion are exactly conserved in the real
  Milky Way.** They are not — the disc and bar see to that — and B09 is about
  one consequence.
- **Not claimed that the merger count is settled.** One galaxy, one epoch,
  both sourced.
- **Not claimed that single linkage is the best method.** It is the family the
  cited paper uses.
- **Not dated:** no data-release version is described as "the latest", no
  model names, no counts that drift.
