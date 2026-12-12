# Frictional log — The Alert That Trusted the Wrong Score

Contemporaneous build-time log. Written as things happen, not reconstructed afterward.

## 2026-12-02

- **Start.** Reading `H1-VERIFICATION.md` in full. This is the alert *filter* reading the wrong
  field entirely — a different component (`workflow.dev.json`'s `High Priority Filter` n8n IF
  node) from D1/F1/G1's fixes (dashboard SQL queries, a Python singleton). Framing this reel around
  "trusted the wrong score" to keep it visually/tonally distinct from, and explicitly NOT conflated
  with, D1 ("disagreed with its own alerts") and F1 ("forgot what day it was") — same family of bug
  (a gate/display using the wrong or stale signal) but a different root cause each time, stated
  explicitly in `BEAT-SHEET.md`'s premise.
- Read the real, current `scripts/regulatory-intel/workflow.dev.json` directly — confirmed the
  already-committed fix (commit `ea887d4`, `feature/regulatory-intelligence-hardening`) is in
  place: the `High Priority Filter` node's condition is the `string`/`regex` form on
  `impact_level`, not the old `number` form on `urgency_score`. Confirmed the node's single
  downstream connection is still `Generate Email`.
- Went looking for the actual `determineImpactLevel()`/`calculateBasicUrgency()` source beyond
  `H1-VERIFICATION.md`'s own prose description of the two keyword lists — found it in the scorer
  node's `jsCode` field in the same `workflow.dev.json` (`grep -n "determineImpactLevel"`). This is
  real, verbatim, quotable source: a 6-word `fraud` category feeding `determineImpactLevel()`'s
  `isFraud` check, vs. a narrower 2-word literal-substring check (`'fraud'`/`'manipulation'`) inside
  `calculateBasicUrgency()`'s score bump. Used this directly in B03 instead of only paraphrasing
  `H1-VERIFICATION.md`'s prose.
- Confirmed read-only: `git -C /Users/pranavijs/mycroft status --short` shows only the same two
  pre-existing, unrelated `package-lock.json` diffs (`Goal_Setting_System`,
  `Insider_Trading_System`) this fellow's prior reels also found untouched — nothing in
  `scripts/regulatory-intel`. `git log --oneline -5` on `feature/regulatory-intelligence-hardening`
  confirms `ea887d4` ("H1: gate alert emails on impact_level, not urgency_score") sits directly on
  top of `ae470ff` (G1). This video build will not run any git command in the mycroft repo beyond
  read-only `log`/`diff`/`status`/`show`, and will NOT run `git push` anywhere, per the hard
  constraint for this build (the fix stays committed locally, not yet pushed to the fork remote).
- Confirmed `git diff ae470ff ea887d4 -- scripts/regulatory-intel/workflow.dev.json` touches exactly
  8 lines, all inside the `High Priority Filter` node's `parameters.conditions` — the scorer node's
  `jsCode` (keyword lists, `determineImpactLevel`, `calculateBasicUrgency`) is byte-identical before
  and after H1. This directly supports B06's "scoring itself untouched" honest limit — not asserted
  from the write-up alone, verified against the real diff this session.
