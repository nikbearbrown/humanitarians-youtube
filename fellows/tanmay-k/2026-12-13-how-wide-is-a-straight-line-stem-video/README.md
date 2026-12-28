# Week 35 topic video

*How Wide Is a Straight Line?* Tanmay K. (GitHub `Tanmay-Kulk`), in for Humanitarians AI.
Text and code only. The two masters are uploaded to YouTube.

## The topic

**Chosen topic: `claude-for-design/kolmogorov-turbulence-spectrum`** in the `humanitarians-youtube` repository (library film: "Kolmogorov Turbulence: The -5/3 Power Law Hidden in Chaos"). The library version is a generic slider template with no measurement, no stated range and no equation; our film starts from the same subject and builds everything else itself:

- **Selection:** a random draw over library topics that no fellow (including us) has covered, with read-only commands only (`TOPIC-DECISION.md`, which also lists what that check did not cover).
- **Angle:** *a power law is a claim about a range. We fitted a straight line to the energy spectrum of our own simulated turbulence and the slope depended on where the window sat: from -2.7 to -6.6 on one grid, never at the predicted -5/3 (about -1.67). On bigger grids the same window gives a slope closer to -5/3, because the range gets longer as the Reynolds number grows. The check is to divide the spectrum by the line and see whether what is left is flat.* Boundaries are in `ANGLE.md`.
- **Method the film teaches:** before trusting an exponent, (1) ask over what range it holds, (2) divide the data by the line and look for a flat stretch, (3) slide the window and watch the slope.
- **Measurements:** our own solver (`experiment/solver.py`): three-dimensional incompressible Navier-Stokes in a periodic cube, pseudo-spectral, constant-power forcing at the largest scales, on 32³, 64³ and 96³ grids with viscosity set so every grid resolves the smallest eddies equally (Taylor-scale Reynolds number 17.5, 32.7, 47.2). Seven self-tests pass (`experiment/test_solver.py`). Energy in equals energy out to under 0.1%. No grid has a flat stretch longer than two shells of wavenumber; the fitted slope on 64³ runs from -2.7 to -6.6 as the window moves; at the same window start (wavenumber 3) the slope is -4.50, -2.67 and -1.77 on the three grids; the ratio of the large to the small scale is 12.9, 20.9 and 28.6, following the textbook Reynolds-number-to-the-three-quarters scaling within about 10%. Results and every caveat are in `MEASUREMENTS.md`. The 96³ run is the least converged (5 averaging time units against 20), one seed per grid, and the Reynolds numbers are low.
- **Public values** (each with its source in `FACTCHECK.md`): Kolmogorov's 1941 theory (Proc. R. Soc. A 434, 1991 translation), the constant of about 1.5, the compensated-spectrum test, Kraichnan 1967 (two-dimensional turbulence is different), Orszag and Patterson 1972 (the method). Pope's and Frisch's books were not opened, and page numbers inside the cited papers were not checked; the rows that depend on them say so.
- **Scope, stated in both films:** our solver, finite periodic grids, three-dimensional flow, three Reynolds numbers. The films never say our runs show the -5/3 range, and say nothing about weather, aircraft, rivers or any real flow. A 128³ run was planned and not run.

## The files

| | Film | Format | Audio |
|---|---|---|---|
| **Long** | How Wide Is a Straight Line? | 3840x2160 · 30 fps · 3:54 (233.6 s) | -14.1 LUFS, true peak -2.3 dBFS |
| **Short** | How Wide Is a Straight Line? (Short) | 2160x3840 · 30 fps · 2:19 (138.8 s) | -14.0 LUFS, true peak -2.3 dBFS |

Narration is Kokoro `am_onyx` (speed 1.0 long, 0.93 Short). Visuals are original code-drawn animations of our own runs; the type is Arial and Menlo (macOS system fonts); colours are tagged BT.709.

**Structure:**
- **Long:** one spectrum that widens. Two slopes from one line (B00), what a spectrum and the claimed law are (B01), the fluid we built (B02), the smallest grid where no line exists (B03), dividing the line out (B04), sliding the window (B05), growing the grid (B06), how long the range should be and how long ours is (B07), what this does and does not say (B08), a three-step check for the viewer (B09) and a sign-off (B10).
- **Short:** one continuous scene on one spectrum: the slope read twice (S01), what the law claims and who made it (S02), three grids at three Reynolds numbers (S03), the smallest grid where no line exists (S04), the same data in a different window (S05), the flatten test (S06), the same window on a bigger grid (S07), and how wide the range is, with the film's title (S08); the last frame returns to the first, so it loops.

## How it was checked

| | Long | Short |
|---|---|---|
| Review | script, stills, motion and compiled-master review, measured gates (`PROOF-REVIEW.md`): teaching 12/12, production gate PASS | the same: Shorts rubric 12/12, 11-point gate 11/11 |
| Gate P (narration) | signed 2026-12-13 (`PEDAGOGY.md`) | signed 2026-12-13 (`PEDAGOGY.md`) |
| Numbers | each figure traced to our own run or a cited source in `FACTCHECK.md` | same |

## Records in this folder

`TOPIC-DECISION.md`, `ANGLE.md`, `READ-ALOUD.md` and `READ-ALOUD-SHORT.md` (the signed narration), `beat_sheet.json` and `beat_sheet-short.json` (narration, picture plan and measured timing per beat; voice `am_onyx`), `FACTCHECK.md`, `MEASUREMENTS.md` with its code and run logs in `experiment/` (the raw spectra files are not staged; `experiment/analysis.json` holds the analysed numbers), `PEDAGOGY.md`, `FRICTIONAL.md`, `PROOF-REVIEW.md`.

## Links

| | Link |
|---|---|
| Long film (YouTube) | <!-- YOUTUBE_LINK_LONG --> (when published on YouTube, this placeholder will be updated) |
| Short (YouTube) | <!-- YOUTUBE_LINK_SHORT --> (when published on YouTube, this placeholder will be updated) |
