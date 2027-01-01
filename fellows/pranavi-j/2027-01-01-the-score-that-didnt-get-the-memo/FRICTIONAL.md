# Frictional log — The Score That Didn't Get the Memo

Contemporaneous build-time log. Written as things happen, not reconstructed afterward.

## 2027-01-01

- **Start.** Read `brutalist/CLAUDE.md` (doctrine) in full. Read last week's Work video's folder
  (`2026-12-23-the-tier-that-couldnt-exist/`) as the structural template — inspected its
  `beat_sheet.json` metadata (persona `hai`, register `Pragmatist`, builder `work-report`, voice
  `af_bella`, no `kind`/`approvals` fields), its `scenes.py` (house idioms `T()`/`fit()`/`panel()`/
  `box_around()`), its `BUILD-LOG.md`/`FRICTIONAL.md`/`README.md` for the exact conventions, and its
  full file tree to confirm the file-set convention. Confirmed its 9-beat spine (TITLE,
  EXEC-SUMMARY, HOOK, SETUP, DISCOVERY-FIX, VERIFICATION, HONEST-LIMITS, TAKEAWAY, SIGN-OFF) and
  mirrored it exactly for this week's beat sheet rather than guessing. Also confirmed via last
  week's own README that `metadata.kind: "fellows"` / `metadata.approvals` was tried once and
  retired — did not reintroduce it here.
- Read `scripts/regulatory-intel/L1-VERIFICATION.md` in full. The bug: `extractKeywords()` and
  `calculateBasicUrgency()` each maintain their own, independently-written keyword list for the same
  two concepts (enforcement, fraud); the broader list sets `is_enforcement`/the `fraud` flag
  (authoritative downstream), but the narrower, separately hard-coded list is all that moves the
  displayed `urgency_score`. Fixed by making `calculateBasicUrgency` reuse the single
  `keywordMatches` object instead of its own separate list.
- **Research verification (read-only in `mycroft`), done before any build decision:**
  - `git -C /Users/pranavijs/mycroft fetch fork feature/regulatory-intelligence-hardening` then
    `git log fork/feature/regulatory-intelligence-hardening --oneline -8` — confirmed `d80ad57` (L1)
    is already the tip of the fork remote, directly above `68f7c2f` (K1), `4bd9a74` (J1), `57f260c`
    (I1), `ea887d4` (H1). The fix is committed AND pushed — no caveat to carry this week, confirmed
    via the real remote, not assumed.
  - `git -C /Users/pranavijs/mycroft show d80ad57 --stat` and
    `git -C /Users/pranavijs/mycroft diff 4bd9a74 d80ad57 -- scripts/regulatory-intel/workflow.dev.json`
    — confirmed the commit touches exactly `calculateBasicUrgency`'s signature (adds a
    `keywordMatches` parameter), its two narrower inline checks (replaced by
    `keywordMatches.enforcement`/`keywordMatches.fraud`), and the one call site, plus K1's
    already-landed Medium threshold; nothing else in the workflow file changed.
  - `git -C /Users/pranavijs/mycroft status --short` — only the same two pre-existing, unrelated
    `package-lock.json` diffs (`Goal_Setting_System`, `Insider_Trading_System`) prior episodes also
    found untouched. This session made no changes to the `mycroft` repo and ran no
    `git add`/`commit`/`push` there; it ran no git command beyond read-only
    `log`/`diff`/`status`/`show`/`fetch`.
  - `psql -h localhost -p 5431 -U pranavijs -d mycroft_intelligence` (read-only, `SELECT`-only, local
    trust auth, no password) — confirmed 411 total rows, and a direct SQL sanity check of nonzero
    broader-catches-narrower-misses rows (12 for enforcement, 1 for fraud).
  - Because this fix depends on WHICH keywords a row's text actually contains (not just its already-
    stored numeric columns), did a full independent re-derivation rather than stopping at the SQL
    sanity check: exported `id`/`title`/`content`/`urgency_score`/`impact_level`/`is_enforcement`/
    `keyword_matches->>'fraud'` for all 411 rows via `psql ... row_to_json` (to avoid TSV
    embedded-newline corruption in `content`), ported both the pre-L1 and post-L1
    `calculateBasicUrgency()` plus `determineImpactLevel()` at the pre-K1 threshold (matching what's
    actually stored, since the K1/L1 workflow fixes change future scoring, not a retroactive backfill
    of already-ingested rows) to Python (`python3 -I`, read-only), and re-ran them against the real
    text. Result: **408/411 reproducible, non-reproducible ids exactly `[2, 3, 4]`, 9 corrected ids
    exactly `[112, 153, 338, 347, 483, 555, 1008, 1028, 1093]`, 0 `impact_level` changes** — an exact
    match to `L1-VERIFICATION.md`'s own reported figures on every count, not just close. Captured the
    full session transcript (git output, SQL, Python reproduction) in
    `verification/l1_verification_output.txt`.

