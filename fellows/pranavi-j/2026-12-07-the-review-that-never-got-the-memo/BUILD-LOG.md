# BUILD-LOG — The Review That Never Got the Memo

## 2026-12-07 — Research and verification

**Gate P:** Beat sheet approved 2026-12-07 (self-approved — this video's own planning pass stands
in for the fellow's review, same one-person-pipeline convention as every prior episode in this
series). **FACTCHECK:** resolved same day — all claims traced to the real, current
`scripts/regulatory-intel/workflow.dev.json` (read-only, not modified this session — the fix is
already committed and pushed as `57f260c` on `feature/regulatory-intelligence-hardening`),
`scripts/regulatory-intel/I1-VERIFICATION.md`, and this session's own independently re-run live
`psql` query against the real `mycroft_intelligence` database (`localhost:5431`). See
`FACTCHECK.md` and `SOURCES.md` for the full claim-by-claim trace;
`verification/i1_gate_comparison_output.txt` for the captured real query output (old re-score gate
119, new re-score gate 131, exact parity with the 131 alerting rows, 12 newly covered / 0
regressions — an exact match to `I1-VERIFICATION.md`'s own reported numbers and row ids). See
`FRICTIONAL.md` for the real, dated build-time notes, including the push-status check against the
real fork remote (this week, unlike H1's video, there is no "not yet pushed" caveat to carry).

Confirmed via `git -C /Users/pranavijs/mycroft status --short` before and after this project's
research/verification work: identical pre-existing, unrelated diffs both times (two unrelated
`package-lock.json` files, from other, unrelated Project 29 components) — no changes to
`scripts/regulatory-intel/workflow.dev.json` or any other file. This session made no changes to the
`mycroft` repo and ran no `git add`/`commit`/`push` there (the `57f260c` push was already done by
the main engineering session before this video build started). `git log --oneline -3` on
`feature/regulatory-intelligence-hardening` confirms commit `57f260c` ("I1: match Layer 2 LLM
re-score gate to H1's new alert gate") sits directly on top of H1's `ea887d4`. `git diff ea887d4
57f260c` confirms the commit touches exactly the `Layer 2 - LLM Re-Score` node's `jsCode` `if`
condition and nothing else. `git fetch fork feature/regulatory-intelligence-hardening` + `git log
fork/feature/regulatory-intelligence-hardening --oneline -3` confirm `57f260c` is already the tip
of the fork remote branch; `git diff fork/... feature/regulatory-intelligence-hardening --stat`
returned empty (local and remote identical).

## 2026-12-07 — Full build (both aspects)

**Audio:** Kokoro `af_bella`, all 9 beats. B01-B08 generated via `generate_audio_kokoro.py`
(measured durations: B01 23.540s, B02 25.300s, B03 30.700s, B04 19.300s, B05 22.270s, B06 28.630s,
B07 11.950s, B08 1.510s). B00 is a real silent mp3 (`ffmpeg anullsrc`, requested 4.05s, measured
4.101224s — mp3 frame-boundary rounding, same as this fellow's sibling reels) with
`audio_policy: "silence"` set explicitly per `build_safety.py`'s silent-required-audio gate. Total
measured runtime ~167.3s audio — shorter than this series' typical ~180s, since B04/B05's narration
needed fewer words this time (the shared mechanism was already established by B02/B03).

**`scenes.py` (landscape):** authored with the `T()` safe-text helper (Pango/Cairo
small-font-size-artifact workaround), palette/helpers copied verbatim from this fellow's direct
template (H1, `2026-12-02-the-alert-that-trusted-the-wrong-score`) for visual consistency. B02
shows the two real sibling nodes side by side (`High Priority Filter`, labeled updated/sage;
`Layer 2 - LLM Re-Score`, labeled unchanged/crimson, with its stale condition flagged). B03 shows
the real `Layer 2 - LLM Re-Score` jsCode condition and its two branches, tracing the 12 H1-unlocked
items into the unconditional "not reviewed" branch. B04 shows the real diff (old `urgency_score >
6` condition removed, new `impact_level` condition added, Ollama call/fail-open handling/output
fields shown unchanged). B05 shows the real before/after numbers from this session's own live
`psql` query, including the "exact parity with the 131 alerting rows" row. B06 shows both honest
limits as separate full-weight cards (everything else in the node/pipeline untouched; no claim of
an observed production incident).

**GATE F (paperwork-set check):** the first `./art run` attempt correctly blocked with "no
FACTCHECK.md — the paperwork set (FACTCHECK.md claims · SHOTLIST.md typed work order · PROMPTS.md
beat-prefixed prompts) is written BEFORE rendering" — wrote `FACTCHECK.md`/`SOURCES.md`/
`SHOTLIST.md`/`PROMPTS.md` first, then re-ran.

**GATE A (pre-flight):** all 9 landscape scenes individually checked via `static_scene_check.py
--class <Name>` — clean, 0 warn/error for every scene on the first pass.

**GATE B / GATE W / GATE V (landscape):**
- `./art run` pass: GATE L (beat-mix lint) ran, GATE W (independent WCAG/margin/overlap pre-flight)
  clean on all 9 beats, GATE B (`manim_layout_audit.py --png`, strict) clean on all 9 beats on the
  first render pass. Review-slate compiled
  (`2026-12-07-the-review-that-never-got-the-memo-slate.mp4`, 167.5s). Review-slate GATE V:
  reported the documented burn-in-timestamp-overlay false positive (`frames=18 BLOCKER=18 MAJOR=0`,
  every sampled frame flagged `edge-bleed`) — not trusted at face value (this is the same signature
  this fellow's sibling D1/F1/G1/H1 reels all documented). `build-state.json` shows
  `"status": "failed"` from this review-pipeline rejection — expected and harmless, superseded by
  the manual true-master build below, same as every prior reel in this series.
- Built the true final master manually (`ffmpeg -f concat -safe 0 -i clips/concat.txt -i
  clips/_work/master.wav -map 0:v -map 1:a -c:v libx264 -preset slow -crf 16 -pix_fmt yuv420p -c:a
  aac -shortest deliverables/landscape/ReviewGateDrift_SaiPranaviJ.mp4`) and ran
  `final_frame_check.py . --mp4 deliverables/landscape/ReviewGateDrift_SaiPranaviJ.mp4 --lenient`
  from inside the reel folder.
- **True-master GATE V, first pass: `BLOCKER=0, MAJOR=6`** — three REAL defects (2 sample frames
  each), not a false positive: `B02_SiblingNodesHook` at 53% safe-area fill, `B03_StructuralGap` at
  48%, and `B05_LiveGateComparison` at exactly 55% (still flagged at the floor) — all at or below
  the 55% canvas-fill floor. Fixed by enlarging fonts (+3-6pt across titles/body/code text in all
  three scenes), widening panel padding (+0.2-0.3 per panel), and increasing inter-element buffs,
  kept within the established safe-width caps to avoid trading an underfill MAJOR for an
  edge-bleed BLOCKER. Re-ran `static_scene_check.py`: clean on all three. Deleted the stale
  `manim/{B02,B03,B05}.mp4`/`clips/{B02,B03,B05}.mp4`, re-ran `./art run` — GATE A/B clean on the
  re-render (B00/B01/B04/B06-B08 correctly skipped as already filled).
- **True-master GATE V, second pass: `BLOCKER=0, MAJOR=0`** — clean. Confirmed via `ffprobe`:
  **3840x2160, 24fps, 167.458333s.**

**`vertical/scenes.py`:** genuine hand-authored portrait redesign for all 9 beats (rendered at true
2160x3840 internally), same `T()` helper plus the portrait `config.frame_width` patch — **verified
actually applied at runtime, not just described in the docstring**, per the house known-bugs list.
B02's two-node side-by-side row, B03's condition/branches row, and B06's 2-card row each became
stacked columns.

**`./art vertical`:** scaffolded `vertical/beat_sheet.json`, correctly reusing the hand-authored
`vertical/scenes.py` and the parent's audio (byte-for-byte, via `vertical/mp3/`). The command's own
printed "ONDA CHECK BLOCKED"/"needs native portrait scene916" warnings (exit code 2) are the same
generic message `shorts.py` prints for every beat regardless of lane that this fellow's prior reels
already documented as harmless — confirmed by checking the actual written `vertical/beat_sheet.json`
(every beat still `shot.type: GRAPHIC` with the correct `manim.scene`) before treating it as a real
blocker.

**GATE A/W (vertical):** all 9 vertical scenes clean on `static_scene_check.py`, same as landscape.

**GATE B (vertical):** clean on all 9 beats on the first `./art run .../vertical --height 3840`
pass — no layout warnings.

**GATE V (vertical):** review-slate reported the same documented burn-in false positive
(`frames=18 BLOCKER=18 MAJOR=0`). Built the true vertical master the same manual way; first pass on
the true master: **`BLOCKER=0, MAJOR=6`** — three more REAL underfill defects, this time in the
hand-authored portrait redesigns of `B02_SiblingNodesHook` (55%, flagged right at the floor),
`B04_TheGateDiff` (52%), and `B05_LiveGateComparison` (48%) — all at or below the 55% floor. Fixed
by enlarging fonts (~20-30%) and inter-element buffs in all three portrait scenes. Re-ran
`static_scene_check.py`: clean. Deleted the stale `vertical/manim/{B02,B04,B05}.mp4`/
`vertical/clips/{B02,B04,B05}.mp4`, re-ran `./art run .../vertical --height 3840` — GATE A/B clean,
other beats correctly skipped. Rebuilt the true vertical master; **GATE V second pass:
`BLOCKER=2, MAJOR=0`** — a genuine new defect, not a regression of the first: `B04_TheGateDiff`'s
larger fonts from the underfill fix pushed its diff panel past the portrait safe width
(`edge-bleed` on both sampled frames). Root cause: the scene's `if block.height > 6.7:
scale_to_fit_height(...)` guard only caps *height*, so the widest single element (the diff panel)
could still exceed the portrait frame's safe width after its own fonts grew, with nothing to catch
it. Fixed by adding an explicit `fit(diff_group, MAX_W)` width-safety call on the diff panel (not
previously present in this one scene, unlike every other beat's panels which happened to stay
inside budget already). Re-ran `static_scene_check.py` on `B04`: clean. Deleted the stale
`vertical/manim/B04.mp4`/`vertical/clips/B04.mp4`, re-ran `./art run .../vertical --height 3840` —
GATE A/B clean, all other beats correctly skipped as already filled. Rebuilt the true vertical
master a third time; **GATE V third pass: `BLOCKER=0, MAJOR=0`** — clean. Confirmed via `ffprobe`:
**2160x3840, 24fps, 167.458333s** — identical duration to the landscape master (all 9 beats kept,
no drops, no duration cap).

**Personal frame-by-frame re-verification (not just trusting the build report):** reviewed both
real contact sheets (`_qc/contact_sheet.png`, `vertical/_qc/contact_sheet.png`) from the landscape
and vertical final true masters — B05's live-DB comparison table (confirmed the real 119/131/12-0
numbers and the "exact match" parity line render correctly) and the honest-limit/takeaway cards
render correctly in both aspects. No text-rendering artifacts, no clipping, no overlap, no
gold-as-text; "Sai Pranavi J." and "@HumanitariansAI" confirmed correct everywhere they appear,
both aspects.

**Deliverables:**
- `deliverables/landscape/ReviewGateDrift_SaiPranaviJ.mp4` (+ `.verified.json`, SHA-256
  `8ac4b26294d8b0d19c25288d2bb8b08b1ab23311cdc7a4a949f42421b1c758e8`)
- `deliverables/vertical/ReviewGateDrift_SaiPranaviJ.mp4` (+ `.verified.json`, SHA-256
  `21f8cee1aa6f01f3910ce290b98397ae9953a495b3d4873a5a4ed0f99b9cf4ca`)

## Summary — final gate results

| Aspect | Resolution | Duration | GATE V (true final master) |
|---|---|---|---|
| Landscape | 3840x2160 @ 24fps | 167.458333s | 0 BLOCKER, 0 MAJOR |
| Vertical | 2160x3840 @ 24fps | 167.458333s | 0 BLOCKER, 0 MAJOR |

No persistent/unavoidable MAJOR or BLOCKER findings remain on either true final master — both are
fully clean. Real defects found and fixed this build: landscape B02/B03/B05 underfill (GATE V, true
master, first pass); vertical B02/B04/B05 underfill (GATE V, true master, first pass) and a
subsequent vertical B04 edge-bleed caused by that same underfill fix's larger fonts (GATE V, true
master, second pass) — all confirmed genuine via the real `_qc/REPORT.md` percentage/defect
readouts, not assumed, and all fixed and re-confirmed clean on a later pass. Every review-slate
GATE V "FAILED" result (`BLOCKER=18`) on both aspects was the documented burn-in-overlay false
positive, confirmed as such by checking the true-master result separately rather than trusted at
face value.

Confirmed via `git -C /Users/pranavijs/mycroft status --short`, checked again at the end of this
build: identical to the start-of-session state — only the same two pre-existing, unrelated
`package-lock.json` diffs in other components, nothing in `scripts/regulatory-intel`, no new
commits, no `git push` run by this session (the `57f260c` push was already in place before this
build started, confirmed via `git fetch fork`). This session ran no `git add`/`commit`/`push` in
the `mycroft` repo and did not modify anything inside `/Users/pranavijs/mycroft` or
`/Users/pranavijs/humanitarians-youtube/brutalist`. This session also did not touch the sibling
STEM video's folder (`2026-12-07-duplicated-gates-two-places-one-rule`), built concurrently by a
different agent in this same repo.

`57f260c` is committed AND pushed to the fork remote — stated accurately throughout, no open item.
Publishing not authorized this session; masters stay in this folder for fellow/PM review.
