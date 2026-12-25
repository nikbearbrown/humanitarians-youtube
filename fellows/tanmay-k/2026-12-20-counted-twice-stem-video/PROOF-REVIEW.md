# PROOF review: Counted Twice (Week 36 topic video, long and Short)

**Result: both films 12/12, production gate PASS, Short 11-point gate 11/11.** The four stages are kept in order so the progress is visible: script stage 7/12 (long) and 9/12 (Short); stills 11/12 and 8/12; motion review of the clips; final masters first 11/12 and 11/12, then 12/12 and 12/12 after two fixes (a pause-and-guess beat, and the confirmed title). Review pending from Tanmay on the 4K masters and the new B07 line.

---

## 1. Script stage (READ-ALOUD v1 and Short v2)

PROOF cannot see a render yet, so this reviews the two READ-ALOUD scripts and their on-screen plans against `MEASUREMENTS.md` and `FACTCHECK.md`. Scores are **as scripted**; the production gate is assessed on the plan and must be re-measured on the compiled files. **Update (2026-12-24): the punch list below was applied to both scripts (long v2, Short v3) and E6 was added to `experiment/measure.py`; a re-review of the changed lines is still due.**

### 1. Long film (`READ-ALOUD.md`, 893 words, about 4:22)

**Verdict:** unlisted-until-fixed as scripted. **Teaching 7/12.** Production gate: plan PASS, with three things to hold at compile (below).
This film attempts to teach "check whether an adjustment was measured holding the others fixed" but, as scripted, delivers a very good worked example and a rule, with the checklist arriving only in the last 24 seconds and the Claude pointer lacking a scaffold.

| Criterion | Score | Reason |
|---|---|---|
| Explicit framework | 1 | The structure the viewer must carry (a haircut is the gap between with and without, and is only right if the other reasons are equal in both groups) is never shown as a card. The rule 1 + (k-1) r appears at B05, about 2:42 in, after the examples; the Phase-2 gate asks for the framework in roughly the first twenty seconds. The rule is a measured result, not a fit to the examples, so this is not the reverse-engineered tell; it is a placement problem. |
| Reusable rubric | 1 | B10 gives one question. A viewer cannot score a new list with it: nothing says how to find out whether two reasons overlap, or what a good answer looks like. |
| Worked example | 2 | B02 to B04 walk one cause, a second that travels with it, then the stack, live, with the reasoning step and numbers. The strongest part. |
| Falsifiability / edge | 1 | r = 0 is shown (stacking is right) but nothing is shown that could break the rule. **A real edge case exists and is unused:** the rule predicts that with negatively related reasons stacking *undercorrects*. Scratch check run for this review: three causes at correlation minus point four give a ratio of 0.200 (theory 0.200), minus point two five give 0.501 (0.500). One beat, a measured case where the answer flips. |
| Active task | 1 | B10: "paste the list to Claude and ask just that" is the vague-pointer pattern (PROOF rule 2). The question is good; the scaffold and the good-versus-bad answer are missing. |
| Friction | 1 | B07's trap (more data, more certainty in the wrong answer) is a real surprise, but the viewer is told it, not made to resolve it. |

**Production gate (plan):**
- *Evidence legible at assertion:* B04 to B08 each name an evidence panel from `MEASUREMENTS.md`; fine on paper. **Hold at compile:** B06 reads four acceptance figures in 34 s, B04 three correlations; each must sit on screen, held, while spoken.
- *Sources on screen:* the textbook result behind the whole film (omitted-variable bias) is never named or cited on screen, and FACTCHECK still has its page numbers as `[VERIFY]`. See finding 3.
- *Side by side at comparison:* B04 (true bar against stacked bars), B06 (acceptance by correlation) and B07 (true, joint, stacked) are planned side by side; hold each at least two seconds.

