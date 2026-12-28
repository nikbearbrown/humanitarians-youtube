# Frictional Log: counted-twice (Week 36 topic video, long and Short)

**Record provenance:** drafted 2026-12-24 with Claude from this folder's records and the session's own measurements, after the work was done rather than while it happened. **Reviewed by Tanmay.** Every entry points at the record it comes from.

## 2026-12-24: a sweep that looked clear and was not
- **Work and expectation:** check that the first angle (the winner's curse) was untouched before building.
- **Where it resisted:** the first search ran on a local checkout that was 1,607 commits behind `origin/main` and reported zero hits; a search of `origin/main` found a fellow's film on exactly that mechanism.
- **What was done:** the angle was dropped, the correction is recorded in `TOPIC-DECISION.md`, and every later sweep ran on `origin/main` (and a final one through the GitHub API before staging).

## 2026-12-24: a wrong sentence in our own write-up
- **Where it resisted:** `MEASUREMENTS.md` said the stacked total "has the smaller spread"; the fact-check pass found the joint total's spread was smaller at 30 cases.
- **What was done:** the sentence was rewritten to the measured fact (more data, more certainty in the wrong answer) and became the trap beat (`FACTCHECK.md`, claim 10).

## 2026-12-24: the first loudness stage caused the "whaa"
- **Where it resisted:** the per-beat loudness normalisation moved the gain by 4.84 dB inside a beat; a gain-curve measurement against the same compressed signal showed it.
- **What was done:** the narration is rebuilt from the raw synthesis with one fixed gain per film and a peak limiter; the gain now moves by 0.78 dB, pauses are not lifted, and every beat end and Short line end decays to silence with no step (`PEDAGOGY.md`).

## 2026-12-24: the voice said something other than the page
- **Where it resisted:** a respelling of "AI" made the voice say "uh-eye"; and "point four one, forty-two" was heard as the decimal 0.4142.
- **What was done:** the respelling was removed and "percent" was added after the two figures (v2.1 and v3.1); Whisper then heard the figures separately.

## 2026-12-24: a number that cost a PROOF point
- **Where it resisted:** the PROOF script review scored the long film 7/12 and the Short 9/12 (a 42% shown without its condition, type under 30 px on every Short beat, a loop that did not close, a bare "ask Claude").
- **What was done:** eight script edits and five still edits were applied and re-measured; a negative-correlation case was added to the measurements so the rule could be seen to fail, not only to hold.

## 2026-12-24: a renderer that drew text differently
- **Where it resisted:** the first review compile used the Homebrew Python, whose Pillow draws text differently from the one that rendered the approved stills (and a footer guard crashed the render).
- **What was done:** the compile runs with the default Python, and all 23 end-state stills were checked pixel-identical to the approved ones before motion was trusted.

## 2026-12-24: pictures that did not move, and silences at the joins
- **Where it resisted:** the motion audit found stretches of up to 6.5 s with nothing moving (Short S04) and the freeze scan found two of 2.5 to 2.7 s in the long film; the first review render had six silences of 0.90 to 0.95 s between beats and two of 1.0 s in the Short.
- **What was done:** labels and a scan band now start with the first cue, an opening name card was added, beat tails are trimmed by 0.50 s and the Short's gap is 0.30 s; the longest unchanged picture is 0.9 s (Short) and 2.3 s (long) and no silence of 0.9 s or more remains except the deliberate guess pause.

## 2026-12-24: a render stopped half way
- **Where it resisted:** Tanmay asked to stop the 4K render partway; two clips were cut off mid-write.
- **What was done:** the two partial files were removed and the compile now skips finished clips, so it resumed exactly where it stopped.

## 2026-12-24: the last two PROOF points
- **Where it resisted:** the final review scored both films 11/12: the long film's viewer was told the trap and not made to guess, and the Short named a working title.
- **What was done:** a pause-and-guess beat (with a 2.4 s pause and a three-option panel) and the confirmed title; both masters were re-rendered and every gate re-run (`PROOF-REVIEW.md`).
