# SOURCES — Ep. 19, *galactic-archaeology*

Register: Pragmatist. Audience: STUDENTS. Spine: when to use AI and when not.
Every source below was read for its claims and **rewritten**, never parroted —
DOUBLE-CHECK LAW. Corrections applied during fact-checking are logged at the
bottom.

---

## Primary — the data

**Gaia Collaboration, Vallenari et al. (2023).** *Gaia Data Release 3:
Summary of the content and survey properties.* A&A 674, A1. arXiv:2208.00211
→ ~1.8 billion sources; **585,416,709** five-parameter astrometric solutions;
882,328,109 six-parameter; **33,812,183** radial velocities. DR2 carried
7,224,631. Used in B03.

## Primary — the method

**Lövdal, S. S., Ruiz-Lara, T., Koppelman, H. H., Matsuno, T., Dodd, E., &
Helmi, A. (2022).** *Substructure in the stellar halo near the Sun. I.
Data-driven clustering in integrals-of-motion space.* A&A 665, A57.
arXiv:2206.11248
→ Halo sample within 2.5 kpc of the Sun; **single linkage in (E, Lz, L⊥)**
with a statistical significance test; **67 clusters above 3σ**, holding
~**12%** of the halo sample; 232 velocity-space subgroups via HDBSCAN. Used in
B08, and its method is the family the episode's own toy mirrors.

**Dodd, E., et al. (2022).** The Gaia DR3 follow-up to the above.
arXiv:2206.11248 (companion) → **89** significant clusters. Logged here, not
narrated; the episode quotes the EDR3 number whose method it mirrors.

## Primary — the result

**Helmi, A., Babusiaux, C., Koppelman, H. H., Massari, D., Veljanoski, J., &
Brown, A. G. A. (2018).** *The merger that led to the formation of the Milky
Way's inner stellar halo and thick disk.* Nature 563, 85–88.
doi:10.1038/s41586-018-0625-x
→ Gaia-Enceladus. Progenitor "slightly more massive than the Small Magellanic
Cloud" at infall; mass ratio ~4:1; merger ~**10 Gyr** ago; debris covers
nearly the entire sky. Used in B04 (as the real-world warrant for the toy's
sky coverage) and B08.

**Belokurov, V., Erkal, D., Evans, N. W., Koposov, S. E., & Deason, A. J.
(2018).** *Co-formation of the disc and the stellar halo.* MNRAS 478, 611.
→ The independent "Gaia Sausage" discovery: the same population seen as a
highly radial velocity-space structure. Consulted; it is the reason the toy's
satellite is built as a **radial** merger rather than a coherent stream.

## Primary — the counter-example

The Hercules stream, as an overdensity in local velocity space with an
**internal dynamical** origin:

- **Dehnen, W. (2000)** — the 2:1 outer Lindblad resonance of a fast bar.
- **Pérez-Villegas, A., et al. (2017)** — stars trapped around the bar's
  Lagrange points; "Revisiting the Tale of Hercules."
- **Asano, T., et al. (2020)** — the trimodal structure explained by bar
  resonances. arXiv:2005.14049
- **D'Onghia, E., & Aguerri, J. A. L. (2020); Hattori, K., et al. (2019)** —
  metallicity-based arguments against the fast-bar picture, favouring a
  decelerating slow bar. MNRAS 484, 4540.
- **N-body work** finding Hercules-like features from 4:1 and 5:1 OLRs.

→ Used in B09. The episode deliberately does **not** pick a winner among
these: its claim needs only what they all share — the clump is internal
dynamics, not a swallowed galaxy. The origin remains contested.

## Background, consulted

**Neukum-style note:** none applies here. The potential used in the toy is a
textbook spherical logarithmic halo, Φ(r) = v₀² ln r, v₀ = 220 km/s; the
conservation of E and L in a spherically symmetric potential is standard
classical mechanics (Binney & Tremaine, *Galactic Dynamics*), not a result
being attributed to anyone.

---

## Corrections applied during fact-checking

1. **The toy satellite was built wrong the first time.** Given one shared
   orbital plane with a tight inclination spread, it traced a band across
   29% of the sky — a coherent stream, not Gaia-Enceladus — and `sky.png`
   would have shown a visible pattern in exactly the beat that says there
   isn't one. Rebuilt as a **radial** merger (low angular momentum, broad
   plane orientation) after Belokurov et al.'s "Sausage" result, it reaches
   86% sky coverage *and* a tighter integrals-of-motion clump.
2. **The clustering was nearly scored with the wrong cut.** `maxclust` made
   single linkage chain everything into one cluster, reporting 100%
   completeness at ~15% purity in *both* spaces — a result that would have
   shown no difference at all between them. Switched to a distance cut, the
   same value in both spaces.
3. **The sky projection put the Galactic centre on the seam.** Longitude was
   computed as `arctan2(dy, dx)`, which places the centre at l = ±180 and
   piles the densest part of the Galaxy against both edges of the plot. That
   looks like structure and is purely a choice of origin. Fixed to measure
   longitude from the Sun→centre direction.
4. **"585 million" was nearly described as "all of Gaia's stars".** It is the
   five-parameter subset; the total catalogue is ~1.8 billion and the
   six-parameter count is a separate 882 million. The screen labels each row.
5. **The 92%/67/89 numbers come from different papers and were nearly
   mixed.** 67 clusters is the EDR3 study (Lövdal et al. 2022); 89 is the DR3
   follow-up. The narration quotes one and SOURCES records both.
6. **The Hercules origin was nearly stated as settled.** It is not. The
   narration says "the leading explanation", and the beat's claim is narrowed
   to the part all the competing models agree on.
7. **Chemistry was kept out entirely.** Real cluster confirmation leans
   heavily on metallicities, which is Ep. 14's subject and explicitly fenced
   off by `ideas.md`. The episode's falsification beat was chosen to be
   purely dynamical for that reason.

## Determinism

`assets/gen_gaia.py` is seeded (1901, 1902, and 7 for the dendrogram drawing)
and asserts nine claims before writing. Same seeds → identical plates every
render. No network access, no paid API, no key. Total spend for this episode:
**$0.00.**
