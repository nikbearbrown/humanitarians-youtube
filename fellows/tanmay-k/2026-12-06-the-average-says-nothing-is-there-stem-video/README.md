# Week 34 topic video

*The Average Says Nothing Is There.* Tanmay K. (GitHub `Tanmay-Kulk`), in for Humanitarians AI.
Text and code only. The two masters are uploaded to YouTube.

## The topic

**Chosen topic: `claude-for-design/youtubers-phase-transition-free-energy`** in the `humanitarians-youtube` repository (library film: "Phase Transition: Free Energy"). The library version is a generic template with no model and no measured number; our film starts from the same subject and builds everything else itself:

- **Selection:** a random draw over library topics that no fellow (including us) has covered, with read-only commands only (`TOPIC-DECISION.md`).
- **Angle:** *a small magnet can be about 91% lined up at every moment while its long-run average is about zero, because it keeps hopping between two equal resting states; the average hides the order, and how long you run decides what you see.* Boundaries are in `ANGLE.md`.
- **Method the film teaches:** before trusting a long-run average, ask whether the system has two or more equivalent resting states; plot how often each value shows up, not just its mean (or look at the average ignoring the sign); and ask how long you would have to wait for the average to mean something.
- **Measurements:** our own C program (`experiment/ising.c`, results in `MEASUREMENTS.md`): the two-dimensional Ising model on square grids from 4×4 to 16×16, temperatures 1.5, 2.0, 2.269 and 2.6, five seeds, 400,000 measured sweeps per run, 120 runs. At T = 2.0 the average ignoring the sign is 0.919 for 4×4 and 0.911 from 8×8 up, equal to the exact value; the long-run average of the score is near zero on the small grids; hops between the two valleys fall roughly threefold for every two rows added (2,126; 628; 230; 85; 34; 3 for 4 to 16). The 4×4 results agree with an exact count of all 65,536 states (`experiment/exact_4x4.py`). One program, one update rule, finite grids; the hop trend is a trend, not a law.
- **Public values** (each with its source in `FACTCHECK.md`): Onsager's 1944 critical temperature (2.269), Yang's 1952 exact alignment (0.911 at T = 2.0), the free-energy link F(m) = −T ln P(m) from Landau and Lifshitz and from Newman and Barkema. Page and section numbers inside the cited books and papers were not checked (marked "page not checked" in `FACTCHECK.md`); the formulas and numbers were recomputed here.
- **Scope, stated in both films:** a model, not water (ice melting is a different kind of transition), not a real magnet, nothing claimed at the critical temperature.

## The files

| | Film | Format | Audio |
|---|---|---|---|
| **Long** | The Average Says Nothing Is There | 3840x2160 · 30 fps · 4:26 (265.9 s) | -14.1 LUFS, true peak -2.3 dBFS |
| **Short** | The Average Says Nothing Is There (Short) | 2160x3840 · 30 fps · 2:12 (132.2 s) | -14.0 LUFS, true peak -2.4 dBFS |

Narration is Kokoro `am_onyx` (speed 0.93 long, 0.80 Short). Visuals are original code-drawn animations of our own runs; the type is Arial and Menlo (macOS system fonts); colours are tagged BT.709.

**Structure:**
- **Long:** one grid that grows. The average and the moment, the rule of the grid, what the average hid (two humps), the free-energy valleys built from the histogram, the hop counted, growing the grid, the exact check against Onsager and Yang, the hot side, what this is not, and a task for the viewer.
- **Short:** one scene on one grid: a magnet whose average is zero, the grid and its score, two humps, two valleys, growing the grid, and the question "does it have two places to rest?"; the last frame returns to the first, so it loops, and it ends on the long film's exact title.

## How it was checked

| | Long | Short |
|---|---|---|
| Review | stills, motion and compiled-master review, measured gates (`PROOF-REVIEW.md`) | the same, plus the 11-point Shorts gate (`PROOF-REVIEW.md`) |
| Gate P (narration) | signed 2026-12-06 (`PEDAGOGY.md`) | signed 2026-12-06 (`PEDAGOGY.md`) |
| Numbers | each figure traced to our own run or a cited source in `FACTCHECK.md` | same |

## Records in this folder

`TOPIC-DECISION.md`, `ANGLE.md`, `READ-ALOUD.md` and `READ-ALOUD-SHORT.md` (the signed narration), `beat_sheet.json` and `beat_sheet-short.json` (narration, picture plan and measured timing per beat; voice `am_onyx`), `FACTCHECK.md`, `MEASUREMENTS.md` with its code in `experiment/`, `PEDAGOGY.md`, `FRICTIONAL.md`, `PROOF-REVIEW.md`.

## Links

| | Link |
|---|---|
| Long film (YouTube) | <!-- YOUTUBE_LINK_LONG --> (when published on YouTube, this placeholder will be updated) |
| Short (YouTube) | <!-- YOUTUBE_LINK_SHORT --> (when published on YouTube, this placeholder will be updated) |
