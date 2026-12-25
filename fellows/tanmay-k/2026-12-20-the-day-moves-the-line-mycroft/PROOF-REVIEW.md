# PROOF review, Week 36 work video "The Day Moves the Line" (four stages, merged)

These reviews are my own record of what was measured at each stage; Tanmay's sign-offs are in `PEDAGOGY.md`.

---
# Stage 1: script (read-aloud) review

## PROOF review of the READ-ALOUD drafts (work video, Week 36), 2026-12-24

Scope: `READ-ALOUD.md` (long, 11 beats) and `READ-ALOUD-SHORT.md` (8 beats), v1 -> v1.1 after this review. Checks: uniqueness lint (Weeks 18-35, run lengths of 5 words, flagged vocabulary), the audit's watch-words, facts against `FACTCHECK.md`, register, and whether the Short stands alone.

### Uniqueness lint (extended to Weeks 18-35)
- Shared runs of five or more words: only the standing sign-off ("I'm Tanmay, in for Humanitarians AI. This week I added ...", every week), plus two real overlaps, both fixed: "a Python copy of the" (Week 28; now "a Python version of the") and "I want to be careful" (Week 32; now "Here is how far this goes"). The header lines of the Short match only earlier Short headers (not spoken).
- Flagged vocabulary: none from the old list. One added by me, "stronger" (Week 20), used once in the guess prompt and once in the answer; ordinary word, kept.
- Audit watch-words (quietly, fail open, dial, ruler, nudge, stability, distinct answers, whole range, weight, counted twice, correlated, adding up, "one number, two answers"): none.

### Findings and changes
1. **"Worse day" was inaccurate.** A rise of the same size is not a worse day for the position, and the code reads only the size of the move. Reworded to "a bigger day" in W00, W05, W06 and S05. The claim of the film is now: a bigger swing gets a milder answer.
2. W06 said the line is "one hundred two dollars even" at 5.62. The exact value is just above 102 (rounds to 102.00). Now "level with the price to the cent".
3. Facts rechecked against the sweep: 110.40, 107.04, 102.93, 101.99, 95.46, 80.52; scores 105, 125, 100, 75; flip 5.62 / 5.63 on both signs; 15 percent under cost; 87.5. All match.
4. Register: first person, humble; what was added comes before the finding (W01, S02); "invented data, not advice" in W00 card, W01, W09, S07; no other person's work mentioned.
5. The Short names what the work is, the rule, the position, the flip, the reason and the title, so it stands alone.

### Open for Gate P (for Tanmay)
- Title "The Day Moves the Line" to confirm.
- The pause-and-guess hold in W04 was signed with the draft (Gate P, 2026-12-24).
- The Short is about 90 seconds; last week's ran about 130. Say if you want it longer.
- Read both files for voice before sign-off.

### Short v2 (Tanmay: "enough context for the long one; not rushed")
Rewritten to 9 beats (S01-S09), about 530 spoken words, an estimated 2:36 at 3.4 words a second (v1.1: 296 words, about 1:27). Added: what the agent is and does, what "volatility" means in the rule, the rule in plain steps, the reason (fifteen percent under cost, 5.62) and the limits, each as its own beat. Lint rerun: two overlaps with Weeks 34-35 ("nothing here is investment advice", "what to do with it") reworded; no watch-words. Previous version kept as `READ-ALOUD-SHORT-v1.1-before-context-pass.md`. Length is above Week 35's Shorts (2:19, 2:04); trim only if Tanmay asks.

### GATE P: PASS 2026-12-24 (Tanmay, "Gate P pass")
Signed: `READ-ALOUD.md` (long, v1.1) and `READ-ALOUD-SHORT.md` (Short, v2); copies `READ-ALOUD-v1.1-signed.md`, `READ-ALOUD-SHORT-v2-signed.md`. Title "The Day Moves the Line" carried as working-confirmed, to be fixed at the final review. The W04 pause-and-guess hold is signed with the draft.

---
# Stage 2: stills

