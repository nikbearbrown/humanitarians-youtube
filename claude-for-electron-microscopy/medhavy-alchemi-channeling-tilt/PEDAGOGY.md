# PEDAGOGY.md — alchemi-channeling-tilt (TEM Chapter 15, ALCHEMI)

## Concept
Under strong (dynamical) diffraction the beam-electron intensity inside a
crystal takes on the crystal's periodicity. Tilting slightly to either side
of the Bragg position moves the intensity peaks onto one set of planes or
the other. In NiAl the {100} planes alternate pure Ni and pure Al, and X-ray
emission is localized near the nuclei, so tilt swaps which element's X-rays
dominate. A dissolved third element's X-rays follow the sublattice it sits
on: that is ALCHEMI.

## Physics check (against tem/chapter-15/2_Alchemi.mdx)
- "When you orient your crystalline specimen in a TEM such that the electron
  diffraction is strong ('dynamical'), the spatial distribution of the beam
  electrons takes on the periodicity of the crystal and varies across the
  projected unit cell" -> B01 narration and the teal wave/shading, whose
  period is exactly one Ni+Al repeat.
- "Figure 15.1 shows the {100} planes in a NiAl crystal. The crystal planes
  are alternately pure Ni and pure Al." -> B02 first sentence; slab drawn as
  alternating Ni/Al planes seen edge-on.
- "If you tilt a NiAl specimen about the {100} Bragg position, the beam
  electrons are channeled along the Ni atoms (s - ve) or the Al atoms
  (s + ve)." and "Thus for s – ve Ni X-rays preponderate and for s + ve, Al."
  -> B00 hook (signals trade dominance), B02 narration, dial s < 0 -> peaks on
  Ni, s > 0 -> peaks on Al (the half-period shift).
- "(The origin is conventionally taken on the heavier atom ...)" -> why the
  s < 0 site is Ni; respected, not narrated (exclusion: no s formalism).
- "characteristic X-ray emission, which is also localized to near the atom
  nuclei, is enhanced for s - ve" -> B02 last sentence ("X-ray emission is
  localized near the atomic nuclei").
- "If we dissolve a third element into the NiAl, we can deduce from this type
  of experiment which sublattice it has chosen to inhabit." -> B03.
- "ALCHEMI stands for Atom Location by Channeling Enhanced Microanalysis" ->
  B03 last sentence and the final on-screen title.
- No numbers appear anywhere (the source gives no tilt magnitude, so the
  narration says only "slightly"; the hook tilt angle is a drawing choice).

## Simplifications a reviewer may notice
- The hook (B00) shows the slab physically rotating while the beam arrows stay
  fixed; afterwards tilt is represented only by the s dial. The direction of
  the hook rotation that gives "Ni up" is arbitrary (the source gives none).
- Bar heights are drawn proportional to the wave intensity at each plane type
  (a qualitative picture of "X-ray emission follows the intensity at the
  nuclei"), not computed signal ratios.
- Placing the third element on Al sites is an illustrative choice (source
  notes say so); the source states only that the sublattice can be deduced.
- The wave is drawn as a simple cosine; no Bloch-wave detail.

## Audit against the bar
- **Single tension:** same spot, same composition, yet tilt swaps which
  element's X-rays dominate.
- **Single resolution:** the beam intensity has the crystal's period and tilt
  slides its peaks between the Ni and Al planes; X-rays come from the atoms
  under the peaks.
- **One primary visual object:** the Ni/Al slab (never translates after B00).
- **<=6 elements per scene:** B00: slab, labels, beam arrows, two bars (4).
  B01: slab, wave+shading, label, dimmed bars (4). B02: slab, wave+shading,
  dial, bars (4). B03: slab with guests, wave, dial, three bars, bracket,
  title (6).
- **Self-contained:** needs only "diffraction", "X-rays" and "atomic planes".
- **Exclusions honored:** no Bloch waves, s appears only as dial labels, no
  partition algebra, no EDS hardware, no zone-axis channeling, no history.

## Style compliance
- Medhavy palette on white; Ni SLATE, Al GOLD (ink-stroked, never text),
  third element CRIMSON, beam intensity TEAL, labels INK. Unbranded, formal
  register, am_michael 0.85. Portrait only: B00Q question card + PT Sans
  captions; all content above y = -2.3.

## VERDICT: PASS
