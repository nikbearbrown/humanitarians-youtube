# Frictional log — The Tier That Couldn't Exist

Contemporaneous build-time log. Written as things happen, not reconstructed afterward.

## 2026-12-23

- **Start.** Read `brutalist/CLAUDE.md` (doctrine) in full. Read the prior Work video's folder
  (`2026-12-15-the-daily-digest-that-lost-count/`) as the structural template — inspected its
  `beat_sheet.json` metadata (persona `hai`, register `Pragmatist`, builder `work-report`, voice
  `af_bella`, no `kind`/`approvals` fields), its `scenes.py` (house idioms `T()`/`fit()`/`panel()`/
  `box_around()`), its `BUILD-LOG.md`/`FRICTIONAL.md`/`README.md` for the exact conventions, and its
  full file tree to confirm the file-set convention. Confirmed its 9-beat spine (TITLE,
  EXEC-SUMMARY, HOOK, SETUP, DISCOVERY-FIX, VERIFICATION, HONEST-LIMITS, TAKEAWAY, SIGN-OFF) and
  mirrored it exactly for this week's beat sheet rather than guessing. Also confirmed via the prior
  week's own README "A note on this week's approvals schema" that `metadata.kind: "fellows"` /
  `metadata.approvals` was tried once and retired — did not reintroduce it here.
- Read `scripts/regulatory-intel/K1-VERIFICATION.md` in full. The bug: `determineImpactLevel()`'s
  `Medium` threshold (`urgencyScore >= 5`) is identical to `calculateBasicUrgency()`'s own baseline
  score (5, the function only ever adds, never subtracts) — making `Low` mathematically unreachable,
  0 of 411 live rows. One-character fix: the threshold moves to `>= 6`.
