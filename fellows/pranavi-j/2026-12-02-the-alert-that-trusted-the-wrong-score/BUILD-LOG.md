# BUILD-LOG — The Alert That Trusted the Wrong Score

## 2026-12-04 — Addendum

Commit `ea887d4` pushed to the fork remote (`github.com/SaiPranaviJeedigunta/mycroft`), confirmed
via `git push fork feature/regulatory-intelligence-hardening` (`ae470ff..ea887d4`). This video's
B06 narration and body text still say "not yet pushed" — that was accurate at the 2026-12-02 build
time and was not re-recorded for this; see the README's addendum note. `RENEWAL.md` reflects the
current, post-push state.

## 2026-12-02 — Research and verification

**Gate P:** Beat sheet approved 2026-12-02 (self-approved — this video's own planning pass stands
in for the fellow's review, same one-person-pipeline convention as every prior episode in this
series). **FACTCHECK:** resolved same day — all claims traced to the real, current
`scripts/regulatory-intel/workflow.dev.json` (read-only, not modified this session — the fix is
already committed locally as `ea887d4` on `feature/regulatory-intelligence-hardening`),
`scripts/regulatory-intel/H1-VERIFICATION.md`, and this session's own independently re-run live
`psql` query against the real `mycroft_intelligence` database (`localhost:5431`). See `FACTCHECK.md`
and `SOURCES.md` for the full claim-by-claim trace; `verification/h1_gate_comparison_output.txt`
for the captured real query output (old gate 119, new gate 131, 12 newly included / 0 newly
excluded — exact match to `H1-VERIFICATION.md`'s own reported numbers and row ids). See
`FRICTIONAL.md` for the real, dated build-time snags, including a genuine schema mismatch this
session's own verification query tripped over (`llm_downgrade` is not a persisted DB column) and
how it was resolved honestly rather than silently dropped.

Confirmed via `git -C /Users/pranavijs/mycroft status --short` before and after this project's
research/verification work: identical pre-existing, unrelated diffs both times (two unrelated
`package-lock.json` files, from other, unrelated Project 29 components) — no changes to
`scripts/regulatory-intel/workflow.dev.json` or any other file. This session made no changes to the
`mycroft` repo and ran no `git add`/`commit`/`push` there. `git log --oneline -5` on
`feature/regulatory-intelligence-hardening` confirms commit `ea887d4` ("H1: gate alert emails on
impact_level, not urgency_score") sits directly on top of G1's `ae470ff`. `git diff ae470ff ea887d4`
confirms the commit touches exactly the `High Priority Filter` node's condition block (8 lines) and
nothing else.

## 2026-12-02 — Full build (both aspects)

**Audio:** Kokoro `af_bella`, all 9 beats. B01-B08 generated via `generate_audio_kokoro.py`
(measured durations: B01 22.060s, B02 26.950s, B03 28.440s, B04 26.020s, B05 29.930s, B06 28.340s,
B07 12.580s, B08 1.510s). B00 is a real silent mp3 (`ffmpeg anullsrc`, requested 4.05s, measured
4.101224s — mp3 frame-boundary rounding, same as this fellow's sibling reels) with
`audio_policy: "silence"` set explicitly per `build_safety.py`'s silent-required-audio gate. Total
measured runtime ~179.93s audio.

**`scenes.py` (landscape):** authored with the `T()` safe-text helper (Pango/Cairo
small-font-size-artifact workaround), palette/helpers copied verbatim from this fellow's direct
template (G1, `2026-11-24-the-chat-that-remembered-what-you-forgot`) for visual consistency. B02
shows the real gate/flow mechanism as a 3-stage diagram (item in -> IF node reading only
`urgency_score`, `impact_level` flagged unread -> `Generate Email`). B03 shows, verbatim, the real
`determineImpactLevel()`/`calculateBasicUrgency()`/`keywordCategories.fraud` source from the
scorer's `jsCode` — the 6-word Critical-trigger list with the 4 extra (non-score-bumping) keywords
visually boxed. B04 shows the real diff (number condition removed, string/regex condition added,
`llm_downgrade`/`combineOperation` unchanged). B05 shows the real before/after numbers from this
session's own live `psql` query. B06 shows both honest limits as separate full-weight cards,
including the explicit "committed locally, not pushed yet" status.

**GATE A (pre-flight):** all 9 landscape scenes individually checked via `static_scene_check.py
--class <Name>` — clean, 0 warn/error for every scene on the first pass.

**GATE B / GATE W / GATE V (landscape):**
- `./art run` pass: GATE L (beat-mix lint) ran, GATE W (independent WCAG/margin/overlap pre-flight)
  clean on all 9 beats, GATE B (`manim_layout_audit.py --png`, strict) clean on all 9 beats on the
  first render pass. Review-slate compiled
  (`2026-12-02-the-alert-that-trusted-the-wrong-score-slate.mp4`, 180.1s). Review-slate GATE V:
  reported the documented burn-in-timestamp-overlay false positive (`frames=18 BLOCKER=18 MAJOR=0`,
  every sampled frame flagged `edge-bleed`) — not trusted at face value (this is the same signature
  this fellow's sibling D1/F1/G1 reels all documented). `build-state.json` shows
  `"status": "failed"` from this review-pipeline rejection — expected and harmless, superseded by
  the manual true-master build below, same as every prior reel in this series.
- Built the true final master manually (`ffmpeg -f concat -safe 0 -i clips/concat.txt -i
  clips/_work/master.wav -map 0:v -map 1:a -c:v libx264 -preset slow -crf 16 -pix_fmt yuv420p -c:a
  aac -shortest deliverables/landscape/AlertSeverityGate_SaiPranaviJ.mp4`) and ran
  `final_frame_check.py . --mp4 deliverables/landscape/AlertSeverityGate_SaiPranaviJ.mp4 --lenient`
  from inside the reel folder.
- **True-master GATE V, first pass: `BLOCKER=0, MAJOR=4`** — two REAL defects, not a false positive:
  `B02_WrongFieldHook` at 48% safe-area fill and `B03_KeywordMismatch` at 52%, both below the 55%
  canvas-fill floor. Fixed by enlarging fonts/panel padding/inter-element buffs in both scenes
  (kept `fit()` width caps at 12.4, inside the 12.6-unit safe width, to avoid trading underfill for
  edge-bleed) and restructuring `B03` from a top-anchored title into one centered, height-capped
  VGroup matching every other beat's convention. Re-ran `static_scene_check.py`: clean. Deleted the
  stale `manim/{B02,B03}.mp4`/`clips/{B02,B03}.mp4`, re-ran `./art run` — GATE A/B clean on the
  re-render (B00/B01/B04-B08 correctly skipped as already filled).
- **True-master GATE V, second pass: `BLOCKER=0, MAJOR=0`** — clean. Confirmed via `ffprobe`:
  **3840x2160, 24fps, 180.041667s.**

**`vertical/scenes.py`:** genuine hand-authored portrait redesign for all 9 beats (rendered at true
2160x3840 internally), same `T()` helper plus the portrait `config.frame_width` patch — **verified
actually applied at runtime, not just described in the docstring**, per the house known-bugs list.
B02's item/gate/email row, B03's keyword-list/score-bump row, and B06's 2-card row each became
stacked columns; B04's diff block was re-wrapped narrower.

**`./art vertical`:** scaffolded `vertical/beat_sheet.json`, correctly reusing the hand-authored
`vertical/scenes.py` and the parent's audio (byte-for-byte, via `vertical/mp3/`). The command's own
printed "ONDA CHECK BLOCKED"/"needs native portrait scene916" warnings (exit code 2) are the same
generic message `shorts.py` prints for every beat regardless of lane that this fellow's F1/G1 reels
already documented as harmless — confirmed by checking the actual written `vertical/beat_sheet.json`
(every beat still `shot.type: GRAPHIC` with the correct `manim.scene`) before treating it as a real
blocker.

**GATE A/W (vertical):** all 9 vertical scenes clean on `static_scene_check.py`, same as landscape.

**GATE B (vertical):** clean on all 9 beats on the first `./art run .../vertical --height 3840`
pass — no layout warnings.

**GATE V (vertical):** review-slate reported the same documented burn-in false positive
(`frames=18 BLOCKER=18 MAJOR=0`). Built the true vertical master the same manual way; first pass on
the true master: **`BLOCKER=0, MAJOR=4`** — two more REAL underfill defects, this time in the
hand-authored portrait redesigns of `B07_Statement` (39% fill) and `B08_BrandOutro` (45% fill) —
both well under the 55% floor (short, sparse text on a narrow 3.9-wide portrait canvas). Fixed by
enlarging fonts (~30-40%) and inter-element buffs in both vertical scenes. Re-ran
`static_scene_check.py`: clean. Deleted the stale `vertical/manim/{B07,B08}.mp4`/
`vertical/clips/{B07,B08}.mp4`, re-ran `./art run .../vertical --height 3840` — GATE A/B clean,
B00-B06 correctly skipped. Rebuilt the true vertical master; **GATE V second pass: `BLOCKER=0,
MAJOR=0`** — clean. Confirmed via `ffprobe`: **2160x3840, 24fps, 180.041667s** — identical duration
to the landscape master (all 9 beats kept, no drops, no duration cap).

**Personal frame-by-frame re-verification (not just trusting the build report):** reviewed both
real contact sheets (`_qc/contact_sheet.png`, `vertical/_qc/contact_sheet.png`) and extracted
individual frames from both FINAL true masters — B05's live-DB comparison table (confirmed the real
119/131/12-0 numbers and the two real example row titles render correctly) and B08's sign-off card
(confirmed "@HumanitariansAI", "explained with Claude Code", "in for Sai Pranavi J." all render
correctly) — in the landscape master; the vertical contact sheet was reviewed in full. No
text-rendering artifacts, no clipping, no overlap, no gold-as-text; "Sai Pranavi J." and
"@HumanitariansAI" confirmed correct everywhere they appear, both aspects.

**Deliverables:**
- `deliverables/landscape/AlertSeverityGate_SaiPranaviJ.mp4` (+ `.verified.json`, SHA-256
  `b9c5e0aca0f3d3482b0b22af2cb7ae22f700c317f10d32aedff24e14eb00ccd8`)
- `deliverables/vertical/AlertSeverityGate_SaiPranaviJ.mp4` (+ `.verified.json`, SHA-256
  `bb3ca784faeec1fb286b6809cdf7043b58a8dc1b59aa654900b8b74a88802cdc`)

## Summary — final gate results

| Aspect | Resolution | Duration | GATE V (true final master) |
|---|---|---|---|
| Landscape | 3840x2160 @ 24fps | 180.041667s | 0 BLOCKER, 0 MAJOR |
| Vertical | 2160x3840 @ 24fps | 180.041667s | 0 BLOCKER, 0 MAJOR |

No persistent/unavoidable MAJOR findings remain on either true final master — both are fully clean.
Real defects found and fixed this build: landscape B02/B03 underfill (GATE V, true master, first
pass) and vertical B07/B08 underfill (GATE V, true master, first pass) — both confirmed genuine via
the real `_qc/REPORT.md` percentage readouts, not assumed, and both fixed and re-confirmed clean on
the second pass. Both review-slate GATE V "FAILED" results (`BLOCKER=18`) were the documented
burn-in-overlay false positive, confirmed as such by checking the true-master result separately
rather than trusted at face value.

Confirmed via `git -C /Users/pranavijs/mycroft status --short`, checked again at the end of this
build: identical to the start-of-session state — only the same two pre-existing, unrelated
`package-lock.json` diffs in other components, nothing in `scripts/regulatory-intel`, no new
commits, no `git push`. This session ran no `git add`/`commit`/`push` in the `mycroft` repo and did
not modify anything inside `/Users/pranavijs/mycroft` or
`/Users/pranavijs/humanitarians-youtube/brutalist`.

`ea887d4` remains committed locally only — **not pushed to the fork remote**. Publishing not
authorized.
