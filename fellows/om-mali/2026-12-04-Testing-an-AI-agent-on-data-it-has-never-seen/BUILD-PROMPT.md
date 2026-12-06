# BUILD-PROMPT — testing-an-ai-agent-on-data-it-has-never-seen

The single paste-ready Claude Code prompt that rebuilds this reel end to end, in BOTH
orientations. Run from the `brutalist.art` toolkit root. Free/local — no API key, no spend.

---

```
Rebuild the reel at
D:/study_other/new_humanitarians/humanitarians-youtube/fellows/om-mali/2026-12-04-Testing-an-AI-agent-on-data-it-has-never-seen

Skill: ai-explainer, channel claude-hai. Read skills/make/ai-explainer/SKILL.md in full first.
Use the .venv interpreter and put .venv/Scripts on PATH so run.sh resolves python3 to it.

0. THE DATA IS THE SOURCE OF TRUTH
   figdata.json transcribes the author's own saved results as published in pantry/*.svg
   (adt-w8-once, adt-w8-results, adt-w8-where, adt-w8-groups) and in narration_script.md's
   note block, source table and description.txt. ALL 16 BARS across the four figures were
   recomputed as ratios and had to agree with their printed values before the numbers were
   accepted. Every on-screen number is a prop read from figdata.json by
   build_beat_sheet.py. Never type a number into a scene or a beat sheet. The injection
   asserts, and MUST keep asserting:
       run:      episodes 400 == 400; crashes == 0
                 company records < 400 of 400     <- the contract refused two
                 sector records 12 == 12
                 |47+43+185 - 276| <= 2           <- ROUNDING, never drawn as a sum
                 100 AI-25 quarters + 300 other == 400
       floor:    v1 - B0 hi < 0                   <- FRAMING, half one: THE LOSS IS SHOWN
                 A4 - v1 lo > 0                   <- the cause is located
       groups:   AI-25 lo < 0 < hi                <- FRAMING, half two: NOT everywhere
                 other-75 hi < 0
       mechanism: B0 recall - v1 recall > 0.15 AND |B0 prec - v1 prec| < 0.03
       causes:   483+159+78+43+38 == 801 AND 483 > 318
                 Mastercard got == of
       ablations: each effect * 10 < the 17.8-point deficit
                 1.11x re-derived from 9.1 / 8.2
       denominators: 400, 329 and 358 are three different populations
       A4's note must contain "answer key"
       no defect id outside P68, P69, P70, P71

   THE FRAMING ASSERTION IS THE MIRROR OF WEEK 7'S, AND THAT IS THE TRAP IN COPYING LAST
   WEEK'S CHASSIS. Weeks 2-7 all ended at "no difference shown" because every interval
   crossed zero. THIS ONE DOES NOT: v1 - B0 on recall is -17.8 points, -22.8 to -13.2,
   clear of zero. The reel IS entitled to say the tracker lost, and B03 says it plainly.
   If that interval ever reached zero the build MUST fail.

   AND THE ENTITLEMENT IS NOT UNIVERSAL. On the 25 AI companies the paired difference is
   -6.3 (-18.5 to +5.2), which DOES contain zero, so there the sentence goes back to "no
   difference shown". B06 draws TWO DIFFERENT VERDICTS, one per group. A reel that said
   "it fails everywhere" would be overclaiming by exactly one subgroup.

   A4 IS NOT A SYSTEM ANYONE COULD RUN. Its starting ledger is borrowed from the answer
   key. Every frame that shows it says so in its own note, and the build asserts that
   note. An oracle start presented as a result is the single most misleading thing this
   reel could put on a frame.

   FOUR CLAIMS ARE NOT MEASURED in figdata.json. They are named constants, and each beat
   that uses one SAYS SO on screen:
       GATE_RECORD   the week is CLEARED by Om Mali after manual review, 2026-12-05 (B08/B09)
       JUDGMENTS     which filings matter and which rows are instruments is qwen3:4b's
                     judgment, flagged in every record (B08)
       READING       the five cause classes are code; WHY the years go missing is the
                     author's reading of the ledgers (B04/B08)
       TAG_NOT_MADE  the v1 git tag is the author's to make, and is not made (B08)

   THREE DENOMINATORS RUN THROUGH THIS WEEK: 400 quarters run, 329 graded bond by bond,
   358 gradable on total debt. Each column head on B02 carries its own. Do not merge them.

   TWO NUMBERS ARE DELIBERATELY ON NO FRAME. The v1 - B1 paired difference (-21.9, -26.8
   to -17.4) is the exact mirror of the A4 gap, because B1 and A4 land on the same 95.7%
   recall; both on one frame would read as two pieces of evidence. And week 7's dev recall
   is recorded 90.9% in FRICTIONAL.md against 90.1% in week 7's own build — unresolved, so
   B03 refers to last week only as "every interval crossed zero".

   python3 build_beat_sheet.py --check     # assertions only, writes nothing
   python3 build_beat_sheet.py             # regenerates beat_sheet.json

1. GATE CHECK
   - FACTCHECK.md: 38 rows. Read rows 8, 13, 17, 19, 20, 27 and 37 first. Row 8 is the sum
     that does not resolve; row 19 is the number kept off every frame; row 27 is the
     subgroup that forbids the headline sentence.
   - PEDAGOGY.md must carry a signed verdict line. If it says PENDING, STOP and tell the
     human what they are being asked to sign. Do not pass --no-gate. NEVER write the
     signed-verdict phrase anywhere else in that file.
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
   runtime/remotion/src/TestingOnUnseenData.tsx, registered in Root.tsx TWICE — 1920x1080
   and 1080x1920 under the <pattern>916 name. `--only <BID>` re-renders one beat; it takes
   a single id, not a list.

   The composition ids are W8Once, W8Table, W8Floor, W8Causes, W8Pairing, W8Groups,
   W8NoHelp and W8Limits. They deliberately avoid W8Bluf / W8Remark / W8ByCompany /
   W8Dispersion / W8Window / W8Propagation / W8Caveat / W8Guards — the Private AI Valuation
   series already owns those ids and a collision is SILENT.

   That file imports nothing from the weeks 0-7 reel files, by series convention: every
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
   compile.py's --height DEFAULTS TO 720. A 4K reel compiled without it ships at 720p and
   GATE V graded there invents failures it would never raise at 4K.

5. VERIFY BY LOOKING
   python3 runtime/qc/final_frame_check.py <reel> --mp4 <the exact master you are shipping>
   python3 runtime/qc/final_frame_check.py <reel>/vertical --mp4 <the 916 master>
   PASS --mp4 EXPLICITLY. With two cuts in a folder the gate picks the first non-slate
   match, which is not necessarily the file you are delivering.

   Then READ the PNGs yourself, sampling each beat at ~0.95 of its own duration — footnotes
   and source lines enter at 0.80-0.90, and B03's intervals ANIMATE OUTWARD FROM THE POINT
   ESTIMATE, so a frame sampled early shows intervals that have not yet reached their ends.
   The gate checks edge bleed, canvas fill and contrast. It does NOT check overlap, cannot
   tell whether a number is the RIGHT number, cannot tell whether a source line cites a
   file containing the claim, cannot tell whether a caption describes the chart beneath it,
   cannot tell an empty element from an intentional one, cannot tell whose words are on the
   frame, cannot tell whether a bar measures the thing the beat is about, will pass a frame
   whose ink is half its siblings' while bbox coverage reads 1.00, will pass two correct
   strings that are wrong beside each other, will pass a case-folded proper noun, will pass
   a figure stated as its own complement, will pass a divider rule with nothing under it,
   will pass a limit whose sentence has lost its subject, will pass a beat that was never
   re-rendered at all, will pass ONE OPERATOR DRAWN WITH TWO DIFFERENT CHARACTERS on a
   single frame, will pass a MINUS THAT HAS WRAPPED AWAY FROM ITS FIGURE in 9:16, and will
   pass AN INTERVAL DRAWN TOUCHING A ZERO LINE IT IS ASSERTED TO CLEAR.

   Watch specifically:
   - B03 is the frame the reel turns on, and it is the INVERSE of week 7's B06. Check at
     4K, in BOTH orientations, that NEITHER interval touches the dashed zero rule, and
     that no end cap can be mistaken for that rule. If the gap closes, the beat says the
     opposite of what it is asserting.
   - B02 is a four-column table in landscape and four cards in portrait. Check that every
     column head carries its own denominator in BOTH, and that 329 and 358 never swap.
   - B05's due-year field is drawn as an EMPTY RULE. Check it reads as absence, not as a
     value that failed to render.
   - B06 carries two verdict chips and they must say DIFFERENT things. If both read the
     same way the beat has lost its argument.
   - B07's two slivers must be visible as marks and still obviously tiny. A sliver that
     renders at zero width looks like a bug; one that renders large is a lie.
   - B01's session strip has two gaps in it. Check they read as stops, not as a rendering
     gap, and that nothing on that frame invites the viewer to add 47 + 43 + 185.
   - B08 has seven claim/limit pairs, the gate box and three next steps. READ IT IN 9:16
     FIRST — it is the densest foot in the reel.
   - Compare ink fraction across beats, not against a fixed threshold. A body beat markedly
     thinner than its siblings is underfilled even when GATE V scores its bbox 1.00.

6. NEVER
   - Never publish. The masters stay in this folder.
   - Never spend. Fellow tier is free end to end; a step asking for a key is a toolkit bug.
   - Never lift the pantry PNGs as media, and never copy them into images/ (compile output).
   - Never say the tracker fails everywhere. The AI-25 interval crosses zero.
   - Never present A4's oracle start as a result, or without saying where its start comes from.
   - Never draw 47 + 43 + 185 as an addition. It gives 275 against a reported 276.
   - Never merge 400, 329 and 358.
   - Never put the v1 - B1 paired difference on the same frame as the A4 gap.
   - Never present 398 of 400 as a pass. Two records were refused, and they are named.
   - Never imply the v1 tag was made.
   - Never invent a defect id.
   - Never drop B08. The reel ends on its own limits, as every episode in this series does.
```

---

## What a rebuild should produce

| Artifact | Spec |
|---|---|
| `Mycroft_OmMali_04_12_2026.mp4` | 3840×2160, 24fps |
| `vertical/Mycroft_OmMali_04_12_2026.mp4` | 2160×3840, same length |
| `*-slate.mp4` (both) | review cuts with beat IDs + running timecode |
| `_qc/REPORT.md` (both) | 0 BLOCKER, 0 MAJOR |

Twelve beats, zero slates, `$0.00`.
