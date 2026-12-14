# PROOF review, script stage: "One Name, Two Places", Week 35 work video, long (16:9) + Short (9:16), 2026-12-13

**Reviewed from:** `READ-ALOUD.md` (long, B00 to B11) and `READ-ALOUD-SHORT.md` (S01 to S07), against the committed files in `mycroft/` (`data/verified/portfolio-dashboard/render-check.md`, `run-audit-summary.md`, `parity-check.json`, `scripts/tools/portfolio-dashboard-run-approved-tools.py`) and `ANGLE.md`. There are no frames yet, so this is a **script-stage** review: it judges what is said and what the script commits to show, not what is legible. **These reviews are my own; they are not Tanmay's Gate P sign-off.**
**Verdict:** unlisted-until-fixed at draft 1; **after the fixes below, long 10 of 12 and Short 10 of 12 on the script alone, with the open on-screen commitments listed at the end.** Production gate not yet testable (no frames). Not published, no audio made.
One line: this film attempts to teach a *landing map* for any value written into an output, and delivers it, but draft 1 said the page "was built wrongly", which fault-finds in the recipe's own node, and it showed the rule after the examples.

## Facts checked against the committed files
| Claim in the script | Source | Result |
|---|---|---|
| 256 comparisons, 163 agree, 0 differ, 93 not available | `run-audit-summary.md` (sum of the twelve rows) | holds |
| 11 of 12 pages identical, the twelfth both stop | `parity-check.json` (`identical`, `both_throw`) | holds |
| Apostrophe: script does not parse; cell reads the name unchanged | `render-check.md` (SyntaxError; cells differing from input: none) | holds |
| Closing tag: cell reads NVDA; script 145 of 1,270 characters | `render-check.md` | holds |
| Tag around a name: one extra `<b>` element in the table; chart label list keeps the tag as text | `render-check.md` (`{"b": 1}`; labels contain `<b>MSFT</b>`) | holds. **But** the cell is already inside a `<strong>`, so "the table makes it bold" was **wrong** (no visible change); fixed to "keeps it as a real tag, one extra element" |
| "The chart would show the tag itself as a label" | inferred: the chart library was never loaded | **inference, kept as "would"**; the film must keep its caption "not opened in a browser" |
| Text price: three NaN cells; cards still show the totals | `render-check.md` (3 / 1; card shows 65,098.13) | holds |
| Summary total not the sum is printed as given | `render-check.md` (70,000.00 vs 65,098.125) | holds |
| Four cards, a table and a pie | the template (four `card` blocks) | holds |
| 12 inputs: 5 derived, 7 changed on purpose, one thing each | `make-sample-inputs` and the manifest | holds |
| "Every figure on the page came out right" for the odd-name pages | the audit marks those pages **not available** (my step 4 stops them before a page); the figure agreement for them rests on `render-check.md` (table rows, card value equal to the control) | **held, but the audit alone does not support it**; the script now says the page step was run directly on purpose, and B04's reason for the 93 is now accurate |

## Where draft 1 failed, and what was changed
1. **Fault-finding (CRITICAL, B00 and Short S01).** "The page was built wrongly anyway" judges the recipe's own workflow node, which is not ours. The channel's standing rules are to show nothing negatively and not to critique others' work. [EDIT, done] Both now say "the script that draws the chart could no longer be read", which is what was measured.
2. **Omitted that our own check stops these names (B03, S03).** Without it the film reads as if the build left the hole open. In truth step 4 rejects any ticker with those characters before a page is made, which is what the build gives. [EDIT, done] One sentence added to each: the quality step stops such names, and the page step was run directly on purpose.
3. **"Makes it bold" was inaccurate (B06, S05).** See the table. [EDIT, done]
4. **Taken vocabulary on screen (B07).** "stand-in" is Week 32's word. [EDIT, done] "a dummy chart object".
5. **B04's reason for 93 was loose.** "The page was never built" now says a step or the node stopped before a page was made. [EDIT, done]
6. **Shorts trailer function (S07).** "This one is called…" did not say the long film shares the title. [EDIT, done] "The full film has the same title, One Name, Two Places."

## Rubric, long film (script as it now stands)
| Criterion | Score | Reason |
|---|---|---|
| Explicit framework | 2 | B05 puts the two places and an empty two-column landing map on screen before B06 and B07 fill it (on-screen note added to B05). *Dependent on stills showing it.* |
| Reusable rubric | 2 | place / what ends it / one odd value each / read as a parser would; B09 says it once |
| Worked example | 2 | B06 and B07 walk three names through two places |
| Falsifiability / edge case | 1 | the bold tag is the case that goes the opposite way (changes the table, not the script), and the control separates the name from everything else; but no case where the map finds nothing to fix. **Suggest** a plain-letter name as the third row, "nothing ends here" |
| Active task | 2 | a scaffold (two columns, four verbs); the viewer can run it on their own template |
| Friction | 1 | the surprise (same letters, opposite effects) is carried by the examples; there is no held question. **Optional:** a held question before B06; do not copy Week 34's or Week 33's device exactly |
**Total 10 of 12.**