- Scaffolded the reel folder: `deliverables/{landscape,vertical}/`, `verification/`, `vertical/`
  (with its own `mp3/manim/clips/media/images/pantry` subfolders), plus the top-level working folders
  this toolkit's build pipeline expects (`mp3/manim/clips/media/images/pantry`).
- Wrote `beat_sheet.json` (9-beat spine, same acts as the K1 reel: TITLE, EXEC-SUMMARY, HOOK, SETUP,
  DISCOVERY-FIX, VERIFICATION, HONEST-LIMITS, TAKEAWAY, SIGN-OFF, same `persona: "hai"`,
  `register: "Pragmatist"`, `builder: "work-report"`, `voice_kokoro: "af_bella"`, no `kind`/
  `approvals` fields), `BEAT-SHEET.md`, `FACTCHECK.md`, `SOURCES.md`, `SHOTLIST.md`, `PROMPTS.md` —
  the GATE F paperwork set, all fully resolved independent of audio generation.
- Ran `generate_audio_kokoro.py` on the reel — **no gate issue** (confirmed: no
  `metadata.kind`/`approvals` fields were ever set, so `is_fellows()` correctly evaluates `False` and
  the voice-approval gate never applies). All 8 narrated beats generated cleanly: B01 22.68s, B02
  28.368s, B03 24.936s, B04 18.864s, B05 40.896s, B06 30.624s, B07 9.192s, B08 1.512s. Generated
  B00's silent track by hand (`ffmpeg -f lavfi -i anullsrc=r=44100:cl=stereo -t 4.05 ...`), measured
  4.101224s (mp3 frame-boundary rounding, same as every prior sibling reel). Hand-patched
  `beat_sheet.json`'s B00 entry (`actual_duration_s`/`audio_file`) and added `render_duration_s`
  (24fps frame-ceil of each measured duration) for every beat, matching the toolkit's own convention
  — `generate_audio_kokoro.py` does not write `render_duration_s` itself.
- Authored `scenes.py` (landscape, all 9 beats) with timing tuned against these measured durations,
  following the `T()`/`fit()`/`panel()`/`box_around()` house idioms copied verbatim from the K1 reel.
  Ran `./art scenes "two independently-written keyword lists for the same concept, broader vs
  narrower word-list comparison, before/after code diff with function signature change, live-DB
  re-derivation partition table summing to a total, two honest-limit cards"` first (GATE L) — no
  genuine hit for this fellow's house convention of self-contained Manim scenes; confirmed miss, not
  a license to slate.
- First `./art run` attempt failed GATE F: had not yet written `FACTCHECK.md`/`SHOTLIST.md`/
  `PROMPTS.md` at that point in the session (they were written moments later, above) — re-ran after
  completing the paperwork set; no further GATE F issue.
