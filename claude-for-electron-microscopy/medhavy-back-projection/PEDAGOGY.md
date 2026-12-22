# PEDAGOGY.md — back-projection (TEM Chapter 12, Electron Tomography)

## Concept
A projection sums an object along parallel lines. Back-projection smears each
projection back through an empty volume along the same direction, giving a
band of rays; summing bands from several directions makes intensity build up
where they cross, at possible locations of the object. A single Gaussian is
well described by two projections; a six-Gaussian object needs sixteen to
reach a similar certainty. Raw back-projection is hazy; weighting sharpens it.

## Physics check (against the textbook, 12.2)
- "If a projection is the act of summing an object along a given line L, a
  backprojection is what will arise if we sum that projection back through a
  volume at the projection angle. This leads to a set of rays, of varying
  intensity, crossing the volume in a single direction" -> B00, B01.
- "If we then sum two such backprojections from different directions, an
  increase in total intensity will be observed where the two sets of rays
  cross, which will coincide at a possible location of the original object"
  -> B02, near-verbatim ("possible location").
- Fig. 12.5: "With just 2 projections the single Gaussian is well described
  however, for the more complex object it takes 16 projections to reach a
  similar certainty"; "as the object becomes more complex, as here from 1 to 6
  Gaussians, more projections are required before any certainty about the
  object can be reached" -> B02 last sentence, B03 ("six blobs", "sixteen",
  "as certain as").
- Fig. 12.6: "A raw backprojection ... leads to a hazy and indistinct
  reconstruction. However, when we r-weight the reconstruction ... the
  returned reconstruction is much improved" -> B04 ("raw: hazy",
  "weighted: sharp"). No filter, ramp or Fourier picture is shown.
- "the more complex the object, the more projections we require" -> B03 first
  sentence.
- The "ghosts" wording is the storyboard's illustration of crossings at empty
  positions; the source does not use the word. Intermediate counter steps 4
  and 8 are pacing only; the source names only 2 and 16.

## How the images are computed (honest, not drawn by hand)
- Object: sums of isotropic 2D Gaussians on a 220 x 220 grid.
- Projections of Gaussians are computed analytically; each back-projection is
  BP(x, y) = p(x cos t + y sin t), summed over evenly spaced angles over the
  half-circle (2, 4, 8, 16 angles). Display = sum normalised to its maximum.
- The B04 "weighted" image applies a ramp (r-weighting) filter to each
  projection before summing (filtered back-projection), negatives clipped.
- B01-B02 bands are thin rays with opacity proportional to the profile; the
  B02 gold spot shows only where the summed intensity exceeds what either band
  alone reaches, i.e. where the intensities add.

## Audit against the bar
- **Single tension:** a flat shadow loses depth, yet the object can be rebuilt.
- **Single resolution:** the object appears where the smears agree, and more
  angles separate true locations from chance crossings.
- **Fixed anchor:** the square reconstruction field never moves or resizes.
- **<=6 elements per scene** (square, object/image, profile(s), bands, label,
  counter).
- **Exclusions honored:** no Radon equations, no projection-slice theorem, no
  r-weighting derivation, no SIRT/ART, no algorithm comparison.

## Style compliance
- Teal = true object (brief reference only), crimson and slate = individual
  back-projections, gold (into crimson for the brightest) = summed intensity,
  ink = labels. Unbranded, am_michael 0.85, portrait B00Q card + captions.

## VERDICT: PASS