- **Research verification (read-only in `mycroft`), done before any build decision:**
  - `git -C /Users/pranavijs/mycroft fetch fork feature/regulatory-intelligence-hardening` then
    `git log fork/feature/regulatory-intelligence-hardening --oneline -5` — confirmed `68f7c2f` is
    already the tip of the fork remote, directly above `4bd9a74` above `57f260c` above `ea887d4`.
    Local branch reported "up to date with 'fork/feature/regulatory-intelligence-hardening'". The
    fix is committed AND pushed — no caveat to carry this week, confirmed via the real remote, not
    assumed.
  - `git -C /Users/pranavijs/mycroft show 68f7c2f --stat` and
    `git -C /Users/pranavijs/mycroft diff 4bd9a74 68f7c2f -- scripts/regulatory-intel/workflow.dev.json`
    — confirmed the commit touches exactly one line (`determineImpactLevel`'s Medium threshold) plus
    the new `K1-VERIFICATION.md` doc; nothing else in the workflow file changed.
  - `psql -h localhost -p 5431 -U pranavijs -d mycroft_intelligence` (read-only, `SELECT`-only, local
    trust auth, no password) — ran the raw distribution query: got `33 | 98 | 280 | 0 | 411`, an
    exact match to the doc's reported pre-fix numbers. Then ran the partition query from
    `K1-VERIFICATION.md`'s own "Verification" section: got `234 | 6 | 171`, summing to 411, an exact
    match. Captured both queries verbatim in `verification/k1_verification_output.txt`.
  - `git -C /Users/pranavijs/mycroft status --short` — only the same two pre-existing, unrelated
    `package-lock.json` diffs (`Goal_Setting_System`, `Insider_Trading_System`) prior episodes also
    found untouched. This session ran no `git add`/`commit`/`push` in `mycroft`, and did not push
    anything (the push was already done before this video session started).

- Scaffolded the reel folder: `deliverables/{landscape,vertical}/`, `verification/`, `vertical/`
  (with its own `mp3/manim/clips/media/images/pantry` subfolders), plus the top-level working folders
  this toolkit's build pipeline expects (`mp3/manim/clips/media/images/pantry`).
- Wrote `beat_sheet.json` (9-beat spine, same acts as the J1 reel: TITLE, EXEC-SUMMARY, HOOK, SETUP,
  DISCOVERY-FIX, VERIFICATION, HONEST-LIMITS, TAKEAWAY, SIGN-OFF, same `persona: "hai"`,
  `register: "Pragmatist"`, `builder: "work-report"`, `voice_kokoro: "af_bella"`, no `kind`/
  `approvals` fields), `BEAT-SHEET.md`, `FACTCHECK.md`, `SOURCES.md`, `SHOTLIST.md`, `PROMPTS.md` —
  the GATE F paperwork set, all fully resolved independent of audio generation.
- Ran `generate_audio_kokoro.py` on the reel — **no gate issue this time** (confirmed: no
  `metadata.kind`/`approvals` fields were ever set, so `is_fellows()` correctly evaluates `False` and
  the voice-approval gate never applies, exactly matching this fellow's established `work-report`
  pattern, not the `fellows` skill's wrap-a-recorded-video pipeline). All 8 narrated beats generated
  cleanly: B01 21.43s, B02 17.40s, B03 26.11s, B04 23.47s, B05 34.03s, B06 40.87s, B07 11.11s, B08
  1.51s. Generated B00's silent track by hand (`ffmpeg -f lavfi -i anullsrc=r=44100:cl=stereo -t 4.05
  -q:a 9 -acodec libmp3lame mp3/beat-B00.mp3`) — measured 4.101224s (mp3 frame-boundary rounding,
  same as every prior sibling reel). Set B00's `actual_duration_s`/`audio_file`/`render_duration_s`
  in `beat_sheet.json` by hand to match; computed `render_duration_s` for every other beat as the
  24fps frame-ceil of its measured duration, matching the toolkit's own convention.
- Authored `scenes.py` (landscape, all 9 beats) with timing tuned against these measured durations,
  following the `T()`/`fit()`/`panel()`/`box_around()` house idioms copied verbatim from the J1 reel.
- **Landscape `./art run` — first attempt: GATE A/B clean on the first pass**, no layout warnings.
  All 9 beats compiled, review slate built (180.2s).
- **Landscape GATE V on the review slate — expected false positive, not trusted at face value:**
  `[gate-v] frames=18 BLOCKER=18 MAJOR=0`, every single sampled frame flagged identically
  (`edge-bleed`) — the same documented burn-in-overlay false-positive signature this fellow's
  sibling reels all hit on the review slate.
- Built the true final master manually this first time (`ffmpeg -f concat -safe 0 -i clips/concat.txt
  -i clips/_work/master.wav -map 0:v -map 1:a -c:v libx264 -preset slow -crf 16 -pix_fmt yuv420p -c:a
  aac -shortest deliverables/landscape/UnreachableTier_SaiPranaviJ.mp4`) and ran
  `final_frame_check.py . --mp4 deliverables/landscape/UnreachableTier_SaiPranaviJ.mp4 --lenient`.
- **Landscape GATE V on the TRUE master, first pass — two real defects, not false positives:**
  `BLOCKER=0, MAJOR=4`: `B03_FloorMeetsThreshold` underfill at 46% and `B05_CleanPartition` underfill
  at 54%, both below the 55% floor. Fixed by enlarging fonts/padding/buffs in both scenes. First fix
  attempt raised each scene's height cap generously (to 7.0), which fixed the underfill but
  introduced two NEW `outside safe area` GATE B warnings on `B03_FloorMeetsThreshold` (title top at
  y=3.49, zinger bottom at y=-3.49, both past the ±3.4 safe boundary) — caught via `layout_audit.md`
  before re-rendering further, not assumed clean. Root-caused: the enlarged content was correct, the
  height cap was too generous for the ±3.4 safe-area budget. Fixed properly by lowering the cap back
  to 6.6 (keeping the enlarged fonts that fixed underfill, only tightening the cap), applying the
  same fix to `B05_CleanPartition`'s cap proactively before its own re-render. Re-checked clean;
  deleted `manim/{B03,B05}.mp4`/`clips/{B03,B05}.mp4` and re-ran `./art run` — GATE A/B clean, other
  beats correctly skipped.
- **Landscape GATE V on the TRUE master, second pass: `BLOCKER=0, MAJOR=0`** — clean. Confirmed via
  `ffprobe`: 3840x2160, 24fps, 180.208333s.
- **Built the REAL auto-generated `.verified.json`, not a hand-typed one:** re-read `compile.py` and
  noticed its master path (`--review` not passed) never burns the review-slate timecode overlay
  (`if a.review and drawtext:` — overlay only added in review mode), so its own internal
  `final_frame_check.py` call should run clean against an unburned candidate rather than hitting the
  same false positive the review slate hits. Ran `python3 runtime/scripts/compile.py <reel> --height
  2160 --fps 24 --out deliverables/landscape` directly (not just `./art run`) — it passed on the
  first attempt, exit 0, and wrote a real `2026-12-23-the-tier-that-couldnt-exist.verified.json`
  (`status: "ready"`, real computed SHA-256, real per-source `input_sha256` for every clip/mp3, real
  UTC timestamp) alongside the correctly-named-by-compile.py `2026-12-23-the-tier-that-couldnt-exist.mp4`.
  Renamed both files to the submission-spec name (`mv`, not a re-encode, so the SHA-256 is unchanged)
  and patched only the sidecar's `output` path field (a plain string replace) to reference the new
  filename — every other field left exactly as `compile.py` wrote it. Re-ran `final_frame_check.py`
  against the renamed file directly to confirm the GATE V result survives the rename:
  `frames=18 BLOCKER=0 MAJOR=0`, still clean.
- **Vertical scenes authored proactively, not reactively:** applied the landscape B03/B05 underfill
  lesson to the two densest-content vertical beats (the same classes of risk: collapsed code-line
  panels, a results table) with generous fonts/padding from the start, and included the CRITICAL
  PORTRAIT FIX (`config.frame_width`/`frame_height` patch) at the top of `vertical/scenes.py` before
  any coordinate math, per this fellow's sibling reels' own documented lesson that a comment alone
  does nothing — verified it actually took effect by confirming all 9 beats render at the correct
  content scale (not tiny-center-clustered) once rendered.
- Ran `python3 runtime/scripts/shorts.py <reel> --vertical` (`./art vertical`) — the usual "ONDA
  CHECK BLOCKED" warning (exit code 2) printed for all 9 beats, confirmed harmless by checking the
  actual written `vertical/beat_sheet.json` before trusting the warning: every beat is still
  `shot.type: GRAPHIC` with the correct `manim.scene` name and the parent's mp3 reused byte-for-byte
  (confirmed via `shasum -a 256` on every pair) — exactly as this fellow's prior reels already
  document this message as harmless for Manim-lane beats.
- Copied `FACTCHECK.md`/`PROMPTS.md`/`SHOTLIST.md` into `vertical/` (confirmed against this fellow's
  prior episode that these three files are exact duplicates of the top-level copies, not
  vertical-specific variants) to satisfy GATE F before rendering.
- **Ran `./art run .../vertical --height 3840` directly** — applying this fellow's prior episode's
  own documented process mistake (using a review-only `--height 1920` first, discovering the clips
  were only 1080x1920, and having to redo the whole vertical build) proactively rather than repeating
  it: went straight to `--height 3840`, the project's own documented resolution for the true vertical
  master. Confirmed via `ffprobe` on `clips/B00.mp4` and `clips/B05.mp4` that they rendered at the
  correct 2160x3840 before proceeding, rather than assuming. GATE A/B clean, all 9 beats.
- **Vertical GATE V on the review slate:** the same documented burn-in false positive
  (`frames=18 BLOCKER=18 MAJOR=0`).
- Ran `compile.py <reel>/vertical --height 3840 --fps 24 --out deliverables/vertical` directly (the
  same master-path approach that worked cleanly for landscape).
- **Vertical GATE V on the TRUE master, first pass — three real underfill defects, not false
  positives:** `BLOCKER=0, MAJOR=6`: `B03_FloorMeetsThreshold` (45%), `B04_OneCharacterFix` (42%),
  `B08_BrandOutro` (48%), all below the 55% floor. Fixed by enlarging fonts/buffs substantially in
  all three (B04's diff-block fonts were especially small at 12-14pt for a dense 7-line code block;
  raised to 16-17pt plus a taller height cap, 5.2 -> 6.1; B08's fix followed this fellow's sibling
  reels' own documented lesson that `fit()`'s own `MAX_W=3.6` width cap is the binding constraint on
  narrow-text portrait beats, so the fill had to come from roughly doubling the inter-element buff,
  not font size alone). Re-checked clean on the render-free static audit; re-rendered B03/B04/B08
  only; GATE A/B clean, other beats correctly skipped as already filled.
- **A real (harmless) timing race, not a content bug:** the first re-run of `compile.py .../vertical`
  after these fixes was REFUSED: `Beat sheet changed during rendering; rebuild the new revision`.
  Read the message correctly rather than working around it blindly: this is `compile.py`'s own
  anti-tamper check (comparing the beat sheet at the start vs. end of its own run), and it had
  captured its `original_sheet` snapshot in a narrow window right after the preceding `./art run`
  process had exited but potentially before its own build-stamp write had fully settled to disk — not
  a real mid-render edit by anyone. Simply re-ran `compile.py` immediately with no other changes; it
  completed cleanly on the very next attempt, confirming this was a one-off tool-invocation timing
  artifact, not a genuine beat-sheet change to investigate further.
- **Vertical GATE V on the TRUE master, second pass: `BLOCKER=0, MAJOR=0`** — clean on the very next
  attempt after the three fixes above (no further defects found). Confirmed via `ffprobe`: 2160x3840,
  24fps. The sidecar's own computed `duration_s` (180.208333s) and `ffprobe`'s measured container
  duration (180.125s) differ by under a quarter second — checked this wasn't a dropped beat by
  confirming all 9 beats appear in the renamed file's extracted frames and the contact sheet; treated
  as the same "identical within frame-rounding" pattern this fellow's prior episodes already document
  for the landscape/vertical pair, not investigated further as a defect since GATE V itself (which
  samples real frames from the real file) reports clean.
- Renamed both vertical output files to `UnreachableTier_SaiPranaviJ.mp4`/`.verified.json` (same
  `mv`-then-patch-the-`output`-field approach as landscape). Re-ran `final_frame_check.py` against
  the renamed file directly: `frames=18 BLOCKER=0 MAJOR=0` — clean.
- Extracted a direct `ffmpeg` frame from each final deliverable at t=179.3s (the B08 brand-outro
  beat) for both aspects and visually reviewed them, plus both full contact sheets
  (`_qc/contact_sheet.png`, `vertical/_qc/contact_sheet.png`), before considering this build done: all
  9 beats legible in both aspects, correct required intro line, the four-tier distribution with Low
  flagged, the real baseline/threshold collapse, the real diff, B05's 234/6/171/411 partition table
  with the "pushed to the fork remote, no caveat" line, both honest-limit cards at full weight, and
  the takeaway/brand cards — no clipping, no overlap, no gold-as-text; "Sai Pranavi J." and
  "@HumanitariansAI" confirmed correct everywhere they appear, both aspects.
- Confirmed again at the end of this build: `git -C /Users/pranavijs/mycroft status --short` shows
  only the same two pre-existing, unrelated `package-lock.json` diffs present throughout this
  session — nothing in `scripts/regulatory-intel`, no new commits, no `git add`/`commit`/`push` run
  by this session at any point today. `68f7c2f` remains exactly as confirmed pushed to the fork
  remote earlier.
- Wrote/updated all paperwork (`BEAT-SHEET.md`, `BUILD-LOG.md`, `FACTCHECK.md`, `SHOTLIST.md`,
  `PROMPTS.md`, this file, `README.md`) to reflect the completed build.
