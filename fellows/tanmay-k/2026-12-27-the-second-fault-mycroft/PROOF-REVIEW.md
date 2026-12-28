# Week 37 work video: PROOF review, "The Second Fault"

Five stages, in order. Verdict on the final masters: long 12/12, Short 12/12. File names of check scripts and review cuts
refer to working files that are not part of this folder.

## Stage 1: script

Scope: script stage only, draft 1 -> draft 2. PROOF cannot pass what is not yet on screen: legibility, sources on
screen, side-by-side and pace are planned here and must be checked again on stills and on the film.
Drafts 1 are kept as `READ-ALOUD-draft1.md` and `READ-ALOUD-SHORT-draft1.md`.

### Long film: teaching rubric
| Criterion | Draft 1 | Draft 2 | What changed |
|---|---|---|---|
| Explicit framework | 1 | 2 | The two questions now come in W01, before the example (they were only at the end) |
| Reusable rubric | 1 | 2 | Three steps in W09, with good against not-yet answers |
| Worked example | 2 | 2 | |
| Falsifiability / edge | 1 | 2 | W07 says what result would have proved me wrong; W09 allows that there may be no second fault |
| Active task | 1 | 2 | "Ask what it was keeping out of use" became a task with an output: the value read |
| Friction | 2 | 2 | |
| **Total (on paper)** | **8/12** | **12/12** | |

### Findings and fixes
1. **[Accuracy, critical] "The email said".** No email was ever sent. Now "the email this workflow would send", with "not sent" on the card.
2. **[Honesty] "Why I had not seen it".** My own step 4 check flags stray lines in such a file. W08 now says so.
3. **Framework too late** (W09 only). Moved forward.
4. **No falsifiability line.** Added to W07 and W09.
5. **Vague task.** Replaced with three steps.
6. **Comparison not held side by side.** W05 and W07 now call for both results on screen together.
7. **Sources.** Claim cards in W01, W02, W03 and W06 name their source.
8. "Adds to that file after every run" softened to "is built to add to it after each run".

### Short: Shorts rubric (only what a script can show)
| Criterion | Draft 1 | Draft 2 | Note |
|---|---|---|---|
| Hook (spoken claim at 0 s) | 1 | 2 | "The email said" corrected |
| Standalone context | 1 | 2 | Now says nothing is sent, what the file is, and how the reply got there |
| One arc, own ending | 2 | 2 | |
| Trailer (names the long film) | 1 | 2 | Exact title and what the long film adds |
| Phone legibility, pace | not judged | not judged | checked on stills and film |

Length: 365 words, about 1:41 at last week's measured voice pace (3.6 words a second), about 1:50 to 2:00 with holds.
Last week's Short ran 2:27. (The 2.3 minutes quoted for draft 1 used too slow a pace.)
Long: about 813 words, about 3:45 to 4:30.

### Uniqueness
Lint over Weeks 18 to 36: shared runs are the standing introduction and provenance lines; no flagged vocabulary that
carries an earlier film's idea. Nearest films stay W25 and W33 (see `ANGLE.md`).

### Open
Gate P: your read-aloud of both.

### GATE P: PASS 2026-12-26 (Tanmay, "Gate P pass")
Signed: `READ-ALOUD-signed.md` (long) and `READ-ALOUD-SHORT-signed.md` (Short).

## Stage 2: stills

End-state frames at 3840x2160 and 2160x3840. Motion, hold times, pace and audio are not yet reviewable.
Checked by script (`audit_layout.py`, 0 flags), against the workflow's own code and connections at Mycroft
`a2fb3f6`, and by eye at reduced and phone size.

**Verdict after fixes: 12/12 and the production gate passes on stills (details below). First pass: not passed.**

### Teaching rubric (long film)
| Criterion | Score | Note |
|---|---|---|
| Explicit framework | 2 | two questions in W01, kept on screen |
| Reusable rubric | 2 | three steps, good against not yet (W09) |
| Worked example | 1 | W03 draws a different repair from the one made and narrated |
| Falsifiability / edge | 2 | W07; limits in W09 |
| Active task | 2 | W09 |
| Friction | 2 | pause and guess, the second zero |
| **Total** | **11/12** | 12 expected after finding 1 |

### Production gate
| Gate | Verdict |
|---|---|
| Accuracy of what is drawn | **FAIL** (1, 2) |
| Evidence on screen when asserted | **FAIL** (3, 4) |
| Sources on screen | **PARTIAL** (5) |
| Side by side | PASS: W02, W05, W07 |
| Legibility and safe areas | PASS: 24 px minimum long, 30 px Short, inside 12% to 75% |
| Data labelled, safety | PASS: invented data and "not advice" on every frame |