- **Landscape `./art run` — all 9 beats rendered, GATE A/B clean, but `./art` itself REFUSED the
  review-slate assembly:** `Output duration 181.167s does not match timeline 181.333s` (0.166s over
  the 0.15s tolerance). Investigated rather than retried blindly: `ffprobe`'d every `clips/B0N.mp4`
  against its target `render_duration_s` and found exactly 4 beats (B02, B04, B06, B08) one full
  frame (0.0417s) SHORT of target, summing to the 0.166s gap. Root-caused by reading `compile.py`'s
  `_compile_clip()`: every beat goes through its small-delta `setpts` retime path (`LADDER_RETIME =
  0.05`, and all 9 beats' raw-vs-target deltas are well under 5%), but retiming via a SLOW-DOWN ratio
  (>1, i.e. raw Manim render shorter than target) reproducibly drops the boundary frame on re-encode,
  while a speed-UP ratio (<1, raw longer than target) does not — confirmed by checking every beat's
  raw `manim/B0N.mp4` duration against its target: all 4 failing beats had raw < target (needing
  slow-down), all 5 passing beats had raw >= target (needing speed-up or no change). Fixed by adding
  a +0.2s buffer to each of these 4 scenes' final `self.wait()` in BOTH `scenes.py` and
  `vertical/scenes.py` (proactively, before ever rendering the vertical aspect) so their raw render
  comfortably exceeds the target and always takes the proven-safe speed-up/trim path — documented
  inline in each affected scene, not just here. Deleted and re-rendered `manim/`/`clips/` for B02/B04/
  B06/B08 only; `./art run` then completed cleanly (`181.3s` review slate written, no REFUSED).
- **Landscape GATE V on the review slate — expected false positive, not trusted at face value:**
  `frames=18 BLOCKER=18 MAJOR=0`, every sampled frame flagged identically (`edge-bleed`) — the same
  documented burn-in-overlay false-positive signature this fellow's sibling reels (H1 through K1) all
  hit on the review slate (the compiled review cut burns a running timecode via `drawtext`, which the
  frame-level checker mis-reads as content bleeding past the safe edge on every single frame
  identically — a known, documented artifact of the review-slate path only, never present on a true
  master).
- **Built the true master test candidate by hand first** (`ffmpeg -f concat -safe 0 -i
  clips/concat.txt -i clips/_work/master.wav -map 0:v -map 1:a -c:v libx264 -preset slow -crf 16
  -pix_fmt yuv420p -c:a aac -shortest -t 181.333 deliverables/landscape/test_candidate.mp4`, then ran
  `final_frame_check.py` against it directly) specifically to get a fast, disposable iteration loop
  before trusting `compile.py`'s own candidate path, since `compile.py`'s `TemporaryDirectory`
  deletes a failed candidate on exit and a first attempt through `compile.py` itself (see below) had
  already failed once with an unhelpfully blank error.
- **Landscape GATE V on the TRUE master test candidate, first pass — one real defect, not a false
  positive:** `BLOCKER=0, MAJOR=2`, both on `B02_TwoListsOneFlag`: `underfill` at 47% (below the 55%
  floor). Fixed by substantially enlarging fonts/panel sizes/buffs (title 32→38, list headings
  20→26, mini-panel counts 34→50pt, panel width 2.3→3.1, column gap 1.0→1.4, zinger 32→40, height cap
  6.7→7.0). Re-rendered B02 only.
- **Landscape GATE V on the TRUE master test candidate, second pass — a real overcorrection, not a
  false positive:** `BLOCKER=2, MAJOR=0`, both on `B02_TwoListsOneFlag` again: `edge-bleed` — the
  enlarged columns group, fit to a 12.8-wide target (right at this file's safe-width ceiling), bled
  past the right edge once panel stroke width was accounted for. Root-caused as a genuine
  "fit-to-exactly-the-boundary" risk, not a random flake: fixed by pulling every width/fit target
  back with real margin (mini-panel width 3.1→2.7, column gap 1.4→0.8, columns fit 12.8→12.0,
  title/zinger fit 12.6→12.2) rather than just nudging one number. Re-rendered B02 only a second
  time.
- **Landscape GATE V on the TRUE master test candidate, third pass: `BLOCKER=0, MAJOR=0`** — clean.
  Confirmed via `ffprobe`: 3840x2160, 24fps, 181.333s.
- **One unresolved, non-reproducing hiccup, investigated rather than ignored:** the FIRST attempt to
  build the real master via `compile.py` (before the B02 width/height fixes above) failed with
  `[art] REFUSED: [art] command failed` and a blank stderr body — not the usual "N blocking defects"
  message `final_frame_check.py` prints on a normal QC failure. Manually re-ran the exact same
  `final_frame_check.py` invocation directly (not through `compile.py`) against a by-hand-built
  candidate immediately afterward and it completed normally both times (clean, then correctly
  reporting the real B02 underfill) — never reproduced the blank-stderr failure again across several
  further `compile.py` runs. Most likely a transient resource-contention hiccup (another, unrelated
  reel's heavy concurrent `ffmpeg`/Manim render was also running on this machine at the time — `ps`
  showed a separate `2027-01-01-shotgun-surgery` job consuming 100%+ CPU); not chased further since
  it did not recur and every subsequent `compile.py` run completed normally with a real, legible
  result.
- **Real final master built via the toolkit's own `compile.py` master path (not purely by hand), so
  the `.verified.json` sidecar is genuinely auto-generated:** `python3 runtime/scripts/compile.py
  <reel> --height 2160 --fps 24 --out deliverables/landscape` — completed cleanly, exit 0, wrote
  `2027-01-01-the-score-that-didnt-get-the-memo.mp4` plus a real
  `2027-01-01-the-score-that-didnt-get-the-memo.verified.json` sidecar (`status: "ready"`, real
  SHA-256, real per-source `input_sha256` for every clip/mp3, real UTC timestamp). Independently
  re-ran `final_frame_check.py` against this exact file (not just trusting the embedded build check):
  `frames=18 BLOCKER=0 MAJOR=0` — clean. Renamed both files to the submission-spec name
  (`ScoreMemo_SaiPranaviJ.mp4`, a `mv`, not a re-encode) and patched only the sidecar's `output` path
  field; re-ran `final_frame_check.py` against the renamed file to confirm the result survives the
  rename: still `frames=18 BLOCKER=0 MAJOR=0`, and `shasum -a 256` confirmed the file's hash is
  unchanged by the rename and matches the sidecar's `sha256` field exactly.
- **Vertical scenes authored proactively, applying the landscape lessons before ever rendering this
  aspect:** the same +0.2s render-safety buffer on B02/B04/B06/B08's final waits (same frame-boundary
  risk, same parent audio), plus the CRITICAL PORTRAIT FIX (`config.frame_width`/`frame_height`
  patch) at the top of the file before any coordinate math.
- **`./art vertical`:** scaffolded `vertical/beat_sheet.json` (`metadata.kind: "vertical"`, the
  harmless toolkit-set field, not `"fellows"`), reusing the hand-authored `vertical/scenes.py` and
  the parent's audio byte-for-byte (confirmed via `shasum -a 256` on every `mp3/beat-B0N.mp3` vs.
  `vertical/mp3/beat-B0N.mp3` — all 8 narrated beats match exactly). The printed "ONDA CHECK BLOCKED"
  warning (exit code 0 here) confirmed harmless by checking the actual written beat sheet (every beat
  still `GRAPHIC` with the correct `manim.scene`), same as this fellow's prior episodes document.