## Rubric, Short (Shorts criteria, 0 to 2 each)
| Criterion | Score | Reason |
|---|---|---|
| Hook | 2 | the apostrophe and the contradiction are in the first sentences; the token is on screen from frame 1 |
| Standalone context | 2 | speaker, My-croft, the Dashboard recipe, what it builds, what was checked and why |
| One arc, own ending | 2 | apostrophe, places, results, map, title; one scene |
| Phone legibility | 1 | a script commitment only: the on-screen plan must keep type at 30 px or more at 1080 wide and the two slots, three rows and the two-column map inside the safe area (12 to 75% of the height). Not testable yet |
| Pace | 1 | about 430 spoken words, about 165 s at 2.6 words a second; S03 is 91 words in one block and S05 is 71. Under three minutes, but the longest of the three Shorts so far. **Suggest** cutting S03's second sentence if the audio runs over |
| Trailer function | 2 | names the long film and gives its exact title |
**Total 10 of 12.**

## What works
- The one-token structure: the name sits on screen from the first frame to the last, set down in two places.
- The control (B08): it is what lets the film say the difference belongs to the name.
- Honest limits are in the script: "not in a browser", "would show", "sample mode", the recipe untouched.
- Wording: after the fixes the lint shares only the channel's intro, outro and disclaimer lines (3.7% long, 5.2% Short).

## Open items for the stills stage (each an [EDIT])
1. Show the empty landing map from B05 and fill it as B06 and B07 are said; hold the complete map 2 s or more in B09.
2. The three rows in B06 and B07 need the parser's result on screen beside the name, held 2 s, with `render-check.md` named in the evidence panel.
3. Add a third row "plain letters: nothing ends here" (falsifiability), and consider one held question before B06.
4. Keep the "not opened in a browser" caption on screen whenever the chart script is shown.
5. The Short: keep three phases visible in muted playback (the name, the two places, the map) and keep the right rail empty.

## Not checked, or limits
- I cannot watch or hear anything: no frames, audio or timings yet, so legibility, side-by-side holds and the production gate are untested.
- I did not open the page in a browser, and neither does the film; "the chart would show the tag as a label" is an inference from the labels list.
- The scores are my own reading of my own scripts.
- T6-type open items from the topic film do not apply here; the fact-check record for this film (FACTCHECK.md) is not yet written.

---

# Stage 2: stills

Scope: 12 long stills (B00-B11) and 7 Short stills (S01-S07), rendered at 4K from `scenes.py`. Script-stage review is in `PROOF-REVIEW.md` (long 10/12, Short 10/12).

## Verdict

Ship after the [EDIT] fixes below, all applied in this pass. No [RESHOOT]. Gate P for the scripts is unchanged. Stills await Tanmay's approval before the 4K compile.

## Production gate (binary)

| Check | First pass | After fixes |
|---|---|---|
| Evidence legible at the moment of assertion | pass | pass |
| Source on screen where a repo file is claimed | **fail** B02 (parity-check.json), B03 (step scripts) | pass: source cards added |
| Side-by-side held on screen (needs at least 2 s in the compile) | pass B08, B04; timing checked at compile | pass |
| Page illustration labelled, invented data labelled | pass, every still | pass |
| Chart claims not overstated | pass: B07 says the script was run on its own, not in a browser | pass, caveat enlarged |

## Teaching rubric (stills' contribution)

