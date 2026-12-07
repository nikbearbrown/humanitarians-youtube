# Week 34 work video: "Weight on Paper"

**What this is:** the weekly work video for Tanmay K. (`tanmay-kulkarni` on GitHub), on two changes to the Mycroft repository's `what-if-simulation-agent` recipe. Every company and number is invented sample data; nothing here is investment advice.

## The contribution
- [nikbearbrown/mycroft#101](https://github.com/nikbearbrown/mycroft/pull/101), merged as `dd6f9f9`: steps 2, 4 and 6, a run audit (170 comparisons: 113 agree, 0 differ, 57 not available), three invented fixture sets, three self-tests.
- [nikbearbrown/mycroft#102](https://github.com/nikbearbrown/mycroft/pull/102), merged as `6de4fc7`: an input sensitivity map that changes one input at a time across its accepted range and counts the distinct answers (`data/verified/what-if-simulation-agent/sensitivity/`).
Both are new files only, sample mode, no live call.

## The angle
A declared weight does not say how often an input moves the answer. Growth is a ramp that stops, price-to-earnings is one step, debt-to-equity is worth a fifth of one simulator's score yet changed the recommendation in 19 of 300 requests, and five inputs never moved it. The film ends by handing the viewer the method for their own score. See `ANGLE.md`.

## Files
| File | What it is |
|---|---|
| `beat_sheet.json` | the long film: 12 beats, narration, on-screen intent, cue times, voice (`Kokoro am_onyx`) |
| `beat_sheet-short.json` | the Short: 7 lines, its own script, voice and speed (0.8) |
| `ANGLE.md` | the work, the claim, how it differs from earlier films |
| `READ-ALOUD.md`, `READ-ALOUD-SHORT.md` | the signed narration of record |
| `FACTCHECK.md` | every claim and its committed source |
| `PEDAGOGY.md` | Gate P verdict log |
| `FRICTIONAL.md` | where the work resisted, and what was done |
| `PROOF-REVIEW.md` | the four review stages and the measured masters |

## Structure
Ten horizontal strips, one per input, on screen from the first frame to the last; one lights as the narration reaches it. Long film: cold open, what this is, the method, growth, price-to-earnings, debt-to-equity (with a held question), the five that never move it, all ten strips, my own step-4 line measured, what this is not, your turn, sign-off. Short: one continuous scene, one arc, ending on the viewer's question.

## How it was checked
Two measured masters: long 3840x2160, 30 fps, 4:35, −14.86 LUFS / −2.32 dBTP; Short 2160x3840, 30 fps, 2:03, −14.89 LUFS / −2.36 dBTP, 11 of 11 Shorts checks. Rubric 12 of 12 on both, my own reading of my own work. Details and limits in `PROOF-REVIEW.md`.

## Links
- Long film: <!-- YOUTUBE_LINK_LONG -->
- Short: <!-- YOUTUBE_LINK_SHORT -->
