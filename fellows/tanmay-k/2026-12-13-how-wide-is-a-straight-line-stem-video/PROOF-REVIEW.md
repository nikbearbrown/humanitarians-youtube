# Feedback: "How Wide Is a Straight Line?", Week 35 topic video, long (16:9) and Short (9:16), review through to the compiled masters (2026-12-13)

**Files reviewed:** the long master (3840x2160, 30 fps, 3:53.57) and the Short master (2160x3840, 30 fps, 2:18.77); narration of record = the Gate P signed text (sha256 in `PEDAGOGY.md`). These are my own reviews of my own work, with Tanmay's notes applied where he gave them; he watched both masters and said they look fine.
**Risks Tanmay named, checked at every stage:** channel safety (own solver, data, wording and pictures; nothing from any other video; the library film's title is not used) and physics scope (our solver, finite periodic grids, three Reynolds numbers; the line is never said to be reached; nothing about real flows; two-dimensional turbulence named once as different). Both films state the scope (B08, S08).

## How the review ran, in order
| Stage | What it found |
|---|---|
| Script | Mechanical pass, a uniqueness lint against earlier narration, voice phoneme check, and every claim in `FACTCHECK.md`; a short-sentence merge so the voice does not mangle them; numbers written in words |
| Stills (11 long beats, 8 Short lines) | Every number drawn equals its source (slopes, window sweeps, L/η, Reynolds numbers, run lengths, plateau ranges, solver checks). Every curve is real data from the three runs; schematics are labelled as sketches. A geometry audit of every still (text over text, text on lines, card margins, Short ink zones, minimum type size, contrast) found label collisions and spacing faults, all fixed (below) |
| Motion | Curves and fit lines draw on after their cue, energy packets travel along the cascade, a faint band sweeps each panel once revealed so a held picture never freezes; Shorts cross-fade as one continuous scene; cue times come from the synthesised audio, every visual leading its spoken word by 0.25 s |
| Compiled masters | Measured below |

## Defects found by the review and fixed
1. Label collisions in B01 (a chip over its label and the title; a clipped swirl), B02 (an arrow through a label, an orphaned word), B07 (a box clipping its text), B08 and B09 (orphaned words, a closing line on the axis label), S01 to S03 and S07 (headline or chip on an axis label); Short ticks past the right margin; Short text under 30 px.
2. Thick fit lines read as blobs: now thin with round ends, drawn on as the number is spoken.
3. Two Reynolds numbers with one name (Taylor scale 17/33/47 and big-swirl 27/61/99): each is now named on screen.
4. B05's badge was written from memory ("under 0.05"); the measured largest spread is 0.048, so it was reworded and notes that the blocks are correlated.
5. The voice said "Tan make" in the sign-off; a voice-only respelling fixed it and the beat was re-synthesised.
6. A speech scan flagged supposed stray sounds near spoken numbers; a second transcription of those spans showed the numbers and names were simply mistimed, and no burst was present. Tails after each last word were silenced.
7. Freeze scan at 4K found six still stretches (B01, B02, B07, B10, S02, S03); given draw-on swirls and cubes, a stronger sweeping band and a growing line on the end card; recompiled.
8. A black-frame check that never ran (wrong measurement field name) was corrected and run: darkest frame 30 on a 16 to 235 luma scale, no black frame.

## A. Long film
**Teaching score: 12/12** (ship bar 8)
| Criterion | Score | Where it is shown |
|---|---|---|
| Explicit framework | 2 | B01 shows the claim (slope -5/3) and the flatten test as a panel before any example, and B04 reuses it |
| Reusable rubric | 2 | B09 three-step card: range, divide by the line, slide the window |
| Worked example | 2 | three grids walked through, B03 to B07, with the fit lines on screen |
| Falsifiability / edge case | 2 | B06 is the ambiguous case (leans toward -5/3, not arriving); B08 states what is not claimed (128³ not run, no real flows, 2D different) |
| Active task | 2 | B09 card appears step by step as each step is spoken and holds to the sign-off |
| Friction | 2 | two answers from one line in B00, resolved only at B05; B06 leaves a real tension |

**Production gate: PASS.** Evidence legible when the claim is made (contrast 5.2 to 15.7 to 1 against a 4.5 limit; no clipped or overlapping labels on all 19 stills); sources on screen (Kolmogorov 1941 in B01, Kraichnan 1967 in B08, the measurements and self-tests named under the data beats, everything else our own solver); side-by-sides held at least 2 s (shortest 7.3 s: B00 9.3, B03 7.3, B04 12.2, B05 13.3, B06 16.1, B07 14.9).

## B. Short
**Shorts rubric: 12/12**
| Criterion | Score | Note |
|---|---|---|
| Hook, claim at 0 s | 2 | S01 opens on the measured slope; the spectrum draws from frame 1 |
| Standalone context | 2 | spectrum, law, window, Reynolds number and the flatten test are defined before use |
| One arc with its own ending | 2 | one continuous scene; hook answered in S05 and S08; ends on scope and the title; last frame matches the first |
| Phone legibility | 2 | ink x 40 to 950, y 240 to 1420 over 278 sampled frames; type 30 px or more; nothing in the right rail |
| Pace | 2 | no static stretch of 1.5 s or more at 540x960; no silence of 0.9 s or more |
| Trailer function | 2 | S08 names "How Wide Is a Straight Line?" on screen and in the voice (a rename voids that line) |

**11-point Shorts gate: 11 of 11 PASS** (size, ink zones, type size, figures on screen no later than their spoken word with 0.25 s lead, source in the safe area, no hard cuts, nothing static over 3 s, loop-friendly last frame, 48 kHz and -14.0 LUFS, no handle or link on any on-screen string, 2:19 under 3:00).

## Measured on the compiled masters
| Check | Long | Short |
|---|---|---|
| Size, frame rate, colour tags | 3840x2160, 30 fps, BT.709 (matrix, primaries, transfer, TV range) | 2160x3840, 30 fps, BT.709 |
| Duration | 233.57 s | 138.77 s |
| Loudness / range / true peak | -14.1 LUFS / 1.9 LU / -2.3 dBFS | -14.0 LUFS / 2.0 LU / -2.3 dBFS |
| Silence of 0.9 s or more | none | none |
| Black frames | none (darkest luma 30) | none |
| Picture unchanged for 2 s or more | none | none |
| Hard cuts (scene score over threshold) | none | none |

## Notes (not failures)
1. **Fit lines draw in over up to 4 s after their cue.** The slope number is on screen when it is spoken, and the line beneath it is still growing; the finished line is held for several seconds.
2. **The sweeping grey band** keeps held pictures alive and carries no data.
3. The two Reynolds numbers are named on screen (B07 card).

## Open (outside the picture)
- **FACTCHECK T4** (upper bound of the range) and T5 (eps ~ u^3/L) were later confirmed in two open-access research papers, not in Pope or Frisch; **T6** (threshold for a usable range) is still unverified, and the film states no threshold.
- The sweep for fellows' topics with a content check on moved branches is due before anything is pushed (`TOPIC-DECISION.md`).
- Any narration change voids Gate P for those lines; any picture change needs the 4K compile re-run.
