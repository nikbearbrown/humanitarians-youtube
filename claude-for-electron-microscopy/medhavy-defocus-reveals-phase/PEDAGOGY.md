# PEDAGOGY.md — defocus-reveals-phase (TEM Chapter 9, Focal-Series Reconstruction)

## Concept
A thin (phase) object changes only the phase of the electron wave, so an
ideal ("neutral") microscope records I = 1 everywhere. In the complex plane
the image keeps only the projection onto the real axis; the scattered part of
a weak phase object points along the imaginary axis and projects to zero. A
lens phase shift chi rotates the projection axis, the scattered part acquires
a non-zero projection, and contrast appears. Several projection angles
(several defocus values) rebuild real and imaginary parts: a tomographic
recording of the wavefunction.

## Physics check (against tem/chapter-9)
- 9.3.1: "a 'neutral' microscope, which does nothing other than magnify";
  "Because I(r) = A^2(r), the real-space phase information ... is completely
  lost. Taking the POA wavefunction from Eq. 9.1, we find I(r) = 1, meaning
  that the image contains absolutely no information about the object!" ->
  B00, on-screen "I = 1". Narration says "ideal image" (storyboard source
  note: the result is for the neutral microscope, not "any in-focus image").
- 9.2 (POA/WPOA, Eq. 9.1/9.2): thin object -> phase modulation, amplitude
  unchanged; in the WPOA "the real part represents the undiffracted incoming
  beam, the imaginary part is directly proportional to the projected crystal
  potential" -> B01 "a unit part, plus a small part scattered by the object
  ... points along the imaginary axis". The unit arrow is long, the scattered
  arrow short (WPOA: real part "much larger than the imaginary part").
- 9.3.1: "the collapse of the wavefunction thus corresponds to a projection of
  the complex numbers representing the wavefunction onto the real axis of the
  complex-number plane" -> "the image keeps only the shadow on the real axis".
- 9.3.2, Eq. 9.6/9.7: image-plane wave = object wave times exp(-i chi);
  I_L = 2Re(Psi_O) cos chi + 2Im(Psi_O) sin chi; "we can describe the linear
  imaging process directly in one single step as the projection of the
  initial object-plane wavefunction onto a rotated axis ... rotated by an
  angle chi away from the real axis"; "Only the relative rotation counts" ->
  B02 "equivalent to rotating the axis onto which the wave is projected"; the
  drawn shadow of the scattered arrow has length |s| sin chi, exactly the
  Im term of Eq. 9.7.
- 9.3.3: "if we change the focusing power (we defocus the lens), we change
  the shape of the wavefront"; "The total phase shift caused by spherical
  aberration and defocusing together is given by the aberration function chi"
  -> "A real objective lens, set to some defocus, adds a phase shift".
- 9.3.2: "taking linear images using different projection axes defined by
  chi, produces a direct tomographic recording"; "This is like traditional
  tomography techniques, where an object is recorded from different viewing
  directions ... restoring the initial object means re-assembling the
  different views" -> B03, near-verbatim.
- 9.3.2: "Having captured real and imaginary parts by two separate exposures,
  the full wavefunction could then be re-established" -> "real + imaginary ->
  full wavefunction".

## Simplifications a reviewer may question (stated, not hidden)
- One angle chi for one detail size: in a real lens chi depends on spatial
  frequency (Eq. 9.8 ff., "a constant phase shift chi for all spatial
  frequencies is not possible"), so the short shows the source's
  constant-phase-shift picture for a single spatial frequency, as the
  storyboard source notes require. The narration says "some defocus" and
  "viewing angles", not that defocus rotates the whole image uniformly.
- The phase shift chi acts on the scattered (diffracted) part; the drawn
  "shadow" is that of the scattered arrow only, which is what carries
  contrast. The rotated axis is drawn through the origin as in the source's
  rotated-axis view.
- The small image panel's contrast is illustrative (faint dots whose
  contrast is scaled by sin chi), not a simulated HRTEM image.
- Numbers on screen: only "1" (unit amplitude, I = 1), both from the source.

## Audit against the bar
- **Single tension:** the specimen changes the wave, yet the ideal image is blank.
- **Single resolution:** the image is a projection; rotating the projection
  axis (lens phase shift) gives the scattered part a shadow; several angles
  rebuild the whole wave.
- **One primary visual object:** the complex plane with the fixed unit and
  scattered arrows (B01 on); only the crimson projection axis moves.
- **<=6 elements per scene:** B00: wave, slab, phase bracket, amplitude
  bracket, image panel (5). B01: axes, unit arrow, scattered arrow, crimson
  axis, drop-line + shadow dot (5). B02: plane+arrows, rotated axis, arc+chi,
  defocus tag, shadow, image panel (6). B03: plane+arrows, three ghost axes
  with shadows, shadow stack, label (4).
- **Exclusions honored:** no CTF formula, no Scherzer/Cs, no Fourier-space or
  Friedel symmetry, no 3D helix, no POA derivation, no Zernike hardware.

## Style compliance
- Medhavy palette on white; scattered arrow TEAL, projection axis CRIMSON,
  unit arrow SLATE, shadows/arc GOLD (thick lines/dots only), text INK.
  Unbranded, formal register, am_michael 0.85. Content above y = -2.3.

## VERDICT: PASS
