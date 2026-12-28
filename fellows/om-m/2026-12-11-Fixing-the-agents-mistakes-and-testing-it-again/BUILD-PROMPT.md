# BUILD-PROMPT — fixing-the-agents-mistakes-and-testing-it-again

The single paste-ready Claude Code prompt that rebuilds this reel end to end, in BOTH
orientations. Run from the `brutalist.art` toolkit root. Free/local — no API key, no spend.

---

```
Rebuild the reel at
D:/study_other/new_humanitarians/humanitarians-youtube/fellows/om-m/2026-12-11-Fixing-the-agents-mistakes-and-testing-it-again

Skill: ai-explainer, channel claude-hai. Read skills/make/ai-explainer/SKILL.md in full first.
Use the .venv interpreter and put .venv/Scripts on PATH so run.sh resolves python3 to it.

0. THE DATA IS THE SOURCE OF TRUTH
   figdata.json transcribes the author's own results from report.md, FRICTIONAL.md,
   narration_script.md's note block and source table, and README.md — and through them
   docs/v2_dev.md, docs/v2_test.md, DESIGN.md, manifests/v2_freeze.json and
   manifests/week9_gate.json. Every on-screen number is a prop read from figdata.json by
   build_beat_sheet.py. Never type a number into a scene or a beat sheet. The injection
   asserts, and MUST keep asserting:
       fixes:    exactly 5, exactly one accented, and it is P73
                 70 of 83 missed bonds at 3 companies  <- a majority, not all
                 dev v1 pinned at 85.8%                <- what 4 planned fixes did not move
       dev:      v2 96.2 > B0 90.9 > v1 85.8; v2-B0 lo > 0; 96.2 inside 94.1-98.0
       freeze:   freeze.quarters == test.quarters == 400   <- or v2-v1 is unpaired
                 crashes == 0; refused 0 < v1's 2
       test:     GAIN lo > 0        <- FRAMING half one: THE GAIN IS SHOWN
                 FLOOR hi < 0       <- FRAMING half two: AND IT IS STILL BELOW THE FLOOR
                 FLOOR.point < 0 < GAIN.point        <- they point opposite ways
                 both intervals strictly inside the drawn scale
       groups:   AI-25 lo < 0 < hi  <- CROSSES ZERO: "level with", never "better than"
                 other-75 hi < 0; the two point estimates on OPPOSITE sides of baseline
       cost:     v2 precision < v1 precision AND COST hi < 0   <- a SHOWN cost
       gains:    7 rows, all positive, ranked; top 4 > rest x 10
                 look-back (69) < reading fixes (117) AND look-back x 2 < 195
       scope:    Hertz extras (59) > matched (2) x 10; logged P75; result stands
       dev gain (+10.5) > test gain (+5.3)
       626 < 749
       no defect id outside P66-P75

   THE FRAMING HAS TWO HALVES AND BOTH ARE SHOWN. This is the trap in copying week 8's
   chassis, which had one. v2 - v1 is +5.3 (+2.3 to +9.0), clear of zero on the LOW side,
   so the reel IS entitled to say the fixes worked. v2 - B0 is -12.5 (-16.7 to -8.5),
   clear of zero on the HIGH side, so it must say in the same breath that the tracker
   still loses. B04 draws both on ONE signed scale, either side of ONE zero rule. A reel
   that reported only the first half would be reporting a success this week did not have.

   AND ON THE 25 AI COMPANIES THE WORD IS "LEVEL", NEVER "BETTER". v2 - B0 there is +3.6
   (-0.6 to +8.3), which CONTAINS zero. The point estimate is ABOVE the baseline and the
   interval crosses it, which makes "better" the single most tempting wrong word in the
   week. B05 carries two verdict chips and they must read differently. The build refuses
   the sheet if "better than copying", "beats the baseline", "beat the baseline", "ahead
   of copying", "outperforms" or "beats carry forward" appears anywhere in it.

   PRECISION FELL, AND THE DROP IS DRAWN WITH THE SAME GRAMMAR AS THE GAIN. -2.0 (-4.3 to
   -0.3) is as clear of zero as the gain is. Drawing the gain as a result and the drop as
   a grey caveat would be choosing which interval to believe by whether it flattered the
   week.

   FIVE CLAIMS ARE NOT MEASURED in figdata.json. They are named constants, and each beat
   that uses one SAYS SO on screen:
       GATE_RECORD   the week is CLEARED by Om Mali after manual review, 2026-12-11 (B08)
       JUDGMENTS     which filings matter and which rows are instruments is qwen3:4b's
                     judgment, flagged in every record (B08)
       SCOPE_CALL    Hertz's car-fleet notes are out of scope BY THE AUTHOR'S DECISION,
                     dated, and NOT by a measurement (B07/B08/B09)
       READING       that the reader fits the AI-25's tables is the author's reading (B05)
       TAG_NOT_MADE  the v2 git tag is made when the week's work is committed (B08)

   ONE NUMBER IS DELIBERATELY ON NO FRAME. The AI-25 paired v2 - v1 is +9.8 with a lower
   bound of exactly +0.0. It neither clears zero nor plainly crosses it, and any frame
   would have to pick a reading the figure does not support.

   python build_beat_sheet.py --check     # assertions only, writes nothing
   python build_beat_sheet.py             # regenerates beat_sheet.json

1. GATE CHECK
   - FACTCHECK.md: 34 rows. Read rows 8, 10, 12, 14, 15 and 24 first. Row 14 is a claim
     THIS BUILD GOT WRONG and had to fix: the annual-report look-back is NOT most of the
     test gain (69 of 195); it is the fix that mattered on PRACTICE data. Do not let that
     conflation back in.
   - PEDAGOGY.md must carry a signed verdict line. If it says PENDING, STOP and tell the
     human what they are being asked to sign. Do not pass --no-gate. NEVER write the
     signed-verdict phrase anywhere else in that file.
   - CHECKS-REPORT.md must exist before the first compile.
   - Do NOT touch README.md, FRICTIONAL.md, report.md or narration_script.md. All four are
     the author's, written before this build. The figure-to-beat map lives in BUILD-LOG.md.

2. AUDIO — the master clock
   python3 runtime/scripts/generate_audio_kokoro.py <reel>
   Kokoro am_onyx — the fellow's persistent voice across the series. Never change it silently.
   Then: python3 lock_durations.py beat_sheet.json
         python3 make_vertical.py          # rewires to 916 AND copies the same mp3s across
   Both cuts share the SAME mp3s. Never regenerate audio for the vertical cut.

   make_vertical.py matches the REGISTRATION SHAPE in Root.tsx, not a naming convention.
   Do not "simplify" that regex back to a `W<digits>` pattern.

3. RENDER — both orientations
   python3 runtime/scripts/remotion_scenes.py <reel> --force
   python3 runtime/scripts/remotion_scenes.py <reel>/vertical --force

   PASS --force AFTER ANY SCENE EDIT. remotion_scenes.py SKIPS any beat whose
   media/<BID>.mp4 already exists and prints `[remotion] B01: filled already (skip)`.
   Check the log says `ok:` and not `skip` before believing any gate result.

   DO NOT PASS --scale=2. It is HARDCODED inside remotion_scenes.py and is an argparse
   error on the command line. 4K is automatic. The per-beat intermediates render at 30fps;
   ./art run normalises the master to 24.

   `--only <BID>` re-renders ONE beat; it takes a single id, not a list.
   (generate_audio_kokoro.py --only DOES take several.)

   Twelve beats each, all Remotion, zero slates. The eight reel-local scenes live in
   runtime/remotion/src/FixingAndTestingAgain.tsx, registered in Root.tsx TWICE — 1920x1080
   and 1080x1920 under the <pattern>916 name, in the `adt-week9` folder.

   The composition ids are W9Fixes, W9Dev, W9Freeze, W9Test, W9Groups, W9Gains, W9Scope
   and W9Limits. All eight were checked free in Root.tsx before registration; a collision
   with the Private AI Valuation series' ids is SILENT.

   That file imports nothing from the weeks 0-8 reel files, by series convention: every
   earlier signed master stays re-renderable byte-identically.

   PREFLIGHT FIRST. `remotion_scenes.py <reel> --stills` renders 25/50/95% at 960x540 in
   seconds, against minutes per beat at 4K. Every one of the eight layout defects in this
   build was found that way, before a single 4K frame was rendered.

   NOTE: remotion_scenes.py loads the beat sheet at the START of a run and rewrites it at
   the END. Any edit during a long render is silently lost. Re-run build_beat_sheet.py and
   lock_durations.py afterwards if you touched it — both are idempotent.

4. COMPILE
   ./art run   <reel>                          # slate cut + clean master, 3840x2160
   ./art run   <reel>/vertical --height 3840   # slate cut + clean master, 2160x3840
   The vertical sheet carries "aspect_ratio": "9:16"; --height 2160 there would give 1215 wide.
   compile.py's --height DEFAULTS TO 720. A 4K reel compiled without it ships at 720p and
   GATE V graded there invents failures it would never raise at 4K.

5. VERIFY BY LOOKING
   python3 runtime/qc/final_frame_check.py <reel> --mp4 <the exact master you are shipping>
   python3 runtime/qc/final_frame_check.py <reel>/vertical --mp4 <the 916 master>
   PASS --mp4 EXPLICITLY. With two cuts in a folder the gate picks the first non-slate
   match, which is not necessarily the file you are delivering.

   Then READ the PNGs yourself, sampling each beat at ~0.95 of its own duration — source
   lines enter at 0.84, and B04's intervals ANIMATE OUTWARD FROM THE POINT ESTIMATE, so a
   frame sampled early shows intervals that have not yet reached their ends.

   Watch specifically:
   - B04 is the frame the reel turns on. Check at 4K, in BOTH orientations, that NEITHER
     interval touches the dashed zero rule, that no end cap can be mistaken for it, and
     that each band's NAME AND VALUE sit on that band's OWN SIDE of zero. The first cut of
     this scene anchored both labels at the left edge, so the positive band's name read
     against the negative band's interval.
   - B05's two verdict chips must say DIFFERENT things and be drawn differently (dashed
     outline for CROSSES ZERO, solid fill for CLEAR OF ZERO). If both read the same way
     the beat has lost its argument.
   - B06's bars must be bracketed to the fix that produced them: Gilead and Carnival to
     the reading fixes, Oracle and Intel to P73. In 9:16 those brackets are LISTED BELOW
     the chart, because beside it they run off the right edge.
   - B07 must draw the precision interval with the same grammar as B04's, and the decision
     beneath it must read as a dated judgment, not as a result.
   - B02's caveat is a full-width band under the number it disqualifies, never a footnote.
   - B08 has eight claim/limit pairs, the gate box and three next steps. READ IT IN 9:16
     FIRST — it is the densest foot in the reel. gateState holds ONE token.
   - B09's artifact card holds FIVE findings. Six overflowed it and the last was cut off.
   - Compare ink fraction across beats, not against a fixed threshold. A body beat markedly
     thinner than its siblings is underfilled even when GATE V scores its bbox 1.00.

6. NEVER
   - Never publish. The masters stay in this folder.
   - Never spend. Fellow tier is free end to end; a step asking for a key is a toolkit bug.
   - Never lift the four PNGs as media, and never copy them into images/ (compile output).
   - Never say version 2 beats the baseline. It beats it nowhere.
   - Never say it is "better" on the 25 AI companies. That interval crosses zero.
   - Never report the gain without the floor, or the floor without the gain.
   - Never report the recall gain as shown and the precision drop as noise.
   - Never present the scope decision as a measurement, or undated.
   - Never say the annual-report look-back is most of the test gain. It is 69 of 195.
   - Never imply the v2 tag was made.
   - Never invent a defect id.
   - Never drop B08. The reel ends on its own limits, as every episode in this series does.
```

---

## What a rebuild should produce

| Artifact | Spec |
|---|---|
| `Mycroft_OmMali_11_12_2026.mp4` | 3840×2160, 24fps |
| `vertical/Mycroft_OmMali_11_12_2026.mp4` | 2160×3840, same length |
| `*-slate.mp4` (both) | review cuts with beat IDs + running timecode |
| `_qc/REPORT.md` (both) | 0 BLOCKER, 0 MAJOR |

Twelve beats, zero slates, `$0.00`.