Framework (landing map, B05/B09), worked example (AM'D, NV</script>DA, <b>MSFT</b>, B06-B07), falsifiability (control column, B08), active task (4 steps, B09), friction (B07 limits, B10 two smaller findings). Stills hold the 10/12 from the script stage.

## Shorts rubric: phone legibility (measured on the PNGs)

| Measure | First pass | After fixes |
|---|---|---|
| Content above y=230 (12% safe margin) | header text at y=110 | content starts y=242 |
| Content below y=1440 (75%) | S05 to 1476, S07 to 1472 | max 1374 (S07) |
| Right rail (x>950) | cards to x=1020 | max x=940 |
| Smallest type at 1080 wide | 24 px source line | 24 px source line (secondary, file name only) |

## Findings

1. [EDIT, done] B02 and B03 made repo claims with no source on screen. Added source cards (parity-check.json; step scripts under logs/portfolio-dashboard/).
2. [EDIT, done] B07 caveat ("not opened in a browser") was tiny. Enlarged to the body weight.
3. [EDIT, done] Short S05 and S07 spilled below y=1440; all Short panels reached the right rail. Panel width 960 to 880, page 600 high, S05 stacking made adaptive, S07 title card shortened, header moved inside the safe area.
4. [NOTE, left as is] B10 is text-only. It carries two minor findings (NaN in three cells, total 70,000.00 against 65,098.125); a visual would add little and the page illustration stays on screen.
5. [NOTE] Third landing-map row ("either place") first appears in B09 and S06 by design; it is the pay-off of the map.
6. [NOTE] B01 shows "README.md" only; the claim is the recipe context, not a file result.

## What works

One page illustration and one name token in every frame, so the viewer never loses the subject. B05 arrows now run down a left margin and no longer cross the page. B08 shows odd page and control side by side. Facts on screen match FACTCHECK.md (256/163/0/93; 11 of 12; 145 of 1,270; NaN in 3 cells).

## Not checked

Motion and timing (stills only). Side-by-side hold time. Listening check of the spelled N in B06. The chart was never drawn in a browser, and the film says so.


---

# Stage 3: rendered motion and audio

Scope: `compile/long.mp4` (3840x2160, 223.4 s) and `compile/short.mp4` (2160x3840, 124.4 s), after one fix pass. Method: ffprobe/ebur128/blackdetect/silencedetect via `measure_final.py`; the 11-point Shorts gate via `proof_short.py`; three frames per long beat (25/50/75%) viewed on contact sheets; the fixed frames viewed full size. Not watched in real time by me; the user watches the clips.

## Verdict

Long: ship after the user's watch. Short: ship after the user's watch. Teaching score unchanged from the script stage (long 10/12, Short 10/12, ship rule: teaching >= 8 and gate pass). Two long defects and four Short gate failures were found in the first render and fixed; both films were re-rendered.

## Masters (measured, after fixes)

| Check | Long | Short |
|---|---|---|
| Size / fps / codec | 3840x2160, 30, h264 yuv420p | 2160x3840, 30, h264 yuv420p |
| Colour tags | bt709 / bt709 / bt709, tv range | same |
| A/V length | 223.433 / 223.433 s | 124.400 / 124.400 s |
| Loudness / true peak | -15.44 LUFS / -2.28 dBTP | -15.48 LUFS / -2.45 dBTP |
| Silence of 1 s or more at -50 dB | 12 gaps of 1.1 to 1.35 s (beat joins) | none (see final stage) |
| Black frames | none | none |
| Frozen 8 s or more | two stretches (8.07 s, 8.83 s) | none |

### Audio: the "whaa" swell (found and fixed after the first review)

Cause, measured: the narration peaks too high to reach -14 LUFS with a plain gain change, so `loudnorm` silently fell back to its dynamic mode. The master's gain over the narration swung by about 5.6 dB over 300 ms windows (std 1.85 dB), and the quiet room tone between beats was lifted by the same moving gain. That slow swell is the "whaa" heard in earlier weeks. The per-beat first pass in `make_audio.py` used the same single-pass `loudnorm`, so the beat files were already pumped (-18.6 LUFS instead of -16).

Fix (in `compile.py`): the masters are now built from the raw synthesis, not the per-beat loudnormed files. The chain is a 60 Hz high-pass, a fast compressor (2 ms attack, 50 ms release) that tames the loud syllable bursts, one fixed gain to -15 LUFS, and a lookahead limiter at -2.4 dBFS. No gain change lasts longer than about 225 ms; the slow-gain range fell from 5.6 dB to 3.1 dB; no sample clips. The room tone between beats is now true quiet instead of a swelling floor.

Side effect, stated plainly: that quiet is now measurable, so gate check 5 (no silence of 1 s or more) reports the natural pauses between beats and Short lines (1.03 to 1.35 s). They were always there in the speech; the old swelling floor hid them. Left as is, because closing them would move every cue time and need a full re-render. The Short's two longest are 1.03 and 1.05 s.

## Production gate (long)

Evidence legible at assertion: pass (name token, page and the right-panel card change together in every beat). Sources on screen: pass (B02 parity-check.json, B03 step scripts, B04/B06/B07/B10 audit and render-check files, B08 control column). Side-by-side held: B08 odd page and control stay on screen to the end of the beat. Page illustration and invented-data labels in every frame: pass.

## Shorts gate (11 checks, re-rendered Short)

Pass 1-4, 6 and 8-11 (check 5 as explained under Audio). First render failed 6 (arrow trunk in the left margin), 7 (type under 30 px), 8 (static runs of 3 to 7 s, fourteen of them), 9 (no motion in the first 0.5 s). Fixes: arrow trunk moved inside the margin, Short type floor raised to 30 px (header, chip label, parity text, audit labels, outcome cards, map), S05 texts shortened, a slow pulse on the name chip (2.4 s period) so something moves at every moment and from frame 1. Loop difference 0.05 levels.

Check 7 still prints FAIL, but only for the clause "plot ticks fs=30", which is a Week 34 chart condition this film does not have. The part that applies, text calls under 30 px, reports none. Honest limit: the text inside the page illustration (table headers, card labels) is smaller than 30 px by design; it is labelled "illustration" and every figure the narration cites is repeated in the 30 px panel.

## Findings

1. [EDIT, done] Long B07: the browser caveat ran off the right edge of the panel and was cut mid-word. Now wraps inside the panel.
2. [EDIT, done] Long B05: the place labels ("table cell", "chart script string") floated on screen for about six seconds before the landing-map box appeared. They now appear with the box.
3. [EDIT, done] Short: the four gate failures above.
4. [NOTE] Long B10, B11 and others hold a static frame for around 8 s while the narration continues. Each beat still adds a card as the narration moves, and the gate for stills motion applies to the Short only. If the user wants the same pulse on the long film, it is a one-line change and a 12-minute re-render.
5. [NOTE] The landing-map third row appears in B09 and S06 only, by design.

## What works

The name token in the amber chip changes with the narration (AM'D, NV</script>DA, <b>MSFT</b>) and the matching table cell and script line highlight with it, so each landing is seen, not just said. B05's arrows travel down the left margin into both places. B08's two columns sit side by side. The B11 title card closes the film with the channel line. The Short is one continuous scene with 0.5 s cross-fades and a 0.7 s fade back to its first frame.

## Not checked

Narration pronunciation of the spelled N in B06 (listening check, user). Real-time pacing against the audio (cue times come from Whisper word times plus 0.25 s lead). Captions are not yet made. The chart was never drawn in a browser, and the film says so.

## Addendum: trailing-residue sweep (same day)

The topic video's artifact check (`check_audio_artifacts.py`: energy in the gaps between spoken words, re-transcribed on its own) was run on this film's raw narration. It found six short blips of synthesiser residue, 0.13 to 0.17 s each and 6 to 15 dB under speech level, that Whisper heard as "Bye." or "...": B01 at 3.42 s and 25.38 s, B04 at 1.98 s, B07 at 10.18 s, B11 at 17.93 s, and the Short at 123.90 s. Each span was silenced with 25 ms fades (originals kept as `*.ungated2.wav`) and the masters rebuilt; cue times are unchanged. Two further spans (B04 0.17 to 0.78 s, Short 41.38 to 41.77 s) are the spoken "two hundred and fifty-six", which Whisper mistimes, so they stay. Re-run: no residue spans remain. Masters after: long -15.44 LUFS / -2.28 dBTP, Short -15.48 LUFS / -2.43 dBTP.


---

# Stage 4: final proof (staged masters)

Masters checked are the files in `Week 35/upload/`, byte-identical to the compiled output.

| Check | Long | Short |
|---|---|---|
| Size / fps / codec / tags | 3840x2160, 30, h264, bt709 tv | 2160x3840, 30, h264, bt709 tv |
| Duration, A/V match | 3:43.4, equal | 2:04.4, equal |
| Loudness / true peak | -15.44 LUFS / -2.28 dBTP | -15.48 LUFS / -2.45 dBTP |
| Black frames | none | none |
| Silence of 1 s or more | 12 beat-join pauses of 1.0 to 1.35 s (long films are not held to the Shorts rule) | none |
| Residue between words | 0 unexplained spans after the sweep | same |

**Shorts gate:** 10 of 11 pass. Check 5 (no silence of 1 s or more) failed at 1.03 s and 1.05 s after the audio rebuild, so the six zero-filled gaps between lines were shortened by 0.1 s each, every cue time shifted by the same amounts, and the Short was re-rendered and re-measured: it now passes. Check 7 prints FAIL only for its clause "plot ticks fs=30", a chart condition from an earlier film that does not exist here; the clause that applies (text calls under 30 px) reports none. I am not changing the check to hide it.

**Rubrics (my reading of my own work):** long 10/12 and Short 10/12 as scored at the script stage; no stage since has lowered either. Ship rule (teaching at least 8 and gate pass): met for both.

**Open, and said so:** the page was never opened in a browser; no real-time listen by me; the spelled N in B06 is a listening check by Tanmay; the YouTube links are placeholders.

Reviewed by Tanmay.