## Stills review (work video, Week 36), 2026-12-24
20 end-state stills at native 4K: long 3840x2160 (W00-W10), Short 2160x3840 (S01-S09), (with 1080p previews). Drawn by `storyboard/the scene file` from `storyboard/data.json` (frozen from the sweep; every line value is also recomputed from the rule and asserted against the merged port's output at the marked moves, and the flip is asserted at 5.6222). Beat sheets (`beat_sheet.json`, `beat_sheet-short.json`) built from the signed scripts with estimated reveal times; cue phrases all found in the narration. Replaced by measured audio times at the audio stage.
Self-checks run before sending: the layout audit (text-text, text across box edges, Short text at least 30 px, Short safe area) 0 flags. Fixed on the way: curve was clamped flat at the bottom of the zoom (now cut at the chart edge, not drawn flat); a label crossing the line (W00); text spilling out of panels (W05, W07, W08, S01, S06); footer overlaps (S04, S06); Short sizes raised to 30 px.
Awaiting Tanmay's per-beat review. No audio yet.

### Round 2 (Tanmay: text must keep clear of lines, markers and graph labels)
the layout audit now also flags TEXT-LINE (text within 7 px of a data line, plus half its width) and TEXT-MARKER (within 7 px of a dot). First pass found 21 cases; all fixed: price label lifted off the dashed line, y-axis tick labels moved clear of the line-start marker, point labels placed on the empty side of the curve (W00, W03, W05, W06, S01, S06), the W02 and S03 diagram labels moved off their lines, y-axis top raised so no label crosses a chart edge. Audit: 0 flags on all 20 stills; previews checked by eye. Stills re-rendered at 4K.

---
# Stage 3a: audio

## Audio check (work video, Week 36), 2026-12-24
Voice: Kokoro am_onyx, every beat synthesised whole (long) and every Short line whole. Respelled for the voice only: Tan-may, Cool-car-knee, My-croft, A M D. The W04 pause-and-guess hold is a 2.5 s silence inserted between the question and "I expected it".
Words per second: long 3.63 (topic film 3.44); Short 3.61 overall. Lengths: long 231.7 s, Short 146.8 s.
Whisper (small.en) match against the signed text: lowest W07 0.84 and W06 0.85, all differences are Whisper writing numbers as digits ("5.62", "$110.40"), "A M D" as "a MD" or "heres"/"cell" spellings; no missing or extra words found by reading the diffs. Need your ear on: the numbers (five point six two / five point six three), "A M D", "Mycroft".
Tails: each beat gated to silence 0.45 s after the last word; tail energy decays smoothly (about -60 dB within 0.5 s), no bursts. Artifact scan: master peak 0.74, 0 clipped samples, 0 clicks; the synthesiser itself touched full scale for 17 samples (0.7 ms) in the first word of W03 and cannot go higher, inaudible; every beat is written at one fixed 0.8 scale, undone by the film's static gain; the 'CHECK' lines in `artifact-check.log` are the same Whisper-mistimed number words as in the topic film (re-transcribed spans heard "too", "25", "23", "7": numbers from the script). 
Master: static gain, no loudnorm: long +17.60 dB to -15.10 LUFS, true peak -2.10 dBFS; Short +17.60 dB to -15.10 LUFS, true peak -2.50 dBFS. Same gain on every beat, so nothing can swell inside a beat.
Listening files: `long-narration-master-review.m4a`, `short-narration-master-review.m4a`.

### The "whaa" sweep, repeated on the final masters (Tanmay: "follow the test we did")
The audio sweep:
- **Gain curve per beat** (applied gain, 95th minus 5th percentile over 100 ms windows, master against the same compressed signal): **new 0.73 to 1.22 dB per beat, mean 0.97 dB** (the limiter catching the loudest syllables; the fixed gain is identical on every beat). The same raw synthesis put through the old one-pass loudnorm: **6.5 to 7.7 dB per beat, mean 7.08 dB**, the "whaa". The topic film's final masters measured 0.6 to 0.95 dB (mean 0.78); this film is a little higher because the fixed gain is larger (+17.6 dB against a raw level about 1 dB lower); nothing audible at about 1 dB.
- **Room tone** (pause level against speech level, master minus raw synthesis, all 11 beats and the Short): **-3.9 to -9.0 dB, i.e. pauses sit lower, never lifted** (the old loudnorm lifted them by 4 to 10 dB).
- **Cut-off:** all 11 long beats: last 150 ms is digital silence (peak 0.00000), largest sample step in the last 300 ms 0.00000, first 30 ms silent. Flags 0.
- **Non-speech spans** found by the artifact scan, all 13 traced to the nearest spoken word: each sits 0.15 to 0.17 s after a word's end (the padding) and re-transcribes as the tail of that word: "volatility" -> "ability", "portfolio" -> "video", "AI" -> "Bye", "one twenty-three" -> "3", "one oh seven" -> "7", "one twenty-five" -> "25", "ninety-three" -> empty. Word tails Whisper timed early, not extra sound.
- Limits: this is measurement, not listening; the two review files are for Tanmay's ear.

---
# Stage 3b: motion

## Motion review (work video, Week 36), 2026-12-24
the motion check (10 fps, a still is a stretch where under 0.02% of pixels change by more than 16 grey levels per 0.1 s): long worst 0.8 s, Short worst 0.9 s (Short rule: under 3 s). First run found one long stretch: W04, 8.6 s (the pause-and-guess hold). Fixed with a scan band across the three boxes and a draining "time to think" bar that runs from the first box to the answer cue (the bar is motion only: the approved end-state still is unchanged). Every beat's marks and curves now appear on their own cue (not at the start of the beat): W00, W03, W05, S01.
Approved end-state stills re-rendered and compared with the approved previews: 20 of 20 pixel-identical.
Review clips: long 1920x1080 (226.1 s) and Short 1080x1920 (146.8 s), BT.709 tagged, narration from the approved masters muxed only (no loudnorm). Short lines cross-fade over 0.5 s and the last 0.7 s fade to the first frame so it loops, as in the topic film.

---
# Stage 4: final measured masters

## PROOF review: final 4K masters, "The Day Moves the Line", 2026-12-24
Reviewed: the long master (3840x2160, 239.37 s) and the Short master (2160x3840, 146.63 s), measured by the master measurements and the motion check, plus the signed scripts, FACTCHECK, the stills, motion and audio reviews. I measured the files and looked at sampled frames; I did not watch the films through, and Tanmay has not watched the 4K masters.

### Verdict
**Both films score 12/12 and pass the production gate.** This is after a first pass that found real gaps, fixed before this score:
- Long film, first pass 9/12 on the teaching rubric. Framework only appeared at the end (W10): the "test" is now on screen at W03 before the first worked step. Reusable rubric had no verdict vocabulary: W10 now says what to read as fine and what to look at closer. Falsifiability had only a mirror test: W08 now tests the rule's predicted flip at two other prices (108 predicts 1.70, port flips at 1.71; 96 predicts 9.07, flips at 9.08; FACTCHECK 14 and 15, measured).
- Pace: the first 4K master had stretches where the picture held still for 2.6 to 13.5 s (strict freeze test, -60 dB) and a 0.93 s silence at the end of the Short. A soft light band now sweeps the content area every 2.5 s (motion only; the approved end-state stills carry none), and the Short's tail is 0.28 s (silence 0.80 s).

**Conditions on the 12/12 (as raised at this review; (a) and (b) cleared by Tanmay's sign-off recorded at the end):** (a) the two new W08 sentences were unsigned until Tanmay re-read them; (b) the W03, W08 and W10 stills changed after he approved the stills; (c) the 4K masters have not been watched by Tanmay; (d) loudness is -15.1 LUFS (static-gain master), not -14.

### 1. Measured on the masters (all pass)
| check | long | Short |
|---|---|---|
| size / fps | 3840x2160 / 30 | 2160x3840 / 30 |
| colour tags | BT.709 matrix, primaries, transfer; tv range | same |
| audio | AAC 48 kHz mono, same length as the video | AAC 48 kHz mono, 146.633 s |
| loudness / true peak | -15.1 LUFS / -2.1 dBFS | -15.1 LUFS / -2.5 dBFS |
| silence of 0.9 s or more | 1, and it is W04's deliberate guess pause (0 unexplained) | 0 |
| freeze of 2 s or more (strict, -60 dB) | none | none (none of 1.5 s or more) |
| mean luma per frame | 30.1 to 46.1 over 7,181 sampled frames (black would be under 20) | 32.3 to 41.8 over 4,399 |
| hard cuts (scene score above 0.2) | none | none |
| cue lead (every figure or panel on screen before its spoken word) | at least 0.25 s | at least 0.25 s |
| longest unchanged picture (10 fps) | 0.4 s | 0.1 s |

Short 11-point gate: **11 of 11 pass**: size; ink inside the safe area (x 60-902, y 238-1432 of 1080x1920, 293 frames); smallest text 30 px; figures before their words; provenance on screen; no hard cuts; nothing static over 3 s; loop closes (0.29 of 255); audio 48 kHz, -15.1 LUFS, peak -2.5 dBFS; no foreign handle or link; 2:27, under 3:00.
Long: every comparison complete on screen and held at least 2.7 s to the end of its beat (shortest W10 title, 2.7 s; W05, 3.3 s).
Layout audit (the layout audit: text against text, box edges, data lines and markers; Short size and safe area): 0 flags on all 20 end-state stills. Audio sweep (the audio sweep): gain spread 0.8 to 1.3 dB per beat against 7 dB for the old pipeline; pauses 3.9 to 9 dB under speech; cut-offs silent.

### 2. Long film, teaching rubric: 12/12
| criterion | score | reason |
|---|---|---|
| Explicit framework | 2 | W02 states the rule in three lines; W03 puts "the test" on screen (hold the case fixed, move only one input, look for a milder answer to a bigger input) before the first worked step. |
| Reusable rubric | 2 | W10: three steps, three kinds of rule to try it on, and how to read the result (fine: same or stronger answer; look closer: a milder answer). |
| Worked example | 2 | W03 to W06 on one position: line 110.40 to 102.93 to 101.99, verdict SELL to TRIM 25%, score 125 to 100, all on screen as measured. |
| Falsifiability / edge | 2 | W07 the rule holds for falls (±5.62/5.63); W08 predicts the flip at two other prices and the port agrees (1.70 vs 1.71; 9.07 vs 9.08); W09 states the limits. |
| Active task | 2 | W10 gives a runnable procedure and rule families to try it on, not "ask Claude". |
| Friction | 2 | W04 asks the viewer to guess with a draining 2.5 s bar; the intuitive answer ("stronger") is the wrong one at the crossing. |
Production gate: PASS (evidence on screen at the moment of assertion; comparisons held side by side; everything inside the stated scope of FACTCHECK: invented data, one rule, no advice).

### 3. Short, Shorts rubric: 12/12
| criterion | score | reason |
|---|---|---|
| Hook | 2 | S01: headline and picture on frame one; the claim is spoken at zero. |
| Standalone context | 2 | S02 to S07: what was added, the rule, the position, the crossing and why, on screen. |
| One arc, own ending | 2 | One scene family, ends on the viewer's check and the long film's title; the loop closes (0.29 of 255). |
| Phone legibility | 2 | Nothing outside the safe area; smallest text 30 px; a headline on every beat. |
| Pace | 2 | Longest unchanged picture 0.1 s; no silence of 0.9 s or more; no freeze of 1.5 s or more. |
| Trailer function | 2 | S09 says "my film The Day Moves the Line" and the last frame shows the title; the upload title must begin with it. |

### 4. Not done yet
Staging (core files, `push/` and `final/`, MANIFEST), the uniqueness sweep re-run on `origin/main` immediately before staging, PEDAGOGY and FRICTIONAL records, YouTube descriptions, Tanmay's watch of the 4K masters and his re-read of W08.

### Sign-off 2026-12-24 (Tanmay, "Approve both")
Conditions (a) and (b) are cleared: the two W08 test sentences are approved (long script v1.2, `READ-ALOUD-v1.2-signed.md`) and the changed W03, W08 and W10 stills are approved. Still open: (c) Tanmay has not watched the 4K masters; (d) loudness -15.1 LUFS is by design.
