# PEDAGOGY.md — eftem-vs-stem-eels-cube (TEM Chapter 13, EFTEM)

## Concept
Energy-loss chemical mapping fills a three-dimensional block of counts (two
position axes, one energy-loss axis). EFTEM records a whole image at once
through an energy-selecting slit and steps the slit: parallel in space, serial
in energy. STEM-EELS spectrum imaging records a whole spectrum at one probe
position and steps the probe: parallel in energy, serial in space. In
principle both fill the same block, cut along perpendicular directions.

## Physics check (against the textbook, 13.2 and Fig. 13.1)
- "In scanning probe-based techniques, such as ... EELS spectrum-imaging, a
  focused electron beam is scanned across your specimen's area of interest,
  acquiring spectral (and hence chemical) data at each point in order to build
  up spatial information in a serial manner" -> B02.
- "EFTEM analysis records energy-selected images using parallel, fixed-beam
  illumination in TEM mode, with spectral information integrated over a
  particular energy-loss range as defined by an 'energy-selecting slit'. So,
  spatial information is recorded in a parallel manner, whilst spectral ...
  information is probed serially by acquisition of (typically) a number of
  images separated in energy loss" -> B01 (slit window, stepped, sheets drawn
  with gaps because the images are separated in energy loss).
- Fig. 13.1: "Energy-filtered TEM acquires spatial information in parallel,
  while sampling energy-loss space in a serial manner. Conversely, STEM EELS
  spectrum-imaging captures parallel spectra whilst serially stepping the
  electron probe" -> B03 captions ("parallel in space, serial in energy" /
  "parallel in energy, serial in space").
- B00 (block of counts: two position axes + energy loss) is the shared frame
  of Fig. 13.1's data cube; "the energy each electron lost" is the energy-loss
  axis. No numbers are used anywhere.
- "In principle" (B03) follows the storyboard source note: in routine use
  EFTEM samples a few energy windows rather than filling the axis completely.

## Simplifications a reviewer might flag
- The cube is schematic (4 energy sheets, a coarse x-y grid); no real pixel or
  channel counts are implied.
- B02 covers only half the base (the raster is cut short for time), as the
  storyboard specifies.

## Audit against the bar
- **Single tension:** one method grabs every pixel at once, the other every
  energy at once, yet they target the same dataset.
- **Single resolution:** they slice the same block along perpendicular
  directions.
- **Fixed anchor:** the cube, same oblique projection throughout.
- **<=6 elements per scene:** B00 cube, labels, cell, callout. B01 cube, beam,
  slit, sheets, label. B02 cube, probe, columns, label. B03 two cubes, fills,
  captions, outline.
- **Exclusions honored:** no filter optics, no dose/read-out, no Table 13.1, no
  drift correction, no XEDS.

## Style compliance
- Teal = EFTEM, crimson = STEM-EELS, gold = slit and highlighted cell (fills or
  thick bars with ink stroke), slate = shared-block outline, ink = cube edges
  and text. Unbranded, am_michael 0.85, portrait B00Q card + PT Sans captions.

## VERDICT: PASS