- **Live-DB re-verification (not just citing `H1-VERIFICATION.md`'s numbers):** confirmed
  `psql`/`pg_isready` can reach `localhost:5431`, then ran the exact gate-comparison query against
  the real `regulatory_feeds` table (411 rows, user `pranavijs`, no password needed — local trust
  auth). First attempt included an `AND llm_downgrade = false` clause copied from
  `H1-VERIFICATION.md`'s prose description of the gate — failed with `column "llm_downgrade" does
  not exist`. Checked `\d regulatory_feeds`: confirmed `llm_downgrade` is NOT a persisted column on
  this table — it must be computed upstream at runtime by an LLM-scoring node in the live n8n
  workflow, not stored in the DB this video's own query can see. Re-ran WITHOUT the `llm_downgrade`
  clause (since it's ANDed identically into both the old and new gate anyway, so it cancels out of
  the delta regardless): old gate 119, new gate 131, 12 newly included, 0 newly excluded — an exact
  match to `H1-VERIFICATION.md`'s reported numbers, including the same 12 row ids (112, 338, 347,
  483, 555, 1008 at High; 115, 153, 322, 326, 356, 364 at Critical). Captured the full query session
  verbatim in `verification/h1_gate_comparison_output.txt`, including a note explaining the
  `llm_downgrade` omission honestly rather than silently dropping it from the write-up.

- Generated Kokoro `af_bella` audio for B01-B08 via `generate_audio_kokoro.py` — measured durations:
  B01 22.06s, B02 26.95s, B03 28.44s, B04 26.02s, B05 29.93s, B06 28.34s, B07 12.58s, B08 1.51s.
  B00 is a real silent mp3 (`ffmpeg anullsrc`, requested 4.05s, measured 4.101224s — mp3
  frame-boundary rounding, same as this fellow's sibling reels documented) with
  `audio_policy: "silence"` set explicitly per `build_safety.py`'s silent-required-audio gate.
  `generate_audio_kokoro.py` skips silent beats entirely (prints "B00 SKIPPED") and does not write
  `actual_duration_s`/`audio_file` back for them — set those two fields on B00 by hand afterward,
  matching this fellow's sibling reels' own documented build pattern. Total measured audio
  ~179.93s.

- **Landscape GATE A:** all 9 scenes checked individually via `static_scene_check.py --class
  <Name>` — clean, 0 warn/error for every scene on the first pass.

- **Landscape `./art run`:** GATE L (beat-mix lint) ran, GATE W (independent WCAG/margin/overlap
  pre-flight) clean on all 9 beats, GATE B (`manim_layout_audit.py --png`, strict) clean on ALL 9
  beats on the FIRST render pass — no layout warnings this build. Review slate compiled
  (`2026-12-02-the-alert-that-trusted-the-wrong-score-slate.mp4`, 180.1s).

- **Landscape GATE V on the review slate — expected false positive, not trusted at face value:**
  `[gate-v] frames=18 BLOCKER=18 MAJOR=0` — the same documented burn-in-timestamp-overlay
  false-positive signature this fellow's sibling reels (D1/F1/G1) all hit. Built the true final
  master manually (`ffmpeg -f concat -safe 0 -i clips/concat.txt -i clips/_work/master.wav -map 0:v
  -map 1:a -c:v libx264 -preset slow -crf 16 -pix_fmt yuv420p -c:a aac -shortest
  deliverables/landscape/AlertSeverityGate_SaiPranaviJ.mp4`) and ran `final_frame_check.py . --mp4
  deliverables/landscape/AlertSeverityGate_SaiPranaviJ.mp4 --lenient` from inside the reel folder,
  per the documented workaround.

- **Landscape GATE V on the TRUE master — one real defect found and fixed:** first pass:
  `BLOCKER=0, MAJOR=4` — **not** a false positive this time. `_qc/REPORT.md` named two real
  `underfill` findings: `B02_WrongFieldHook` at 48% safe-area coverage and
  `B03_KeywordMismatch` at 52%, both below the 55% canvas-fill floor. Root cause: both scenes used
  comparatively small fonts/padding/buffs relative to the safe area, and `B03` additionally
  top-anchored its title via `to_edge(UP)` instead of centering the whole block (the same
  under-fill pattern this fellow's sibling reels' own BUILD-LOG.md entries warn against). Fixed by
  enlarging fonts (+2-4pt across both scenes), widening panel padding (+0.3-0.4 per panel),
  increasing inter-element buffs (title/flow/zinger spacing in B02 from 0.8 to 1.15; B03's whole
  block reflowed into one centered VGroup with a 6.6 height cap, same convention as every other
  beat in this file), and lengthening B02's connector arrows. Re-checked widths against the known
  12.6-unit safe width before enlarging (kept `fit()` caps at 12.4, not pushed past the safe
  boundary) to avoid trading an underfill MAJOR for an edge-bleed BLOCKER. Re-ran
  `static_scene_check.py` on both: clean. Deleted the stale `manim/{B02,B03}.mp4`/
  `clips/{B02,B03}.mp4` and re-ran `./art run` — GATE A/B clean on the re-render (16 snapshots clean
  for B03 alone; B02 clean too), B00/B01/B04-B08 correctly skipped as already filled.

- **Landscape GATE V on the TRUE master, second pass: `BLOCKER=0, MAJOR=0`** — clean. Confirmed via
  `ffprobe`: 3840x2160, 24fps, 180.041667s. SHA-256
  `b9c5e0aca0f3d3482b0b22af2cb7ae22f700c317f10d32aedff24e14eb00ccd8`. Personally reviewed the real
  contact sheet (`_qc/contact_sheet.png`) frame by frame before moving on: B02's gate/flow diagram,
  B03's keyword-list panels (6-word fraud list with the 4 extra words boxed), B04's real diff, B05's
  live-DB comparison table, B06's two honest-limit cards — all legible, correctly filled, no
  clipping, no gold-as-text, "Sai Pranavi J." and "@HumanitariansAI" correct everywhere they appear.

- **Vertical `config.frame_width` patch — verified, not just copied as a comment:** before trusting
  this file's portrait math, confirmed `config.frame_width`/`config.frame_height` are actually
  patched to portrait values at runtime (the `if config.pixel_height > config.pixel_width:` block
  near the top of `vertical/scenes.py`, executed at import time) — the single most recurring
  toolkit bug across prior weeks' builds per the house known-bugs list. GATE A/W clean on all 9
  vertical scenes.

- **`./art vertical` — the usual ONDA CHECK warning, confirmed harmless, not re-discovered as a
  real blocker:** the command prints "ONDA CHECK BLOCKED ... needs native portrait scene916" for
  every one of the 9 beats, exit code 2. Checked the actual written `vertical/beat_sheet.json`
  before trusting that message — every beat is still `shot.type: GRAPHIC` with the correct
  `manim.scene` name, exactly as this fellow's F1/G1 reels already documented this generic
  `shorts.py` message as harmless for Manim-lane beats.

- **Vertical `./art run --height 3840`:** GATE A/W clean, GATE B clean on all 9 beats on the FIRST
  render pass. Review slate compiled (180.1s). Review-slate GATE V: same documented false positive
  (`frames=18 BLOCKER=18 MAJOR=0`). Not trusted; built the true vertical master the same manual way
  (`ffmpeg -f concat` against `vertical/clips/concat.txt` + `vertical/clips/_work/master.wav`) and
  ran the standalone lenient check from inside `vertical/`.

- **Vertical GATE V on the TRUE master — two more real defects found and fixed:** first pass:
  `BLOCKER=0, MAJOR=4`. `_qc/REPORT.md` named `B07_Statement` at 39% safe-area fill and
  `B08_BrandOutro` at 45%, both well under the 55% floor — both are short-text cards on a narrow
  (3.9-unit-wide) portrait canvas, and the original font sizes/buffs were too conservative for that
  canvas. Fixed by enlarging fonts roughly 30-40% and widening inter-element buffs in both scenes
  (kept within the `fit()` width cap so nothing crossed into edge-bleed). Re-ran
  `static_scene_check.py` on both: clean. Deleted the stale `vertical/manim/{B07,B08}.mp4`/
  `vertical/clips/{B07,B08}.mp4`, re-ran `./art run .../vertical --height 3840` — GATE A/B clean on
  the re-render, B00-B06 correctly skipped as already filled.

- **Vertical GATE V on the TRUE master, second pass: `BLOCKER=0, MAJOR=0`** — clean. Confirmed via
  `ffprobe`: 2160x3840, 24fps, 180.041667s — identical duration to the landscape master, confirming
  no beat was dropped by either rebuild.

- Personally re-inspected both real contact sheets (`_qc/contact_sheet.png`,
  `vertical/_qc/contact_sheet.png`) and extracted individual frames from both FINAL true masters —
  B05's live-DB comparison table (119/131/12-0, matching the real `psql` output exactly) and B08's
  sign-off card ("@HumanitariansAI" / "explained with Claude Code" / "in for Sai Pranavi J.") — from
  the landscape master, before considering this build done. No text-rendering artifacts, no
  clipping, no overlap, no gold-as-text; "Sai Pranavi J." and "@HumanitariansAI" confirmed correct
  everywhere they appear, both aspects.

- Confirmed `/Users/pranavijs/mycroft` was not modified at any point this session: `git -C
  /Users/pranavijs/mycroft status --short` at the end of this build shows only the same two
  pre-existing, unrelated `package-lock.json` diffs (`Goal_Setting_System`,
  `Insider_Trading_System`) present at the start — nothing in `scripts/regulatory-intel`, no new
  commits, no `git add`/`commit`/`push` run by this session. `ea887d4` remains committed locally
  only, not pushed to the fork remote. Nothing inside
  `/Users/pranavijs/humanitarians-youtube/brutalist` was modified either.
