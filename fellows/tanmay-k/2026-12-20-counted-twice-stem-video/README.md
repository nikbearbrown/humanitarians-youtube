# Week 36 topic video

*Counted Twice.* Tanmay K. (GitHub `Tanmay-Kulk`), in for Humanitarians AI.
Text and code only. The two masters are uploaded to YouTube.

## The topic

**Chosen topic: `claude-for-finance/nbb-behavioral-debiaser`** in the `humanitarians-youtube` repository (library film: "Reference Class Forecasting: Replacing Hope with Base Rates"; sibling `ma-synergy-haircut`). The library reel applies three bias corrections to one illustrative deal. Our film starts from the same subject and asks the question the reel does not: can separately measured corrections simply be added up?

- **Selection:** the topic was chosen by Tanmay. A read-only sweep of fellows' folders, branches and code on `origin/main` found no film on the angle (`TOPIC-DECISION.md`, which also records the angle we dropped, winner's curse, because a fellow's film already covers it, and what the checks did not cover).
- **Angle:** *a haircut measured on one cause alone, from past cases, also carries the effect of every cause that travels with it. Add three such haircuts and the total overshoots the true correction by one, plus the correlation for each other cause (one plus two times the correlation, for three causes): 1.8 times too much at a correlation of 0.41. Measure the causes together and the total is right. Boundaries are in `ANGLE.md`.*
- **Method the film teaches:** for each adjustment on a list, (1) which past cases was it measured from, (2) were the other causes equal in the cases with and without it, (3) do any two come from the same cases; call each independent, overlapping or can't tell. A final beat has the viewer guess before the answer: with more data, does the stacked total move toward the truth?
- **Measurements:** our own simulation (`experiment/measure.py`, seeded, about 11 seconds): log overstatement as the sum of cause effects plus noise; single-cause haircuts against a joint fit. Stacked-to-true ratio against correlation for two to six causes (the rule 1 + (k-1) r held to within 0.0022), unequal effects, present/absent causes (1.39, 1.82, 2.43 at measured correlations 0.19, 0.41, 0.71), a case where the rule breaks (opposed causes, ratio 0.20 at correlation minus 0.4), the pricing consequence (good deals accepted: 97%, 72%, 42%, 40% stacked against 97% fitted together), and the joint fit's spread (one cause's share wobbles 2.8 times as much as the total at correlation 0.9). Results and every check are in `MEASUREMENTS.md`.
- **Public values** (each with its source in `FACTCHECK.md`): omitted-variable bias, Wooldridge, *Introductory Econometrics*, 8th edition, section 3-3b (the section number and title were checked against the publisher-linked contents list; the book's text was not read, and no page numbers are cited).
- **Scope, stated in both films:** a simulation with causes I chose, effects that add and correlations I set. The films never say a real forecaster measures haircuts this way, never say how related real causes are, use a made-up deal and give no advice. Interactions between causes and non-Gaussian errors were not tested.

## The files

| | Film | Format | Audio |
|---|---|---|---|
| **Long** | Counted Twice | 3840x2160 · 30 fps · 4:28 (267.6 s) | -15.1 LUFS, true peak -2.1 dBFS |
| **Short** | Counted Twice (Short) | 2160x3840 · 30 fps · 2:10 (129.6 s) | -15.1 LUFS, true peak -2.2 dBFS |

Narration is Kokoro `am_onyx` (speed 1.0 for both). Visuals are original code-drawn animations of our own runs; the type is Arial and Menlo (macOS system fonts); colours are tagged BT.709. The narration is mastered with one fixed gain per film and a peak limiter (no dynamic loudness stage); the loudness target is therefore -15, not -14.

**Structure:**
- **Long:** one correction that grows. A fair deal turned down (B00), the question and the idea to test (B01), one reason and one honest haircut (B02), a second reason that travels with the first (B03), the stack (B04), the rule (B05), the case where the rule breaks (B05B), the pretend deals (B06), the fix and a pause-and-guess trap (B07), report the total not the split (B08), what this does and does not say (B09) and the viewer's three-question check (B10).
- **Short:** one continuous scene on one price tag: the deal turned down (S01), what a haircut is (S02 to S03), the gap that holds both causes (S04), stacked haircuts and the rule (S05 to S06), the cost to the deals (S07), the fix and the trap (S08 to S09), what the model does not say (S10) and the viewer's question with the long film's title (S11); the last frame returns to the first, so it loops.

## How it was checked

| | Long | Short |
|---|---|---|
| Review | script, stills, motion and compiled-master review, measured gates (`PROOF-REVIEW.md`): teaching 12/12, production gate PASS | the same: Shorts rubric 12/12, 11-point gate 11/11 |
| Gate P (narration) | signed 2026-12-24; one line added afterwards (`PEDAGOGY.md`) | signed 2026-12-24; one line changed afterwards (`PEDAGOGY.md`) |
| Numbers | each figure traced to our own run or a cited source in `FACTCHECK.md` | same |

## Records in this folder

`TOPIC-DECISION.md`, `ANGLE.md`, `READ-ALOUD.md` and `READ-ALOUD-SHORT.md` (the narration), `beat_sheet.json` and `beat_sheet-short.json` (narration, picture plan and measured timing per beat; voice `am_onyx`), `FACTCHECK.md`, `MEASUREMENTS.md` with its code and results in `experiment/`, `PEDAGOGY.md`, `FRICTIONAL.md`, `PROOF-REVIEW.md`.

## Links

| | Link |
|---|---|
| Long film (YouTube) | <!-- YOUTUBE_LINK_LONG --> (when published on YouTube, this placeholder will be updated) |
| Short (YouTube) | <!-- YOUTUBE_LINK_SHORT --> (when published on YouTube, this placeholder will be updated) |