### Findings
1. **[Blocker] W03, S04 show the wrong repair.** An arrow goes from the first step straight to the email, with the
   next step crossed out. The repair made (`measure.py`) is inside the next step: it takes the first step's number
   instead of working it out again, and still passes on to the email. Fix: draw first step -> next step ("use its
   number"), next step shows 0.80%, then on to the email.
2. **[Blocker] "rows, no file" in W02, W03, S03, S04.** The next step follows `Parse Summaries CSV` directly and
   receives one record: that step's result, the right 0.80% included, without the file. Fix: "its result, not the
   file". The signed on-screen note said "rows of figures"; narration is unaffected.
3. **[Major] W06, S06 never say the line is an AI reply.** It is the central fact and only the voice carries it, so a
   muted viewer misses it. Fix: label "end of an AI model's reply, appended by the workflow".
4. **[Major] Grey squares unlabelled in W05, W07.** The legend names the blue and amber ones; the 34 grey ones, the
   point of the beat, have no name. Fix: add "34 lines of reply text".
5. **[Medium] No source line on W05 and W07.** The script header promises one on every claim card. Fix: "source: my
   run of the workflow's code on the saved file; n8n not run".
6. **[Medium] W06, S06 stop at "no answer".** The viewer cannot tell why that shows as zero. The code treats a
   missing yesterday as a first run and writes zero. Fix: "no yesterday, so it writes 0.00%".
7. **[Minor] "not sent" is red**, the same red as the wrong number, including beside the correct +0.80% in W05.
   Fix: grey.
8. **[Minor] S05 headline** reads "The file it writes itself"; the long film says "writes for itself".

### Carry into motion
W04 must hold the question, with no answer showing, for two seconds. S08 should end so that it loops to S01.

### Re-review after all eight fixes (2026-12-26)
All eight applied and the 18 frames re-rendered; layout and padding audit 0 flags; changed frames checked by eye.
Teaching rubric 12/12 (worked example 1 -> 2). Accuracy, evidence on screen and sources: PASS. The scores and the
findings above describe the first pass.

Reviewed by Tanmay: **stills pass, 2026-12-26.**

## Stage 3: audio

Kokoro `am_onyx`, each beat and line synthesised whole, one fixed gain per film (no loudnorm in the master).
**Verdict: passes what can be measured; needs Tanmay's ear before motion.**

| Check | Long | Short |
|---|---|---|
| Length | 3:56 | 1:51 |
| Loudness / true peak | -15.1 LUFS / -2.4 dBFS | -15.1 LUFS / -2.2 dBFS |
| Clipped samples, clicks | 0 / 0 | 0 / 0 |
| Gain movement inside a beat (the "whaa" sign) | at most 1.10 dB | 0.95 dB |
| Cut-off at beat ends | 0 flags | |
| Silence of 1 s or more | beat joins only (about 1.3 s) and the W04 hold | none |
| Words against the signed text | differences are numbers written as digits and spellings; none missing by reading the diffs | same |

### Fixed in this pass
1. W09 ran at 4.03 words a second, the "your turn" beat; now 3.83 (voiced at 0.91). Short S08 3.79 -> 3.64.
2. The pause after the W04 question ran 3.3 s against a signed 2 s; now 2.2 s.

### To listen for
- **Nine spots where sound runs past the word's timed end** (all directly after the last word of a sentence; the energy
  is continuous with the word and fades, as word tails did last week, but only listening settles it):
  long 0:18, 1:03, 1:06, 1:44, 3:13, 3:19; Short 0:12, 0:23, 1:11.
- Short 0:42 to 0:51 (S04): the transcription heard "said up" as "set up".
- "Tanmay" (transcribed "Tamay"), the surname, "Mycroft".

Files: `audio-check/long-narration-review.m4a`, `audio-check/short-narration-review.m4a`.