### Findings, in order of weight
1. **MAJOR, B03: the script breaks its own boundary.** "Teams that are overconfident also tend to plan too tightly" is a claim about real teams, stated as fact with no source, and FACTCHECK "Not claimed" says the film never says how related real causes are. Fix [EDIT]: "In my made-up cases, the teams that are overconfident also plan too tightly." The Short has the same slip in S04 ("reasons travel together", "Cases with the first reason tend to have the others"): add "in my cases".
2. **MAJOR, B03/B04: "correlation" is never defined in the long film.** B04 says "a correlation of point one nine" and a viewer has no meaning for it. The Short defines it (S04) but loosely: "how often" is not what a correlation measures. Fix [EDIT], both scripts: "how strongly two reasons go together: zero, not at all; one, always together."
3. **MAJOR, claim calibration (B05, B09): the result is presented as a discovery without its name.** Stacking separately measured effects of correlated causes is the textbook omitted-variable bias (FACTCHECK claim 12). One line in B05, "econometrics calls this omitted-variable bias; what I wanted was to see how big it gets", is more honest, gives viewers the term to search, and gives the film a source on screen. Needs the Wooldridge section confirmed first, so cite the section, not page numbers, until the book is read.
4. **MAJOR, B10: replace the bare Claude pointer with a scaffold.** Proposed (copyable): *"For each adjustment on this list: (1) which past cases was it measured from? (2) were the other reasons equal in the cases with and without it? (3) do any two adjustments come from the same cases? Give each a verdict: independent, overlapping, or can't tell."* Good answer: names the cases and the overlap. Bad answer: "each is backed by a study." [EDIT]
5. **MAJOR, falsifiability: add the negative-correlation case** (one beat after B05, about twenty seconds): "If the reasons pull against each other, the same rule says the haircuts add up to too little, and they do: point two instead of point three." Needs a short MEASUREMENTS entry from `measure.py` (one more cell, seconds to run). [NEW MEASURE + EDIT]
6. **MINOR, B02/B00: two different "tenths".** The deal is "ten percent more than its price"; each reason "adds a tenth". Two unrelated tens in one minute invite a mix-up. Say "about ten percent" for the margin and "a tenth of the estimate" for each reason, or re-run E4 with another margin (it would change the 97% figure, so it is not a free edit). [EDIT, or re-measure]
7. **MINOR, B04 to B06: number load on the ear.** Point one nine, point four one, point seven one, point five five, point seven three, forty-two, forty: the pairs "point four one" and "forty-two" are near-rhymes. Speak the three that carry the story (none, point four one, point seven one; ninety-seven, forty-two, forty) and put the rest on screen. [EDIT]
8. **MINOR, B05 and B07: the correlation scale changes** (present/absent in B04 and B06, continuous in B05 and B07) without being said. Either say "for these continuous reasons" in B05 and B07, or put one tag on screen. [EDIT]
9. **MINOR, show the artifact:** the film never shows how a haircut is computed. A three-line snippet on screen in B02 ("gap = mean(estimate, with) − mean(estimate, without)") makes the central step checkable. [EDIT]
10. **Check, no change:** the closing "model only" beat (B09) and the figures against MEASUREMENTS pass; "unbiased" in B07 is jargon, replace with "right on average". [EDIT]

### What works
The shape is derived from the subject (one correction that grows), the cold open is an action with a result, the dial in B05 turns a claim into a measured rule, and B09 states the limits plainly. Keep all of it.

### 2. Short (`READ-ALOUD-SHORT.md` v2, 415 words, about 2:05), Shorts rubric

**Verdict:** unlisted-until-fixed. **9/12 as scripted.** This Short attempts to be self-contained and mostly is; it loses points on its ending and on pace.