- **Ran `./art run .../vertical --height 3840` directly at the correct final-master resolution**
  (avoiding this fellow's prior documented review-only-`--height 1920`-first mistake proactively).
- **Vertical GATE B caught two real layout defects before any master was ever built — not found by
  GATE V later, found earlier and cheaper:**
  - `B03_TwoSourcesOfTruth`: `outside safe area` on both the title (`y` up to 3.5, safe bound ±3.4)
    and the zinger (`y` down to -3.5) — the scene's height cap (7.0) exceeded the real portrait
    title-safe budget (6.8 total). Fixed by lowering the cap to 6.6.
  - `B04_OneSourceOfTruth`: a real **error**, not just a warning — the footnote was fully off-frame
    (`y` down to -4.15, past the ±4.0 hard edge entirely). Root cause: this beat (3 diff pairs, more
    content than the K1 sibling's 1-pair template it was adapted from) kept the sibling's
    `title.to_edge(UP)` + independently-height-capped diff block pattern, and a generous 6.1 cap on
    the diff block alone left no room below it for the footnote once the fixed top anchor was
    accounted for. Fixed by restructuring to this file's own safer, more common pattern: title +
    diff_group + footnote assembled into ONE VGroup, height-capped as a whole at 6.6, then centered —
    not a fixed top anchor plus an independently-capped middle element.
  - Both fixed before any clip was compiled or any master attempted — GATE B is explicitly a
    pre-render check for exactly this reason.
- **Vertical GATE V on the review slate:** the same documented burn-in false positive (`frames=18
  BLOCKER=18 MAJOR=0`).
- **Vertical GATE V on the TRUE master test candidate: `BLOCKER=0, MAJOR=0` on the first pass** — no
  further defects found (the B02 landscape lesson was applied proactively to the shared-audio
  vertical beat from the start, and the B03/B04 layout fixes above were caught by GATE B before this
  point, so GATE V itself had nothing left to find). Confirmed via `ffprobe`: 2160x3840, 24fps,
  181.333s.
- **Real final vertical master via `compile.py`:** `--height 3840 --fps 24 --out deliverables/
  vertical` — completed cleanly on the first attempt, exit 0, wrote a real
  `2027-01-01-the-score-that-didnt-get-the-memo-vertical.verified.json` (`status: "ready"`, real
  SHA-256, real per-source `input_sha256`). Independently re-ran `final_frame_check.py` against this
  exact file: `frames=18 BLOCKER=0 MAJOR=0` — clean. Renamed both files to
  `ScoreMemo_SaiPranaviJ.mp4`/`.verified.json` (same `mv`-then-patch-the-`output`-field approach);
  `shasum -a 256` confirmed the hash survives the rename and matches the sidecar.
- **Personal frame-by-frame re-verification (not just trusting the build report):** reviewed both
  real contact sheets (`_qc/contact_sheet.png`, `vertical/_qc/contact_sheet.png`) from the FINAL true
  masters, plus directly `ffmpeg`-extracted B08 frames from both final deliverables (not fully
  visible in either contact sheet's displayed grid). All 9 beats legible in both aspects: the
  required intro line, both keyword-list panels with the missing-word counts flagged, the real
  broader/narrower code comparison, the real diff, the real 411/3/408/9/0 re-derivation table with
  the "pushed to the fork remote, no caveat" line, both honest-limit cards at full weight, and the
  takeaway/brand cards. No text-rendering artifacts, no clipping, no overlap, no gold-as-text; "Sai
  Pranavi J." and "@HumanitariansAI" confirmed correct everywhere they appear, both aspects.
- Confirmed again at the end of this build: `git -C /Users/pranavijs/mycroft status --short` shows
  only the same two pre-existing, unrelated `package-lock.json` diffs present throughout this
  session — nothing in `scripts/regulatory-intel`, no new commits, no `git add`/`commit`/`push` run
  by this session at any point today. `d80ad57` remains exactly as confirmed pushed to the fork
  remote earlier.
- Wrote/updated all paperwork (`BEAT-SHEET.md`, `BUILD-LOG.md`, `FACTCHECK.md`, `SHOTLIST.md`,
  `PROMPTS.md`, this file, `README.md`) to reflect the completed build.
