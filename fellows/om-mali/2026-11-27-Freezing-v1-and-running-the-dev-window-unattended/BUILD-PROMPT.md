# BUILD-PROMPT — freezing-v1-and-running-the-dev-window-unattended

The single paste-ready Claude Code prompt that rebuilds this reel end to end, in BOTH
orientations. Run from the `brutalist.art` toolkit root. Free/local — no API key, no spend.

---

```
Rebuild the reel at
D:/study_other/new_humanitarians/humanitarians-youtube/fellows/om-mali/2026-11-27-Freezing-v1-and-running-the-dev-window-unattended

Skill: ai-explainer, channel claude-hai. Read skills/make/ai-explainer/SKILL.md in full first.
Use the .venv interpreter and put .venv/Scripts on PATH so run.sh resolves python3 to it.

0. THE DATA IS THE SOURCE OF TRUTH
   figdata.json transcribes the author's own saved results as published in pantry/*.svg
   (adt-w7-opening, adt-w7-unattended, adt-w7-accuracy, adt-w7-questions) and in
   narration_script.md's note block, source table and description.txt. ALL 16 BARS across
   the four figures were recomputed as ratios and had to agree with their printed fractions
   before the values were accepted. Every on-screen number is a prop read from figdata.json
   by build_beat_sheet.py. Never type a number into a scene or a beat sheet. The injection
   asserts, and MUST keep asserting:
       unattended: episodes 95 == 95; crashes == 0
                   company records < 95 of 95        <- THE REFUSAL MUST EXIST
                   sector records 12 == 12
       refused:    reported < 0                      <- it must be IMPOSSIBLE, not just wrong
                   |opening - repaid - reported| < 0.1
                   repaid > opening
       compare:    v1 recall < week 6 recall         <- FRAMING, half one
                   total debt v1 > week 6 AND v1 < B0
       interval:   every band lo < 0 < hi            <- FRAMING, half two
                   every band lo < point < hi
       reader:     recall, precision and total debt all rose; exactly 3 fixes
       denominators: reader "of" (76) != compare "of" (79), and their labels differ
       questions:  43 + 31 == 74; 5 + 13 == 18; flagged < unflagged
       no "oracle" anywhere in compare rows

   THE FRAMING ASSERTION HAS TWO HALVES AND BOTH MUST HOLD. v1's recall really is lower
   than week 6's — 85.8% against 90.1% — AND the paired interval runs -20.6 to +10.0, which
   CONTAINS ZERO. The honest sentence is "no difference shown", never "worse" and never
   "better". narration_script.md says it outright: 'Say "no difference shown", not "worse".'
   If any interval ever stopped containing zero the build MUST fail, because B05 and B06
   would then be entitled to a claim this reel does not make.

   FOUR CLAIMS ARE NOT MEASURED in figdata.json. They are named constants, and each beat
   that uses one SAYS SO on screen:
       GATE_RECORD   the week is DELEGATED, not CLEARED; no person reviewed it (B00/B08/B09)
       JUDGMENTS     which filings matter and which rows are instruments is qwen3:4b's
                     judgment; the hand-check transcriptions are a model's reading (B08)
       V1_IS         what the freeze contains, read from manifests/v1_freeze.json (B02)
       TAG_NOT_MADE  the v1 git tag is the author's to make, and is not made (B02/B08)

   NO DEFECT ID IS INVENTED. The week gives P59, P62-P68. Nothing else.

   FIVE DENOMINATORS RUN THROUGH THIS WEEK and two measures share a name. 95 episodes run ·
   94 opening reports read · 76 gradable on total debt · 45 quarters graded bond by bond ·
   79 graded on end-of-quarter total debt. B01's "Opening total debt within 2%" (of 76) and
   B05's "End-of-quarter total debt within 2%" (of 79) ARE NOT THE SAME MEASURE. The build
   asserts their denominators differ and their labels differ. Do not merge them.

   WEEK 6'S ORACLE START IS ON NO FRAME. narration_script.md: "oracle start is on no
   figure." It stays in description.txt, which is the author's. Do not add a fourth row
   to B05.

   python3 build_beat_sheet.py --check     # assertions only, writes nothing
   python3 build_beat_sheet.py             # regenerates beat_sheet.json

1. GATE CHECK
   - FACTCHECK.md: 35 rows. Read rows 2, 5, 8, 9, 10, 12, 16, 19 and 23 first. Row 9 is the
     denominator trap; row 10 is the claim the reel refuses to make.
   - PEDAGOGY.md must carry a signed verdict line. If it says PENDING, STOP and tell the
     human what they are being asked to sign. Do not sign it yourself unless the author has
     explicitly delegated it in this session, and if they have, RECORD THAT IT WAS
     DELEGATED rather than presenting it as a review. Do not pass --no-gate.
     NEVER write the signed-verdict phrase anywhere else in that file.
   - CHECKS-REPORT.md must exist before the first compile.
   - Do NOT touch README.md, FRICTIONAL.md or narration_script.md. All three are the
     author's, written before this build. The figure-to-beat map lives in BUILD-LOG.md.

2. AUDIO — the master clock
   python3 runtime/scripts/generate_audio_kokoro.py <reel>
   Kokoro am_onyx — the fellow's persistent voice across the series. Never change it silently.
   Then: python3 lock_durations.py beat_sheet.json
         python3 make_vertical.py          # rewires to 916 AND copies the same mp3s across
   Both cuts share the SAME mp3s. Never regenerate audio for the vertical cut.

   make_vertical.py matches the REGISTRATION TUPLE SHAPE in Root.tsx, not a naming
   convention. Do not "simplify" that regex back to a `W<digits>` pattern.

3. RENDER — both orientations
   python3 runtime/scripts/remotion_scenes.py <reel> --force
   python3 runtime/scripts/remotion_scenes.py <reel>/vertical --force

   PASS --force AFTER ANY SCENE EDIT. remotion_scenes.py SKIPS any beat whose
   media/<BID>.mp4 already exists and prints `[remotion] B01: filled already (skip)`. In
   week 5 two full re-render-and-recompile cycles were no-ops for exactly this reason, and
   GATE V re-graded the untouched video and reported it clean. Check the log says `ok:`
   and not `skip` before believing any gate result.

   DO NOT PASS --scale=2. It is HARDCODED inside remotion_scenes.py (line 151) and is an
   argparse error on the command line. 4K is automatic. The per-beat intermediates render
   at 30fps; ./art run normalises the master to 24.

   Twelve beats each, all Remotion, zero slates. The eight reel-local scenes live in
   runtime/remotion/src/FreezingV1.tsx, registered in Root.tsx TWICE — 1920x1080 and
   1080x1920 under the <pattern>916 name. `--only <BID>` re-renders one beat; it takes a
   single id, not a list.

   The composition ids are W7Reader, W7Freeze, W7Unattended, W7Refused, W7Compare,
   W7Interval, W7Questions and W7Limits. They deliberately avoid W7Bluf / W7Checks /
   W7Crash / W7Evidence / W7Factor / W7Panel / W7Tolerance / W7Verdicts — the Private AI
   Valuation series already owns those ids and a collision is SILENT.

   That file imports nothing from the weeks 0-6 reel files, by series convention: every
   earlier signed master stays re-renderable byte-identically.

   WATCH THE UNKNOWN-PROP WARNING. remotion_scenes.py prints, before rendering:
       [remotion] WARN <beat>: <Pattern> has no prop(s) named ... — zod will DROP them and
       render this beat with that field's DEFAULT text.
   Do not render through it. ClaudeVerdictArtifact's props are artifactTitle /
   artifactHeading / artifactLines, and ClaudeTitleOutro's is subline.

   NOTE: remotion_scenes.py loads the beat sheet at the START of a run and rewrites it at
   the END. Any edit during a long render is silently lost. Re-run build_beat_sheet.py and
   lock_durations.py afterwards if you touched it — both are idempotent.

4. COMPILE
   ./art run   <reel>                          # slate cut + clean master, 3840x2160
   ./art run   <reel>/vertical --height 3840   # slate cut + clean master, 2160x3840
   The vertical sheet carries "aspect_ratio": "9:16"; --height 2160 there would give 1215 wide.

5. VERIFY BY LOOKING
   python3 runtime/qc/final_frame_check.py <reel> --mp4 <the exact master you are shipping>
   python3 runtime/qc/final_frame_check.py <reel>/vertical --mp4 <the 916 master>
   PASS --mp4 EXPLICITLY. With two cuts in a folder the gate picks the first non-slate
   match, which is not necessarily the file you are delivering.

   Then READ the PNGs yourself, sampling each beat at ~0.95 of its own duration — footnotes
   and source lines enter at 0.80-0.90, and B06's intervals ANIMATE OUTWARD FROM THE POINT
   ESTIMATE, so a frame sampled at 0.5 shows intervals that do not yet cross zero, which is
   the opposite of the claim. The gate checks edge bleed, canvas fill and contrast. It does
   NOT check overlap, cannot tell whether a number is the RIGHT number, cannot tell whether
   a source line cites a file containing the claim, cannot tell whether a caption describes
   the chart beneath it, cannot tell an empty element from an intentional one, cannot tell
   whose words are on the frame, cannot tell whether a bar measures the thing the beat is
   about, will pass a frame whose ink is half its siblings' while bbox coverage reads 1.00,
   will pass two correct strings that are wrong beside each other, will pass a case-folded
   proper noun, will pass a figure stated as its own complement, will pass a divider rule
   with nothing under it, will pass a limit whose sentence has lost its subject, and will
   pass a beat that was never re-rendered at all, will pass ONE OPERATOR DRAWN WITH TWO
   DIFFERENT CHARACTERS on a single frame (B09 carried a true minus and an ASCII hyphen
   together), and will pass a MINUS THAT HAS WRAPPED AWAY FROM ITS FIGURE in 9:16.

   Watch specifically:
   - B03's middle bar is 94 of 95 — 98.9% of the track, a ~1% gap. If that gap is not
     visible, the beat's argument AND B04's reason to exist are invisible. Check it at 4K
     in BOTH orientations. This is the riskiest geometry in the reel.
   - B06 is the frame the reel turns on. Check the dashed zero reads unmistakably, that all
     three intervals visibly cross it, and that no interval end cap is mistaken for zero.
   - B04 has no bars and one very large negative figure. Check the minus sign reads at 4K
     and that the figure does not crowd the derivation stack.
   - B05 carries six bars with two-line labels. Check the foot in 9:16.
   - B07's split-track labels are positioned by percentage width. Check they do not collide
     in portrait.
   - B08 has six claim/limit pairs, the gate box and three next steps. READ IT IN 9:16
     FIRST — it is the densest foot in the reel.
   - Compare ink fraction across beats, not against a fixed threshold. A body beat markedly
     thinner than its siblings is underfilled even when GATE V scores its bbox 1.00.

6. NEVER
   - Never publish. The masters stay in this folder.
   - Never spend. Fellow tier is free end to end; a step asking for a key is a toolkit bug.
   - Never lift the pantry PNGs as media, and never copy them into images/ (compile output).
   - Never say v1 is "worse" than week 6. Every interval crosses zero.
   - Never show the recall fall without the interval that makes it meaningless.
   - Never show total debt rising on week 6 without it still being behind B0.
   - Never merge the two "total debt within 2%" measures. 76 and 79 are different.
   - Never present 94 of 95 as a pass. The author counts that half of the check as NOT MET.
   - Never draw a bar for a negative quantity.
   - Never imply the v1 tag was made, or that a person has reviewed this week.
   - Never invent a defect id.
   - Never drop B08. The reel ends on its own limits, as every episode in this series does.
```

---

## What a rebuild should produce

| Artifact | Spec |
|---|---|
| `Mycroft_OmMali_27_11_2026.mp4` | 3840×2160, 24fps |
| `vertical/freezing-v1-and-running-the-dev-window-unattended-916.mp4` | 2160×3840, same length |
| `*-slate.mp4` (both) | review cuts with beat IDs + running timecode |
| `_qc/REPORT.md` (both) | 0 BLOCKER, 0 MAJOR |

Twelve beats, zero slates, `$0.00`.