| Criterion | Score | Reason |
|---|---|---|
| Hook | 2 | The claim starts at 0 s ("a deal worth ten percent more... turned down more than half") and the picture moves from frame 1. |
| Standalone context | 2 | v2 defines haircut, correlation, the rule, the cost and the boundary. Fix the loose "how often" definition (finding 2). |
| One arc, own ending | 1 | One scene, state carried, loops to the first frame. But S08 packs the fix, the trap and the advice into one beat of about sixty words; the ending is a list of three thoughts and a sign-off, not one landing. |
| Phone legibility | 2 (plan) | Safe area, 30 px type and a headline per phase are in the plan. **Measure on the compiled file**, especially S06's typed rule and S05's four figures. |
| Pace | 1 | S05 and S07 read seven numbers; S08 reads sixty words. "Something changes every three seconds" is planned, but the ear is the constraint. Trim S08 and move figures on screen. |
| Trailer function | 1 | S10 says "the long film builds the simulation" and then "Counted Twice. Humanitarians AI." with no exact searchable title for the long film. The working title is also not final. After the title is fixed, say it once in full and show it on the last frame: "The long film: *<exact title>*, Humanitarians AI." |

### Short-specific findings
- **MAJOR, S04:** "Reasons travel together" and "cases with the first reason tend to have the others" need "in my cases" (finding 1).
- **MAJOR, S04:** correlation definition (finding 2).
- **MINOR, S08:** split into two beats, fix and trap, or cut the share-wobble sentence (the long film carries it); the Short needs only: fit together, total right; the trap; ask the question.
- **MINOR, S05/S07:** say "none, point four one, point seven one" and "ninety-seven, forty-two, forty"; leave "point one nine, seventy-two" on screen only.
- **Standing rule:** every Short in this series should say its long film's exact title and show it on the last frame (add to the Shorts checklist).

### 3. Punch list (all tagged)
1. [EDIT] B03 long and S04 Short: "in my made-up cases" (finding 1).
2. [EDIT] Define correlation in B03 long; fix the wording in S04 Short (finding 2).
3. [EDIT] One line in B05 naming omitted-variable bias; cite the section only (finding 3).
3b. [EDIT] Put a framework card up in B01 (first minute): "A haircut = the gap between cases with and without a reason. It is right only if the other reasons are equal in both groups." This is what lifts framework from 1 to 2.
4. [EDIT] Replace B10's Claude pointer with the three-question scaffold and a good-versus-bad answer (finding 4).
5. [NEW MEASURE + EDIT] Negative-correlation cell in `measure.py`, entry in MEASUREMENTS, one new beat of about twenty seconds in the long film (finding 5); optional one-line mention in the Short.
6. [EDIT] Distinguish the two "tenths"; trim spoken numbers; tag the correlation scale (findings 6 to 8).
7. [EDIT] Three-line haircut snippet on screen in B02 (finding 9); "right on average" for "unbiased".
8. [EDIT] Short: split or trim S08; give the long film's exact title once final.
9. Hold at compile: figures on screen while spoken (B04, B06, S05, S07); two-second side-by-sides; measure Short phone legibility on the compiled file.

**Expected score after items 1 to 8:** long film about 10 to 11 of 12 (framework 2 once the with/without card is up front, rubric 2, worked 2, falsifiability 2, task 2, friction 1); Short about 11 of 12.

Reviewed by Tanmay: **not yet.**

---

## 2. Stills stage

Reviewed from the 4K end-state stills (`stills/`, renderer `storyboard/scenes.py`, figures from `experiment/results.json`), the signed READ-ALOUD files and the measured evidence. PROOF cannot see motion or hear audio, so reveal timing, hold times, pace and loudness are **not** reviewed here and are listed as "hold at compile". Tanmay reviewed every still and passed them ("All look fine"); this review checks what the eye does not, with measurements.

