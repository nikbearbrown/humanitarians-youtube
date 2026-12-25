# Week 36 work video: "The Day Moves the Line"

**What this is:** the weekly work video for Tanmay K. (`tanmay-kulkarni` on GitHub), on a change to the Mycroft repository: a new recipe, `n8n-risk-management-agent`, built in sample mode. Every company and number is invented sample data; nothing here is investment advice.

## The contribution
[nikbearbrown/mycroft#123](https://github.com/nikbearbrown/mycroft/pull/123), merged as `33b7d1cfe` (the week of 2026-12-14 to 2026-12-20): all six steps in sample mode, twelve sample sets, a Python port of the workflow's three code nodes checked against the workflow's own JavaScript (824 runs: 672 identical, 152 where both throw the same message, 0 different), a gate check that can fail, self-tests (56 checks, 34 deliberate breaks). New files only (136 added, 0 modified); the recipe is untouched and still marked draft; no live call.

## The angle
The workflow's stop-loss line is widened by one day's price move, so a threshold built from the input it judges can retreat past it. On one invented position (60 shares, cost 120, price held at 102) the verdict is SELL up to a move of 5.62 and TRIM 25% from 5.63. The film shows why, tests the rule's prediction at two other prices, and ends with a three-step check for any threshold built from the number it judges. See `ANGLE.md`.

Text only. The two masters live in the shared Google Drive.

## Files
| File | What it is |
|---|---|
| `beat_sheet.json`, `beat_sheet-short.json` | long film: 11 beats; Short: 9 lines; narration, on-screen intent, cue times (Kokoro voice `am_onyx`) |
| `ANGLE.md` | the work, the claim, how it differs from earlier films |
| `READ-ALOUD.md`, `READ-ALOUD-SHORT.md` | the narration of record, Gate P signed (long v1.2, Short v2) |
| `FACTCHECK.md`, `PEDAGOGY.md`, `FRICTIONAL.md` | claims against the code, with how to reproduce them; rubric log; where the work resisted |
| `PROOF-REVIEW.md` | four stages: script, stills, audio and motion, final measured masters |

## How it was checked
Long 3840x2160, 30 fps, 3:59, -15.1 LUFS / -2.1 dBTP; Short 2160x3840, 30 fps, 2:27, -15.1 LUFS / -2.5 dBTP. Shorts gate: 11 of 11 checks pass. Both films score 12 of 12 on the teaching rubrics (`PROOF-REVIEW.md`).

## Links
- Long film (Drive): <!-- DRIVE_LINK_LONG -->
- Short (Drive): <!-- DRIVE_LINK_SHORT -->
- Long film (YouTube): <!-- YOUTUBE_LINK_LONG -->
- Short (YouTube): <!-- YOUTUBE_LINK_SHORT -->
