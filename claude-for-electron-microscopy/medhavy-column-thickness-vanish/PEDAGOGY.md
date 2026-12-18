# PEDAGOGY.md — column-thickness-vanish (TEM Chapter 10, Exit-Wave Interpretation)

## Concept
Under channeling, each atom of a column acts as a thin lens and the electron
wave is refocused at a periodic depth, the extinction distance. Plotted in the
complex (Argand) plane, the column's exit wave moves around a circle that
starts at the origin (the entrance wave); at the extinction distance it is back
at the origin, so the column is invisible. The circle's radius is the same for
every atom type; only the angular step per atom differs (Au about 8x Si).

## Physics check (against the textbook, 10.4)
- 10.4.1: "consider each atom as a thin lens ... By passing 'through' successive
  lenses, the electron wave is focused at periodic distances. This periodic
  distance is called an extinction distance" -> B01, near-verbatim; lens
  outlines and the repeating waist envelope follow Fig. 10.6.
- 10.4.1: "when the crystal thickness is equal to the extinction distance, the
  exit wave is equal to the entrance wave we would have if the column had
  disappeared. This effect is called dynamical extinction" -> B00 (the '='
  comparison) and B02's "the column is invisible".
- 10.4.2: "each pixel is plotted as a point in a complex plane" ... "a circular
  locus which starts at the origin and centers on the x-axis. The point of the
  origin (0,0) represents the entrance wave (zero thickness)" -> B02 visuals and
  narration. The circle is drawn centred on the negative Re axis with the point
  moving upward (counter-clockwise) first, matching Fig. 10.10.
- 10.4.2: "The radius of the circle should be identical for all atom types. The
  constant angular increment corresponds to an extra atom in the column which is
  different for each atom type" -> B03 "same radius", per-atom discrete steps.
- Fig. 10.10: "The angular increment of a single Au atom is about eight times
  that of a single Si atom" -> B03 narration and on-screen "Au ~ 8 x Si". The
  only number in the video. No Z values are stated (storyboard source note).
- Drawing choices (not claims): eight atoms per extinction distance and the
  Si step angle are arbitrary drawing units; nothing on screen gives them a
  value.

## Simplifications a reviewer might flag
- Fig. 10.10 plots EW - 1; the narration follows the text's wording ("the
  complex exit wave ... the origin represents the entrance wave"), so the
  plotted point is the exit wave relative to the entrance wave.
- The real loci are not perfect closed circles (Fig. 10.10 shows some
  spread); drawn as an ideal circle as the text describes.

## Audit against the bar
- **Single tension:** more crystal, yet the column can disappear.
- **Single resolution:** the exit wave goes round a circle and returns to the
  entrance wave at the extinction distance.
- **One primary visual object:** the atom column (B00-B02) handing off to the
  Argand circle (B02-B03), which never changes radius.
- **<=6 elements per scene:** B00: column, beam, two wavefronts, empty outline,
  '=' (6). B01: column, lenses, envelope, bracket+label (4). B02: column,
  marker, axes, circle trail, dot, label (6). B03: axes, circle, Si dot, Au dot,
  wedges, labels (6).
- **Exclusions honored:** no channeling derivation, no eigenstates, no
  Schrodinger analogy, no defocus circles, no Sigma5/STO examples, no XRD.

## Style compliance
- Medhavy palette on white; atoms CRIMSON, beam/circle TEAL, marker/bracket
  GOLD (thick lines only), Si dot SLATE, text INK. Unbranded, am_michael 0.85.
- Portrait only: B00Q question card + PT Sans captions; content above y=-2.3.

## VERDICT: PASS