### 1. Measured checks
| Check | Result |
|---|---|
| Every still is native 4K (long 3840x2160, Short 2160x3840) | PASS, all 23 |
| Short ink outside the safe area (above 12%, below 75% of the height, right rail beyond x = 900 of 1080), counted in pixels on the masters | PASS: **0** pixels outside on all 11; content spans y 481 to 2869 and ends at x = 1800 (900 of 1080), exactly on the limit |
| Short: a headline per phase, muted-readable | PASS, 11 of 11 |
| Short: type at least 30 px at 1080 wide | **FAIL**, see S-1: footers, tick labels, axis labels and chips are 26 to 28 px on every Short beat |
| Long: smallest text | 24 px at 1920 wide (header line, tick labels, footers) on every beat; headlines 52 px, body 28 to 44 px |
| Footers and headlines fit their lane (automatic guard in `frame()`) | PASS |
| Every figure on screen comes from `results.json` (dot clouds re-simulated from the same model, gaps measured on 4,000 cases) | PASS |
| Header line clear of headings (long) | PASS after the spacing fix; header ink ends at y = 109 of 4K, headline begins below |

### 2. Long film: teaching 11/12, production gate PASS (one blocker for the final)
This film attempts to teach "ask whether each adjustment was measured holding the others fixed" and, with the stills in, delivers it: a framework card before the worked example, a measured rule, a case that breaks the rule, and a scaffold the viewer can run.

| Criterion | Score | Reason (beat) |
|---|---|---|
| Explicit framework | 2 | B01 puts "a haircut = the gap between cases with a reason and cases without it; right only if the other reasons are equal in both groups" on screen before the first worked step (B02). It arrives about thirty seconds in, after the cold open, not in the first twenty. |
| Reusable rubric | 2 | B10: three questions as a card, a verdict vocabulary, a good-versus-bad answer pair. |
| Worked example | 2 | B02 to B04 on the same dot-cloud scene: the haircut computed on screen (three-line snippet), the gap it picks up, the stack. |
| Falsifiability / edge | 2 | B05B: the rule predicts stacking undercorrects when reasons oppose each other (0.06 against 0.30), measured, plotted on the same axes as B05. |
| Active task | 2 | B10's card is a runnable scaffold, not "ask Claude". |
| Friction | 1 | B07's trap is a surprise the viewer is told, not a tension they resolve. Acceptable; the one criterion below full marks. |

