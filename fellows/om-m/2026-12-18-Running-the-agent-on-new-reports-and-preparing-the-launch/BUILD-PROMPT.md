# BUILD-PROMPT — running-the-agent-on-new-reports-and-preparing-the-launch

The single paste-ready Claude Code prompt that rebuilds this reel end to end, in BOTH
orientations. Run from the `brutalist.art` toolkit root. Free/local — no API key, no spend.

---

```
Rebuild the reel at
D:/study_other/new_humanitarians/humanitarians-youtube/fellows/om-m/2026-12-18-Running-the-agent-on-new-reports-and-preparing-the-launch

Skill: ai-explainer, channel claude-hai. Read skills/make/ai-explainer/SKILL.md in full first.
Use the .venv interpreter and put .venv/Scripts on PATH so run.sh resolves python3 to it.

0. THE DATA IS THE SOURCE OF TRUTH
   figdata.json transcribes the author's own results from report.md, FRICTIONAL.md,
   narration_script.md's note block and source table, and README.md — and through them
   docs/live.md, docs/demo.md, docs/findings.md, manifests/v2_freeze.json and
   manifests/week10_gate.json. Every on-screen number is a prop read from figdata.json by
   build_beat_sheet.py. Never type a number into a scene or a beat sheet. The injection
   asserts, and MUST keep asserting:
       overall:  v2 81.4 < B0 95.7 < B1 98.9
                 vs_b0 hi < 0        <- BEHIND IS SHOWN, and this is the number that leads
                 vs_b1 hi < 0
                 lo < point < hi
       AI-25:    vs_b0 lo == 0.0     <- EXACTLY zero. "ahead" is fair; "shown" is not
                 vs_b0 point > 0 and touches_zero is True
                 paired_n == 9       <- and the 9 is ON THE FRAME
                 vs_b1 hi == 0.0     <- the pattern reader is LEVEL there, never beaten
                 b1 >= v2
       other:    vs_b0 hi < 0; other.point < all.point
       every group: paired_n < n     <- two denominators, both drawn
       runs:     replay ran == of, crashes == 0, graded + awaiting == ran (91 + 8 = 99)
                 daily ran == of == 25; 23 + 2 == 25
       live:     exactly one hot step, and it is the LAST one
       launch:   exactly one hot row, and it is the LAST one (the gap)
       amd:      matched + missed == bonds, BOTH rows
                 v2.matched - b0.matched == new_bonds (4)
                 (ledger - report) / report * 100 RECOMPUTED == pct (12.7), and pct > 2
       bonds:    ai_caught == ai_of (10 of 10); all_caught < all_of; b0_caught == 0
       gate:     state is one token, "CLEARED"; no parenthetical in `where`
       words:    body beats 42-58; total 400-480
       no defect id outside P66-P75

   THE SHAPE INVERTS WEEK 9 AND KEEPS ITS DISCIPLINE. Week 9 had a gain that was shown and
   a floor beneath it. Here the tracker is BEHIND overall by an interval entirely below
   zero, and AHEAD on the AI-25 by an interval whose lower bound is EXACTLY +0.0. The
   number that generalises leads: B02 carries the overall result, B03 splits it. A reel
   that opened on the AI-25 would be reporting a week this one did not have.

   "AHEAD" IS THE ONLY WORD THE AI-25 NUMBER ALLOWS. +9.3 (+0.0 to +20.3) does not clear
   zero and does not plainly cross it — it TOUCHES it, on nine quarters. The author's own
   note is "'Ahead' is fair but the interval touches zero." The build refuses the sheet if
   "significantly ahead", "significantly better", "beats copying forward", "beat copying
   forward", "beats the baseline", "better than copying", "outperforms" or "proves it
   works" appears anywhere in it. B03 draws that band running precisely TO the dashed zero
   rule with an OUTLINE chip; a band clear of zero gets a FILLED one.

   THE SEPTEMBER RUN IS A REPLAY AND IS CALLED ONE EVERYWHERE. The Q3 2026 reports existed
   before the run; each was read with the cut-off at the moment it was filed. Unseen, but
   NOT run before the report existed. This is the explicit condition the author cleared the
   week's gate on. The build asserts the caveat string reaches the sheet and refuses it if
   "ran live on" or "the first live run" appears. Only the daily records can make the
   second claim, and their first grades arrive February to April 2027.

   THE OTHER BASELINE TRAVELS WITH THE GOOD NEWS. On the AI-25 the pattern reader found
   100.0% to the tracker's 99.0% (paired -1.0, -4.9 to +0.0). The tracker's one favourable
   comparison is against ONE of two baselines and the other is level with it. Drawing the
   first without the second lets the frame read as a win.

   THREE CLAIMS ARE NOT MEASURED. They are the author's decisions and each beat that uses
   one SAYS SO on screen:
       replay_counts  that the September replay counts as the first live episodes graded
                      automatically, recorded as a replay (B02)
       ahead          that "ahead" on the AI companies is fair while the interval touches
                      zero (B03)
       demo_meets     that the fresh run from an empty folder meets the demo check (B05)
       GATE_RECORD    the week is CLEARED by Om Mali after reviewing docs/live.md,
                      docs/findings.md and docs/demo.md, 2026-12-18 (B06)

   TWO FIGURES ARE DELIBERATELY ON NO FRAME. Precision (v2 91.6 vs 95.5 and 95.6) points
   the same way as recall and would be a fourth number on an already dense B02. Total debt
   within 2% across the replay (24 of 83) is a third denominator on top of 91 and 72;
   B04 carries that idea with AMD's own +12.7%.

   python build_beat_sheet.py --check     # assertions only, writes nothing
   python build_beat_sheet.py             # regenerates beat_sheet.json

1. GATE CHECK
   - FACTCHECK.md: 33 rows. Read rows 6, 9, 12, 14, 16 and 22 first. Row 6 is the caveat
     the gate was cleared on; row 12 is the interval that is exactly zero; row 14 is the
     denominator it rests on; row 16 is the baseline that must travel with it; row 22 is a
     figure the build RECOMPUTES rather than trusts.
   - PEDAGOGY.md must carry a signed verdict line. If it says PENDING, STOP and tell the
     human what they are being asked to sign. Do not pass --no-gate. NEVER write the
     signed-verdict phrase anywhere else in that file.
   - CHECKS-REPORT.md must exist before the first compile.
   - GATE F wants non-empty FACTCHECK.md, SHOTLIST.md and PROMPTS.md in EACH folder,
     vertical/ included. make_vertical.py does not copy them.
   - Do NOT touch README.md, FRICTIONAL.md, report.md or narration_script.md. All four are
     the author's, written before this build. The figure-to-beat map lives in BUILD-LOG.md.

2. AUDIO — the master clock
   python3 runtime/scripts/generate_audio_kokoro.py <reel>
   Kokoro am_onyx — the fellow's persistent voice across the series. Never change it silently.
   Then: python3 lock_durations.py beat_sheet.json
         python3 make_vertical.py          # rewires to 916 AND copies the same mp3s across
   Both cuts share the SAME mp3s. Never regenerate audio for the vertical cut.

   RE-RUNNING build_beat_sheet.py REWRITES THE SHEET WITHOUT durationInSeconds. Always
   re-run lock_durations.py and then make_vertical.py after it, and confirm
   "missing durationInSeconds: none" in BOTH sheets before rendering anything.

   metadata carries voice_policy: "persistent" and NO approvals block. That is correct and
   deliberate: build_safety.approval_subjects() only demands a voice approval when
   is_fellows(sheet) is true, i.e. voice_policy == "persistent-fellow-selected", which is
   the marker for a reel whose B04 is the fellow's own footage. This reel has none.

3. RENDER — both orientations
   python3 runtime/scripts/remotion_scenes.py <reel> --force
   python3 runtime/scripts/remotion_scenes.py <reel>/vertical --force

   PASS --force AFTER ANY SCENE EDIT. remotion_scenes.py SKIPS any beat whose
   media/<BID>.mp4 already exists and prints `[remotion] B01: filled already (skip)`.
   Check the log says `ok:` and not `skip` before believing any gate result.

   DO NOT PASS --scale=2. It is HARDCODED inside remotion_scenes.py and is an argparse
   error on the command line. 4K is automatic.

   `--only <BID>` re-renders ONE beat; it takes a single id, not a list.

   Ten beats each, all Remotion, zero slates. The six reel-local scenes live in
   runtime/remotion/src/RunningLiveAndLaunch.tsx, registered in Root.tsx TWICE — 1920x1080
   and 1080x1920 under the <pattern>916 name, in the `adt-week10` folder.

   The composition ids are W10Live, W10Replay, W10Split, W10Amd, W10Launch and W10Open.
   All six were checked free in Root.tsx before registration; an id collision is SILENT.

   That file imports nothing from the weeks 0-9 reel files, by series convention: every
   earlier signed master stays re-renderable byte-identically.

   PROPS MUST MATCH THE ZOD SCHEMA EXACTLY. An undeclared prop is silently STRIPPED and
   the component renders its DEFAULT content with a clean `ok:` log — this build shipped
   B07 showing "The split — Chat / Cowork / Code" before it was caught by eye.
       ClaudeVerdictArtifact: artifactTitle, artifactHeading, artifactLines[str]
                              (NOT title / subtitle / findings)
       ClaudeTitleOutro:      title, slug, mascotAnimation, lectureLayout (NOT subtitle)
       ClaudeComposerAsk:     command, topic, segment, greeting, runningText, output,
                              folderLabel, modelLabel (NOT effortLabel)
   build_beat_sheet.py now carries a TOOLKIT_PROPS guard that fails on any unknown key.

   PREFLIGHT FIRST. `remotion_scenes.py <reel> --stills` renders 25/50/95% at 960x540 in
   seconds, against minutes per beat at 4K, and final_frame_check.py --frames-dir grades
   the PNGs directly. Note GATE V itself samples only 50% and 85%, so a defect that shows
   only on a -25 still is not something the real gate will ever see.

4. COMPILE — GATE T FIRST, AND WITH --out
   ./art final <reel>           --height 2160 --out <reel>/mp4
   ./art final <reel>/vertical  --height 3840 --out <reel>/vertical/mp4
   ./art final runs GATE T (runtime/scripts/type_check.py) before it cuts; calling
   compile.py directly walks past it. Without --out the master lands in the toolkit's
   renders/, which breaks "videos travel with their book".
   compile.py's --height DEFAULTS TO 720. A 4K reel compiled without it ships at 720p and
   GATE V graded there invents failures it would never raise at 4K.
   The vertical sheet carries "aspect_ratio": "9:16"; --height 2160 there gives 1215 wide.

5. VERIFY BY LOOKING
   python3 runtime/qc/final_frame_check.py <reel> --mp4 <the exact master you are shipping>
   python3 runtime/qc/final_frame_check.py <reel>/vertical --mp4 <the 916 master>
   PASS --mp4 EXPLICITLY. With two cuts in a folder the gate picks the first non-slate
   match, which is not necessarily the file you are delivering. Never judge 9:16 against
   the slate cut: its burn-in chrome sits flush to the top and bottom edges and trips
   portrait edge-bleed on every frame, including the toolkit's own bookends.

   Then READ the PNGs yourself, sampling each beat at ~0.95 of its own duration.

   Watch specifically:
   - B03 is the frame the reel turns on. At 4K, in BOTH orientations: the AI-25 band's low
     cap must land EXACTLY on the dashed zero rule and be readable as touching it, not as
     short of it or across it; the other two bands must be clear of it; and each band's
     name and value must sit on that band's OWN side of zero.
   - B03's chips must be drawn differently — outline for touching, filled for clear. If
     they read the same the beat has lost its argument. Each band's paired n is beside it.
   - B07 must show THIS WEEK's five findings, not the component's default card.
   - B04's two ledger rows must both sum matched + missed to 8, the three word→value pairs
     must be legible at 9:16, and the +12.7% must be on the same frame as the 8-of-8.
   - B01's fourth step takes the accent plate and nothing else does.
   - B05's fifth row is the gap and carries the accent at the same weight as the rest.
   - B06 is the densest foot in the reel — read it in 9:16 FIRST. gateState holds ONE token.
   - B00 and B08 in PORTRAIT: ClaudeComposerAsk's segment title used to size off `height`
     and wrap at the frame edge. Both are fixed in the shared component; confirm the title
     stays inside title-safe at 1080x1920.
   - Compare ink fraction across beats, not against a fixed threshold. A body beat markedly
     thinner than its siblings is underfilled even when GATE V scores its bbox 1.00.

6. NEVER
   - Never publish. The masters stay in this folder.
   - Never spend. Fellow tier is free end to end; a step asking for a key is a toolkit bug.
   - Never lift the four PNGs as media, and never copy them into images/ (compile output).
   - Never call the September run live, or say the tracker was graded ahead of a report.
   - Never say the AI-25 result is shown, significant, or that it beats copying forward.
   - Never print a paired interval without its own paired n.
   - Never report the AI-25 result without the overall one, or without the pattern reader.
   - Never present a decision (the replay, the demo check, contract 1.0) as a measurement.
   - Never invent a defect id.
   - Never drop B06. The reel ends on its own open questions, as every episode does.
```

---

## What a rebuild should produce

| Artifact | Spec |
|---|---|
| `mp4/Mycroft_OmMali_18_12_2026.mp4` | 3840×2160, 24fps |
| `vertical/mp4/Mycroft_OmMali_18_12_2026.mp4` | 2160×3840, same length |
| `TYPECHECK.md` (both) | GATE T PASS, 0 FAIL |
| `_qc/REPORT.md` (both) | 0 BLOCKER, 0 MAJOR |

Ten beats, zero slates, `$0.00`.
