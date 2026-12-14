# Week 33 topic video

*The Input Grew by One Digit.* Tanmay K. (GitHub `Tanmay-Kulk`), in for Humanitarians AI.
Text and code only. The two masters are uploaded to YouTube.

## The topic

**Chosen topic: `claude-for-design/knapsack-pseudopolynomial`** in the `humanitarians-youtube` repository (library film: "Knapsack's Hidden Exponential: One Zero, Ten Times Slower"). Our film starts from the same title claim and puts numbers and a reason behind it:

- **Selection:** a draw over topics no fellow (including us) has covered, with read-only commands only (`TOPIC-DECISION.md`).
- **Angle:** *a dynamic-programming knapsack does work proportional to the value of its capacity, but the size of the problem is the number of digits that write the capacity down; one more zero is one more digit and ten times the work.* Boundaries are in `ANGLE.md`.
- **Method the film teaches:** before calling an algorithm fast, ask what its input is (a number's value or the digits that write it down), count the digits, and ask what one more digit does to the work; plus one rule done on paper (work is items times capacity; each extra digit is ten times the work).
- **Measurements:** our own C program (`experiment/knapsack.c`, results in `MEASUREMENTS.md`), 50 items, capacities from 1,000 to 100,000,000: cells filled 47,047; 472,854; 4,706,430; 47,243,424; 467,036,505; 4,687,981,229, each added zero multiplying the cells by 9.89 to 10.05. The clock is not exactly ten (about 9 to 10 times per zero up to a million, about 13 after). Three methods agree on 200 of 200 small problems. One program on one machine; no claim about which real problems are hard.
- **Public values** (each with its source in `FACTCHECK.md`): Erickson's free *Algorithms* textbook (Chapter 12), University of Washington CSE 417 slides, UIUC CS 583 notes and MIT 6.890 lecture 2 notes, for the definitions of pseudo-polynomial time and of weakly and strongly NP-hard problems.

## The files

| | Film | Format | Audio |
|---|---|---|---|
| **Long** | The Input Grew by One Digit | 3840x2160 · 30 fps · 3:41 (221.0 s) | -14.8 LUFS, true peak -1.9 dBTP |
| **Short** | The Input Grew by One Digit (Short) | 2160x3840 · 30 fps · 1:50 (110.2 s) | -14.6 LUFS, true peak -1.9 dBTP |

Narration is Kokoro `am_onyx` at natural speed. Visuals are original code-drawn animations; the type is Arial and Menlo (macOS system fonts); colours are tagged BT.709.

**Structure:**
- **Long:** the extra zero, what was built, the problem and its table (with the question of what the size of the problem is, asked before any run), the counted ladder, how clean the ten is, the clock, the wrong ruler, a sum on paper, where this sits in the textbooks, what this is not, and a three-step task.
- **Short:** one scene with a persistent capacity | digits | cells strip: the extra zero, the problem, the table, the ladder, the wrong ruler, the check and the question "fast against what?"; the last frame returns to the first, so it loops, and it ends on the long film's exact title.

## How it was checked

| | Long | Short |
|---|---|---|
| Rubric | teaching rubric /12 + production gate | Shorts rubric /12 + measured compiled-file gate |
| Result | 12/12, every measured check passes (`PROOF-REVIEW.md`) | 12/12, every measured check passes (`PROOF-REVIEW.md`) |
| Gate P (narration) | signed 2026-11-27 (`PEDAGOGY.md`) | signed 2026-11-27 (`PEDAGOGY.md`) |
| Numbers | each figure traced to our own run or a cited source in `FACTCHECK.md` | same |

## Records in this folder

`TOPIC-DECISION.md`, `ANGLE.md`, `READ-ALOUD.md` and `READ-ALOUD-SHORT.md` (the signed narration), `beat_sheet.json` and `beat_sheet-short.json` (narration, picture plan and measured timing per beat; voice `am_onyx`), `FACTCHECK.md`, `MEASUREMENTS.md` with its code in `experiment/`, `PEDAGOGY.md`, `FRICTIONAL.md`, `PROOF-REVIEW.md`.

## Links

| | Link |
|---|---|
| Long film (YouTube) | <!-- YOUTUBE_LINK_LONG --> (when published on YouTube, this placeholder will be updated) |
| Short (YouTube) | <!-- YOUTUBE_LINK_SHORT --> (when published on YouTube, this placeholder will be updated) |