**Production gate**
- *Evidence legible at assertion:* PASS on stills. Chart labels, bar values and panels are legible at 4K; smallest text is 24 px at 1920 wide.
- *Sources on screen:* PASS with a **blocker for the final**: B05 carries the line "Source (section to verify)". Placeholder text must not reach a master (BEATS.md, defect 1). Resolve before compile: confirm the Wooldridge section, or replace the line with a verified citation.
- *Side by side at the moment of comparison:* PASS on stills: B00 (42 against 97), B04 (true against stacked), B06 (stacked against fitted), B07 (stacked against fitted against true), B08 (one reason's share against the total). **Hold at compile:** each at least two seconds.

### Findings, long film
1. **MAJOR, B00: the 42% is shown without its condition.** The cold open says "the rule accepted forty-two percent of deals like it" and the card says "of deals like it (stacked haircuts)". That figure holds at a correlation of 0.41 between the reasons (E4); at zero correlation the same rule accepts 97%. A viewer cannot tell which. Add one line on the card: "reasons correlated 0.41". [EDIT]
2. **BLOCKER (final only), B05: "section to verify"** as above. [EDIT after verifying]
3. **MINOR, B05: the "1.6" label touches the four-reason line,** and the rule box is half empty. Nudge the label and shrink the box, or fill it with the three worked numbers (1.6, 2.2, 2.8). [EDIT]
4. **MINOR, B09: both cards are half empty.** Bigger type was applied; cut the box heights to fit. [EDIT]
5. **MINOR, type floor:** the 24 px labels (ticks, footers) are legible at 4K but small at 1080 playback; raise ticks and footers to 26 where the layout allows. [EDIT]
6. **Hold at compile:** reveal order matches the narration (B04 figures appear as spoken; B06 shows four acceptance figures while three are spoken); B07's band at 3,000 cases is nearly a line by design, so the number panel must be on screen while it is spoken.

### 3. Short (Shorts rubric): 8/12 as rendered, reaches 11/12 with the fixes
| Criterion | Score | Reason |
|---|---|---|
| Hook | 2 | S01: headline and picture on frame one; the spoken claim starts at zero. |
| Standalone context | 2 | S02 to S06 give invented-deal framing, haircut, correlation, rule and the rule's number on screen. |
| One arc, own ending | 1 | One scene family, state carried, ends on the question and the title card. **The loop does not close:** S01 and S11 draw the price bar in different boxes (S01 330 to 1190, S11 360 to 860), so the last frame is not the first (S-2). |
| Phone legibility | 1 | Safe area passes with zero stray pixels; type does not (S-1). |
| Pace | 1 (provisional) | Cannot be scored from stills; S08 and S09 are single-idea beats, which helps. Measure at compile: something changes at least every three seconds, no silence of one second or more. |
| Trailer function | 1 | S11 names the long film on screen and in the last line, but the title is the working one; the exact searchable title must replace it (and S11) when the long film is titled. |

### Findings, Short
- **S-1 MAJOR, type under 30 px at 1080 wide.** Footers (26), tick labels (26), axis labels (26), chips and bar labels (28) on all eleven beats. Raise everything to at least 30 and shorten the footers to fit 840 px (about 46 characters at 30 px monospace). Proposed footers: S01 "Simulated deal. Price 100 is illustrative." S02 "Invented deal. Not advice." S03 "4,000 simulated cases. Effect 0.10." S04 "Reasons correlated 0.41." S05 "Three reasons, a tenth each (E3)." S06 "1.8x at 0.41 (E3). 2 to 6 reasons (E1)." S07 "Deals 10% above price. Three reasons (E4)." S08 "Fitted together: 0.30, 97% accepted." S09 "Correlation 0.9, continuous reasons (E5)." S10 "Reasons add. Correlations are my choice." S11 "Counted Twice. Humanitarians AI." [EDIT]
- **S-2 MAJOR, loop.** Draw S01's t = 0 state and S11's final state in the same box and position (use the smaller S11 box for both and move S01's readouts below it). [EDIT]
- **S-3 MINOR, S08:** the stacked bar is the 0.41 case while the fitted bar is the 0.30 total at every correlation; label the stacked bar "stacked (0.41)". [EDIT]
- **S-4 MINOR, S09:** this beat is the continuous-reason case at correlation 0.9 (E5), unlike the present/absent reasons on S05 to S08; say "continuous reasons" in the footer (done in the proposed footer above). [EDIT]
- **S-5, same as long finding 1:** S01 shows "accepted: 42%" without its condition; add "reasons correlated 0.41" under it. [EDIT]
- **Hold at compile:** every figure on screen while spoken; no static stretch over three seconds (measure at 540x960); audio at 48 kHz and loudness near the house level (loudness defect recurred twice: [[normalise-loudness-before-assembly]]).

### 4. Punch list
1. [EDIT] B00 and S01: add "reasons correlated 0.41" under the 42% (long finding 1, S-5).
2. [EDIT] Short: all text at least 30 px, footers shortened as listed (S-1).
3. [EDIT] Short: S01 and S11 in the same bar box so the loop closes (S-2).
4. [EDIT] S08 label "stacked (0.41)"; S09 footer "continuous reasons" (S-3, S-4).
5. [EDIT] B05 and B09 cosmetic: nudge the 1.6 label, fit box heights; raise ticks and footers to 26 where it fits (long findings 3 to 5).
6. [BLOCKER before compile] Verify the Wooldridge section, or remove the B05 source line (long finding 2).
7. Re-render all, re-run the measured checks (safe area, type size, 4K) and re-send only the changed stills.

**Expected after items 1 to 5:** long 11/12 (friction held at 1), Short 10 to 11 of 12 on stills; pace and trailer function are settled at compile and with the final title.

**Applied 2026-12-24 ("Apply all"):** items 1 to 5 done and re-measured: all 23 stills native 4K; Short text at least 30 px on all 11 beats (none under); Short pixels outside the safe area 0 on all 11; footers fit; S01 and S11 now draw the price bar in the same box, so the loop closes; the 42% carries "reasons correlated 0.41" on B00 and S01. Re-sent: long B00, B05, B09 and all 11 Short beats. **Item 6 resolved 2026-12-24:** the Wooldridge section was verified (8th ed., 3-3b, from the Stata Press contents listing; contents list only, the book's text not read) and the B05 line now reads "Source: Wooldridge, Introductory Econometrics, 8th ed., section 3-3b"; the placeholder is gone, so the compile is unblocked.

Reviewed by Tanmay: stills passed 2026-12-24 ("All look fine"); PROOF review applied, awaiting Tanmay's confirmation of the changed stills.

---

## 3. Motion stage (1080p review clips)
Review clips: `compile-review/long.mp4` (259.67 s) and `compile-review/short.mp4` (129.60 s). The final 4K compile is NOT yet made. I measured the clips and looked at 18 sampled frames (`motion-frames/`); I did not watch them through, and Tanmay has not.

### What moves (all drawn from our own measured numbers, as pure functions of time; cues from the real audio, each visual leads its word by 0.25 s)
- **Draw-on:** bars grow from the base; chart lines draw left to right in reveal order (B05 starts with the three-reason line); the stacked and fitted bands draw across the case counts (B07, S09); the negative-correlation line draws from the known rule leftwards (B05B); dot clouds fill in dot by dot (B02, B03, S03, S04); the gap bracket draws between the two means.
- **Staggered entrances:** the three haircut chips (B00, S01) and the three corrections (B01, S02) arrive one after another; the over-corrected bar drops from the worth level to the stacked level (B00, S01).
- **Ambient scan:** a faint band (10% white, whole-layer composite) slides across each panel once it is shown (period 7 s), so a held picture never freezes.
- **Shorts:** one continuous scene, lines cross-fade over 0.5 s, the last 0.7 s fades back to the first frame (loop). S02 opens on a name card that fades out when the corrections appear; it is not part of the end state.

### Measured (review renders)
| check | long | Short |
|---|---|---|
| size / fps | 1920x1080 / 30 | 1080x1920 / 30 |
| duration | 259.666 s | 129.600 s |
| colour tags | BT.709 (matrix, primaries, transfer), tv range | same |
| loudness | -15.1 LUFS, peak -2.1 dBFS | -15.1 LUFS, peak -2.2 dBFS |
| silence of 0.9 s or more (-50 dB) | 0 | 0 |
| freeze of 2 s or more (ffmpeg freezedetect, -60 dB) | 0 | 0 |
| longest unchanged picture (`check_motion.py`, 10 fps, 0.02% of pixels over 16 levels) | 2.3 s (B06); 0.8 s or less elsewhere | 0.9 s or less on every line (rule: under 3 s) |
| mean luma per frame (limited range) | 30.1 to 44.3, none under 20, no black frame | 31.0 to 38.7, none under 20 |
| Short first frame against last frame (loop), mean grey difference | n/a | 0.37 (identical to the eye) |
| end-state stills against the approved stills | 12 of 12 pixel-identical | 11 of 11 pixel-identical |

Note on the luma rule: Week 35 counted frames "under 60". This palette is dark by design (every frame sits at 30 to 44), so that threshold cannot discriminate; the check that matters here is "no black frame", and the minimum is 30.1.

### Found and fixed in this pass
1. **Silences at the joins.** The first review render had 6 silences of 0.90 to 0.95 s between long beats and 2 of 1.0 s in the Short (the Short's rule is under 1 s). Fixed by trimming each long beat's tail by 0.50 s instead of 0.35 s and by shortening the Short's inter-line gap from 0.45 s to 0.30 s. The Short was re-synthesised (same text, same voice; Whisper again matches the signed text on every line) and re-mastered with the same fixed-gain chain; the cue times were retimed from the new audio.
2. **Nothing moving.** Before motion: Short S04 had 6.5 s unchanged, S01 to S03 about 3.7 s, long B03 5.7 s; S02 and S03 showed an empty stage for their first 3.3 and 3.5 s; freezedetect found 2.7 s (B02) and 2.5 s (B06). Fixed by labels and scan bands that start with the first cue, and an opening name card on S02.
3. **Renderer mismatch.** `python3.12` has Pillow 10.4, which draws text differently from the Pillow 11.3 that rendered the approved stills; the compile and the motion check run with the default `python3`, and all 23 end states are pixel-identical to the approved stills.

### Open (for Tanmay)
1. **Loudness is -15.1 LUFS, not the old -14.** The static-gain master (the cure for the "whaa") lands at -15; raising it would push the limiter harder. Say if -14 is wanted.
2. **Cross-fade frames:** during the 0.5 s between Short lines two headlines overlap faintly (seen at S08 to S09). Same design as Week 35; shorten to 0.3 s if it reads as clutter.
3. **Scan band strength:** at 10% it is visible as a soft stripe; reduce to 6 to 7% if it distracts.
4. **Not yet reviewed:** pacing and reveal order by eye (only 18 frames sampled), audio sync of each reveal, and the final 4K compile.

Reviewed by Tanmay: **not yet.**

---

## 4. Final 4K masters (v2, after both fixes)
Reviewed: `compile/long.mp4` (3840x2160, 259.67 s) and `compile/short.mp4` (2160x3840, 129.60 s), measured by `proof_masters.py` (output below), plus the signed scripts, FACTCHECK, MEASUREMENTS and the earlier stills and motion reviews. I measured the files and looked at sampled frames; I did not watch the films through, and Tanmay has watched the 1080p review clips (passed), not the 4K masters.

### Verdict (v2)
**Both films score 12/12 and pass the production gate.** v1 of this review (earlier today) scored the long film 11/12 (friction) and the Short 11/12. Both fixes were made on Tanmay's "Fix both": B07 now asks the viewer to guess before the answer (with a 2.4 s pause and a three-option panel), and "Counted Twice" is the final title on every long frame and on the Short's last card and line. The masters were re-rendered and every gate re-run (section 1b).

**Conditions on the 12/12:** (a) the new B07 line is unsigned at Gate P until Tanmay re-reads it; (b) the 4K masters have not been watched by Tanmay (the 1080p clips were); (c) the upload title must begin with "Counted Twice" so the Short's last card is the searchable title.

### 1. Measured on the masters (all pass)
| check | long | Short |
|---|---|---|
| size / fps | 3840x2160 / 30 | 2160x3840 / 30 |
| colour tags | BT.709 matrix, primaries, transfer; tv range | same |
| audio | AAC 48 kHz mono, same length as the video (259.666 s) | AAC 48 kHz mono, 129.600 s |
| loudness / true peak | -15.1 LUFS / -2.1 dBFS | -15.1 LUFS / -2.2 dBFS |
| silence of 0.9 s or more | 0 | 0 |
| freeze of 2 s or more | none | none |
| mean luma per frame | 30.1 to 44.3 over 7,790 sampled frames (a black frame would be under 20) | 31.0 to 38.7 over 3,888 |
| hard cuts (scene score above 0.2) | none | none |
| cue lead (every figure or panel on screen before its spoken word) | at least 0.25 s | at least 0.25 s |

Short 11-point gate: **11 of 11 pass**: size; ink inside the safe area (x 60-902, y 240-1438 of 1080x1920, 259 frames sampled); smallest text 30 px (measured in the scene code, all 11 beats); figures before their words; provenance on screen (Short states no textbook claim); no hard cuts; nothing static over 3 s; loop closes (first against last frame, mean grey difference 0.08 of 255); audio 48 kHz and peak at most -2 dBFS; no foreign handle or link on screen; duration 2:10, under 3:00.
Long: every comparison is complete on screen and held at least 2 s to the end of its beat (shortest B05, 2.3 s; B04, 2.5 s).

### 1b. Re-measured after the fixes (masters of 2026-12-24, later)
Long 3840x2160, 267.60 s, -15.1 LUFS / -2.1 dBFS, BT.709 tags; silences of 0.9 s or more: 1, and it is B07's deliberate guess pause (0 unexplained); freezes of 2 s or more: none; mean luma 30.1 to 44.3 over 8,028 frames; hard cuts: none; every comparison held at least 2.3 s; cue lead at least 0.25 s; longest unchanged picture 0.8 s (B07: 0.7 s, the panel and scan band keep moving through the pause). Short unchanged: 11 of 11 gate points pass, 2160x3840, 129.60 s, loop closes at 0.08 of 255.

### 2. Long film, teaching rubric: 12/12 (was 11/12)
| criterion | score | reason |
|---|---|---|
| Explicit framework | 2 | B01 puts "a haircut = the gap between cases with and without a reason; right only if the other reasons are equal in both groups" on screen before the first worked step. |
| Reusable rubric | 2 | B10: three questions, a verdict vocabulary, a good-against-bad answer pair. |
| Worked example | 2 | B02 to B04 on one scene: the haircut computed on screen, the gap that picks up a second reason, the stack, with measured figures. |
| Falsifiability / edge | 2 | B05B: the rule predicts undercorrection for opposed reasons (0.06 against 0.30), measured and plotted. |
| Active task | 2 | B10 is a runnable scaffold, not "ask Claude". |
| Friction | **2** | B07 now makes the viewer commit before the answer: "Pause and guess: as I add past cases, does the stacked total move toward the truth?", a "Your guess" panel with three options on screen for the question and a 2.4 s pause, then "It does not, and I did not expect that." The intuitive option is the wrong one, so the viewer resolves a tension. (Was 1: the trap was told, not guessed.) |
Production gate: PASS (legible evidence at the moment of assertion; the one source, Wooldridge 8th ed. section 3-3b, is on screen in B05; comparisons held side by side; sections of the narration are inside the model-only boundary of FACTCHECK).

### 3. Short, Shorts rubric: 12/12 (was 11/12)
| criterion | score | reason |
|---|---|---|
| Hook | 2 | S01: headline and picture on frame one; the claim is spoken at zero. |
| Standalone context | 2 | S02 to S06 give invented-deal framing, haircut, correlation, the rule and its number on screen. |
| One arc, own ending | 2 | One scene family, state carried, ends on the viewer's question; the loop closes (0.08 of 255). |
| Phone legibility | 2 | Zero stray pixels outside the safe area; smallest text 30 px; a headline on every beat. |
| Pace | 2 | Longest unchanged picture 0.9 s; no silence of 0.9 s or more; no freeze of 1.5 s or more. |
| Trailer function | **2** | S11 says "The long film, Counted Twice" in the last line and shows "Counted Twice \u00b7 Humanitarians AI" on the last frame; the title is now confirmed final. The upload title must begin with it so the card is searchable (set related video at upload). |

### 4. The two fixes (done)
1. Title: confirmed "Counted Twice"; "(working title)" removed from every long frame; the Short already named it.
2. Friction: B07 pause-and-guess line, 2.4 s hold, guess panel (animation only, not in the end-state still); B07 re-voiced, long audio re-mastered (-15.1 LUFS), cues retimed, long film re-rendered and re-assembled.

### 5. Other points to know before staging
- **Loudness is -15.1 LUFS, not -14** (the static-gain master that removed the "whaa"); passed as part of the approved clips.
- **Not yet done:** staging (`push/` and `final/` folders, MANIFEST), the uniqueness sweep re-run on `origin/main` immediately before staging, the YouTube description and title, and Tanmay's watch of the 4K masters.
- **Reviewed by Tanmay:** the 1080p clips passed ("clips are fine") before the two fixes; the new B07 line, the 4K masters and this review are pending.