### Noise sweep of the finished masters (2026-12-26, asked for by Tanmay)
`noise_sweep.py` on all 10 beats and the Short: detached bursts, sound returning after a sentence ends, held tones.
- **Held tone (the drone itself): none.**
- **Pauses:** median 47 to 57 dB under speech (W04's hold is digital silence); gain moves at most 1.10 dB in a beat.
- **20 other flags** (19 returns after a dip, 1 detached), each seen as a spectrogram: the next word starting earlier
  than transcribed, or the closing consonant of a word (s, t, k). No sustained low band in any pause.
- **The nine spots above:** in every spectrogram the word's own formants are still moving past the timed end, then
  silence. They are the words finishing, not added sound.

**No audio was changed.** This is measurement and spectrograms, not listening.

Reviewed by Tanmay: **audio passes, 2026-12-26.**

## Stage 4: motion

1080p review cuts in `compile-review/`. Checked with `check_motion.py`, a frame after every cue
(`audio-check/frames.py`) and selected frames from the finished files. **Not checked: neither cut was watched
in real time by the reviewer**, so pacing and feel are Tanmay's call.

### Found and fixed
1. A passing light band read like a glitch: softened and kept to drawn elements only.
2. The Short had stretches of up to 7 s with no meaningful change: added a brief outline on the element being spoken about.
3. Outline cue names collided with S07's fault-box cue names, so the two fault boxes appeared at the wrong time:
   renamed, and the sheet builder now rejects duplicate cue names.
4. Outlines cut through text or an arrow (the number's caption, the "AI reply" label, the limit line,
   "its result, not the file"): boxes re-measured.

### Checks on the final cuts
| Check | Result |
|---|---|
| Longest unchanged stretch, long | 2.1 s (W09) |
| Longest unchanged stretch, Short (limit 3 s) | 2.8 s (S02, S06) |
| Loudness / true peak, long | -15.1 LUFS / -2.3 dBFS |
| Loudness / true peak, Short | -15.1 LUFS / -2.2 dBFS |
| Frame size, colour tag | 1920x1080 and 1080x1920, BT.709 |
| Layout and padding audit on stills | 0 flags |
| Stills against the approved set | unchanged |
| W04 pause and guess | countdown runs, no answer on screen |

### Noted, left as is
- W01 (first 7.6 s) and W09 (first 8.8 s) are sparse while the narration sets up.
- W07's second card arrives late, when the narration reaches it.
- The outlines are motion only and are not in the stills.

### Verdict
No open defect found in the checks above.

Reviewed by Tanmay: **motion passes, 2026-12-27.**

## Stage 5: final masters

Long 3840x2160, 231.0 s. Short 2160x3840, 111.4 s. Both 30 fps, H.264, BT.709, 48 kHz mono AAC.

**Verdict: long 12/12, Short 12/12, production gate passes.** Reviewed from frames, contact sheets and measurement.
**Neither master was watched in real time by the reviewer.**

### Teaching rubric, long
| Criterion | Score | Evidence |
|---|---|---|
| Explicit framework | 2 | two questions in W01, kept in the corner from W02 |
| Reusable rubric | 2 | three steps, "good" against "not yet" (W09) |
| Worked example | 2 | one sample week through fault, repair and the saved file (W02 to W06) |
| Falsifiability / edge | 2 | cause checked by removing the later runs (W07); limits and "nothing behind it" (W09) |
| Active task | 2 | W09 |
| Friction | 2 | pause and guess (W04), then the second zero (W05) |
| **Total** | **12/12** | |

### Shorts rubric
| Criterion | Score | Evidence |
|---|---|---|
| Hook | 2 | speech from 0.33 s; picture moves in the first second |
| Standalone context | 2 | what was added, invented data, nothing sent, both faults, the check |
| One arc | 2 | one email card throughout; last frame matches the first (mean difference 0.1) |
| Phone legibility | 2 | ink within x 2.6 to 83.9%, y 12.5 to 74.9%; smallest type 30 px at 1080 |
| Pace | 2 | longest unchanged stretch 2.5 s on the master; no silence of 1 s |
| Trailer | 2 | names "The Second Fault" and what it adds |
| **Total** | **12/12** | |

### Production gate
| Check | Result |
|---|---|
| Figures | `measure.py` re-run; PR 124 confirmed merged, 110 files; claims in `FACTCHECK.md` F1 to F16 |
| Stated limit | n8n not run, said aloud and on screen in both |
| Data and advice | "Invented sample data · not investment advice" on screen |
| Decode | 0 errors on both |
| Loudness / true peak | long -15.1 LUFS / -2.3 dBFS; Short -15.1 / -2.2 |
| Silence of 1 s or more | long one, 2.1 s, the W04 guess hold; Short none |
| Black frames | none |
| Audio | identical samples to the approved motion cuts |
| Picture | end of each long scene against the approved 4K stills: the light band accounts for the small differences; contact sheets of both masters checked |

### Noted
- Long-film text widths differ by a few pixels between the 1080p review cut and the 4K master (font rendering
  size). The master matches the approved 4K stills.

### At upload
- Set the long film as the Short's related video.

Reviewed by Tanmay: **masters pass, 2026-12-27.**
