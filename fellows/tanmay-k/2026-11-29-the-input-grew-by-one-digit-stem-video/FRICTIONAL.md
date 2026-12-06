# Frictional Log — the-input-grew-by-one-digit (Week 33 topic video, long and Short)

**Record provenance:** drafted 2026-11-30 with Claude from this folder's records and the session's own measurements, after the work was done rather than while it happened. **To be reviewed by Tanmay.** Every entry points at the record it comes from.

## 2026-11-27 — A scan that would have taken eleven hours
- **Work and expectation:** read what the 35 branches that had moved since the cached refs contain, to be sure no fellow had covered knapsack.
- **Where it resisted:** the first script fetched every changed file with one API call each (220,892 entries). It ran for 5 hours 35 minutes without printing anything, then was stopped. The rewrite deduplicated by content hash (11,517 unique files, 3,608 not already in the local clone) and finished in about 12 minutes, but it used up GitHub's hourly quota once, and its first full run printed only the first 40 hits (all library folder paths) and hid the rest.
- **What was done:** waited for the quota to reset, reran printing every hit under `fellows/`: none mentioned knapsack (`TOPIC-DECISION.md`).

## 2026-11-27 — A definition that was not the one I assumed
- **Work and expectation:** cite Karp's 1972 list for "knapsack is NP-hard" and bin packing as the strongly NP-hard example.
- **Where it resisted:** the paper's KNAPSACK (problem 18) is the subset-sum form, not the optimisation problem the film runs; and the course notes read for bin packing prove only an approximation limit, not strong NP-hardness.
- **What was done:** Karp is not cited in the narration, bin packing was dropped for 3-Partition (Erickson, MIT 6.890), and the primary sources were read in full text (`FACTCHECK.md`). Downloaded files were deleted after use, as Tanmay asked.

## 2026-11-27 — The library's tidy "ten times slower" was not exactly true of the clock
- **Where it resisted:** the cells grew by ten within 1.14% every time, but the time grew by about 9 to 10 times only up to a million and about 13 times after that.
- **What was done:** the film says the cell count is the clean ten and the clock is "close to ten, then nearer thirteen", with the guess about fast memory labelled as untested; the run was repeated and the thirteen held (`MEASUREMENTS.md`).

## 2026-11-27 — Proof reviews of my own work
- **Where it resisted:** the script scored 9/12 (framework after the examples, no stated rule, a close that was a question); the stills showed the exact count while the voice said the rounded one ("about four hundred seventy-three thousand"); the B05 plan quoted first-run time factors while the picture drew the rerun's.
- **What was done:** reworded and reordered, a "said as" column added to B03, plan and FACTCHECK moved to the rerun figures (`PROOF-REVIEW.md`).

## 2026-11-29 — Motion: gaps, a static opening and seven slides
- **Where it resisted:** planned reveals left gaps of up to 15 s in the long film and 10 s in the Short, the Short's first 1.27 s did not move, and the Short read as seven separate layouts joined by dissolves.
- **What was done:** every drawn element was tied to a spoken cue, content-driven motion (table sweep, cell counts, bars, typed zero) and a 2.5 Hz attention pulse were added, the opening marker steps across the digits from 0.33 s, and a persistent capacity | digits | cells strip now carries state through the Short (`PROOF-REVIEW.md`).

## 2026-11-29 — A stopped job and a stale preview
- **Where it resisted:** the audio re-run was stopped part-way, so the long audio was new while the Short audio and the beat sheets were old; the next retime failed for lack of Whisper word times, and the previews and checks run right after that failure used the old sheets and meant nothing.
- **What was done:** the checks from that moment were discarded, the Whisper pass was run alone, and the steps were redone in order (retime, previews, gates, compile). The resume order was written down so a stop leaves no ambiguity.

## 2026-11-30 — Two silence gates and a vowel burst
- **Where it resisted:** the first compiled masters failed two measured gates (eleven silences of 2.7 s between long beats, three of 1.1 s in the Short) because of a fixed 2 s hold and 0.6 s gaps; one beat held its last picture for only 1.8 s; and Tanmay heard a stray vowel at 1:15 to 1:17, a loud 0.2 s burst the synthesiser added at the end of B03's buffer (nothing in the script, so the word-level check could not see it).
- **What was done:** holds and gaps were computed from the measured reveal times, B03 and B10 were padded, every long beat's tail after the last word was silenced (file lengths unchanged), the master was rebuilt and the burst was confirmed gone; all measured gates pass (`PROOF-REVIEW.md`).
