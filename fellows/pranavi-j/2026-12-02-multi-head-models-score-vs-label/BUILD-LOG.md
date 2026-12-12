# BUILD-LOG — Multi-Head Models: When the Score and the Label Disagree

## 2026-12-02 — Research and verification demo

**Gate P:** Beat sheet approved 2026-12-02 (self-approved, standing in for the fellow's own
one-person planning pass, consistent with every prior episode in this series). **FACTCHECK:**
resolved same day — the mechanism (multi-head/multi-signal disagreement, generically stated), the
worked example (an invented, illustrative 20-item toy dataset), and the falsifiability case (the
identical dataset with the gate checking both signals) all confirmed, with the ONE quantified claim
backed by a real, reproducible local demo over the toy dataset. Confirmed distinct from fourteen
prior videos in this series, with particular care taken distinguishing from the two topically
adjacent videos: calibration (a single model's confidence vs. its own accuracy — a different
question from two signals disagreeing with each other) and Goodhart's Law / proxy metrics (a proxy
breaking down under OPTIMIZATION PRESSURE — this mechanism has no adversary or optimization pressure
at all). Both adjacent reels' `README.md` files were read directly before finalizing this
distinction.

**H1 source read (read-only reference, confirmed, nothing modified):** read
`/Users/pranavijs/mycroft/scripts/regulatory-intel/H1-VERIFICATION.md` in full before building
anything. Confirmed the exact bug shape (alert gate checked only numeric `urgency_score > 6`, never
categorical `impact_level`), the exact fix (numeric condition replaced with a string/regex condition
on `impact_level`), and the exact live-DB verification numbers (411 rows, old gate 119, new gate 131,
+12/−0). B06 reports this strictly as "a real gate, found and fixed this week" — never a live bug,
and never the subject this video itself investigates (that's the sibling work video's job).

**Real, reproducible local demo (`verification/`):** wrote
`multihead_disagreement_demo.py` — two small, independent, deterministic functions
(`urgency_score()`, a narrow-keyword numeric signal; `impact_level()`, a broader-keyword categorical
signal) over a 20-item toy dataset (14 ordinary + 6 constructed edge-case items), mirroring H1's own
root cause (a narrower keyword list gating the number, a broader one driving the category). Hit one
honest piece of friction: the first run's constructed edge cases accidentally tripped the narrow
keyword list too (via substrings inside other words), breaking the intended "misses all 6" property
— fixed by rewording two edge-case items, re-ran, all assertions passed. Real results: 70% overall
agreement (14/20), 6/6 constructed edge-case items missed by a numeric-only gate (score stuck at
baseline 5, category Critical/High), 0 newly excluded under a gate-on-both version — a strict
widening, mirroring H1's own real-world shape exactly.

## 2026-12-02 — Audio generation

Kokoro `af_bella`, all 9 spoken beats generated via `generate_audio_kokoro.py <folder> --only
B01...B09` (folder-first argument order, correct on the first attempt). B00 a real silent mp3
(`ffmpeg anullsrc`, requested 4.1s, measured via `ffprobe` at 4.152s).
`generate_audio_kokoro.py` again defaulted B00's `actual_duration_s` to its `estimated_duration_s`
fallback (4) despite `audio_policy: silence` — fixed by re-reading and patching the beat_sheet.json
in place (no duplicate key). Measured durations: B00=4.152 B01=25.8 B02=30.19 B03=40.01 B04=27.53
B05=27.38 B06=33.48 B07=27.0 B08=18.6 B09=1.51 — total 235.652s.

**`scenes.py` (landscape):** authored with exact, pre-computed `self.wait()` values for every beat
(not placeholder tokens), then independently verified via a regex script summing every
`run_time=`/`self.wait()` value per class against `actual_duration_s` — found and fixed 2 real
arithmetic mistakes (B02 short by 1.2s, B04 over by 0.2s) before any render was attempted; all 10
classes matched exactly on the second check. `T()` safe-text helper used for every on-screen string;
`PALETTE`/`fit()`/`panel()`/`box_around()`/`stat_row()`/`metric_panel()`/`code_block()` helpers
copied verbatim from the shared-state-in-singletons reel. B03 shows all 3 tests (Name the Constraint
/ Trace the Logic / Gate on Both) fully, before any example. B04/B05 share the exact same 20-item
toy dataset and the exact same two independent signals, isolating the one variable the rubric's
test #3 names — whether the gate checks one signal or both. B06 quotes `H1-VERIFICATION.md`'s real
diff verbatim (one genuine, standalone line per code block), double-checked against the live source
before finalizing.

### Real findings during this build

1. **A real timing-arithmetic bug caught by the independent checker, not by a render:** B02's
   narration-driven addition of a disambiguation-tag `self.play` left its final `self.wait()` 1.2s
   short of the measured 30.19s; B04's final wait was 0.2s over. Both caught and fixed BEFORE
   invoking Manim at all, via the same regex sum-of-plays-and-waits check the template reel
   documents.
2. **Real GATE V underfill on `B08_Statement` (landscape):** the first true landscape candidate
   REFUSED — `final_frame_check.py`, run directly against a manually-reassembled equivalent
   candidate, found 47% safe-area fill (below the 55% floor) on `B08`. Fixed with genuine added
   content mass (larger fonts, larger buffs — never a padding rectangle). Re-rendered, re-audited,
   recompiled: **0 BLOCKER, 0 MAJOR.**
3. **Real pixel-true layout audit (`manim_layout_audit.py --curve-strict`), run by hand against all
   10 landscape classes — all 10 CLEAN, 0 errors/0 warnings**, confirmed BEFORE building the final
   master.

**Landscape final:** `deliverables/landscape/MultiHeadDisagreement_SaiPranaviJ.mp4` — 3840x2160,
24fps, h264/aac, **235.875s (5661 frames, ffprobe -count_frames)**. GATE V on the true clean master
(`final_frame_check.py --lenient`, run directly against the deliverable, not a review slate): **0
BLOCKER, 0 MAJOR.**

## 2026-12-02 — Vertical build

`vertical/scenes.py` hand-authored as a true portrait re-layout of all 10 beats (MAX_W=3.4,
stat_row label-over-value stacking, frame/panel widths/heights pre-emptively capped from the start),
with every beat's timing hand-matched to `../scenes.py` beat-for-beat and independently verified via
the same regex sum-of-plays-and-waits check (all 10 classes matched the landscape file's totals
exactly before any render). Confirmed the `config.frame_width` portrait patch is present and active
by direct grep/read before relying on it — copied verbatim from the template's own vertical file,
which found and documented the underlying manim CLI bug.

Scaffolded via `./art vertical ... --no-endcard --handle "@HumanitariansAI"` (copied the 10 parent
mp3s, patched `metadata.aspect` from the scaffold's leftover `"16:9"` to `"9:16"`), then rendered
directly via `manim -qk --fps 24 -r 2160,3840 scenes.py <Class>` per beat (all 10 exit=0 on the
first attempt). Real pixel-true `manim_layout_audit.py --portrait --curve-strict` run by hand
against all 10 classes: 0 errors everywhere on the first pass, but 5 classes (B03, B04, B05, B06,
B07) carried minor non-blocking "outside safe area" WARNINGs on title/closing lines. Fixed for real
(nudged `to_edge()` buffs — see FRICTIONAL.md for the full iteration, including one case where
fixing B05's edge warning first caused a real collision ERROR with its own highlight box, resolved
by tightening the chain's earlier buffs instead of only pushing the closing line further). Re-ran
the full 10-class audit: **all 10 CLEAN, 0 errors, 0 warnings.**

### Real GATE V failure on the first true vertical candidate (not burn-in, real defects)

The first compile REFUSED against the real compiled master, not a review slate: **0 BLOCKER, 6
MAJOR** (`B02` at 47% fill, `B08` at 54% — just under the 55% floor, `B09` at 40%, two samples
each). `compile.py` deletes its own candidate on refusal, so rebuilt an equivalent candidate via the
documented manual-assembly workaround (`ffmpeg -f concat -safe 0 -i clips/concat.txt -i
clips/_work/master.wav ...`) and ran `final_frame_check.py` directly against it to see the exact
flagged frames. Fixed all three with genuine added content mass: B02's overlay (qmark, lines, rules,
disambiguation tag) enlarged and respaced; B08 matched the landscape fix's proportions; B09 needed
its handle/fixed_line/tagline re-wrapped onto 2 lines each with larger fonts, since a single
font-size bump alone only reached 50% fill on a second attempt. Re-rendered, re-audited (all
CLEAN), rebuilt the candidate, re-ran GATE V directly: **0 BLOCKER, 0 MAJOR.** Re-ran the official
`compile.py` — passed cleanly on the first attempt.

**Vertical final:** `deliverables/vertical/MultiHeadDisagreement_SaiPranaviJ.mp4` — 2160x3840,
24fps, h264/aac, **235.875s (5661 frames via `ffprobe -count_frames`)** — frame-exact match with the
landscape master. GATE V on the true clean master (`final_frame_check.py --lenient`, run directly
against the deliverable): **0 BLOCKER, 0 MAJOR.**

**Deliverables confirmed (both masters, both GATE V clean, both ffprobe-verified, frame-exact
duration parity):**
- `deliverables/landscape/MultiHeadDisagreement_SaiPranaviJ.mp4` — 3840x2160, 24fps, h264/aac,
  235.875s (5661 frames). GATE V: 0 BLOCKER, 0 MAJOR. sha256:
  `1c8d51b5a0d888e9f00833f0b8a76ab79669cc0a0b97eb3b0066f6f489686c8e`.
- `deliverables/vertical/MultiHeadDisagreement_SaiPranaviJ.mp4` — 2160x3840, 24fps, h264/aac,
  235.875s (5661 frames). GATE V: 0 BLOCKER, 0 MAJOR. sha256:
  `1e0baf8d8c9d5e8a66d617336e5ddda9b6ea5660d4b7c4f89931a05f07eaa03b`.

Both masters' durations and frame counts match exactly (235.875s, 5661 frames each, confirmed via
`ffprobe`). For both masters, the slug-named `compile.py` output was copied to the canonical name
FIRST, the copy's sha256 was verified to match the source, and only then was the slug-named
duplicate removed — learned directly from the template reel's own documented near-miss, not
repeated here.

Publishing not authorized. Nothing inside `brutalist/` was modified (toolkit scripts invoked
read-only). Nothing inside `mycroft` was modified (read-only reference; `git status` shows only two
pre-existing, unrelated modified `package-lock.json` files in `Goal_Setting_System`/
`Insider_Trading_System` that this build never touched — `regulatory-intel`/`workflow.dev.json` does
not appear in `git status` at all). The sibling work video's folder
(`../2026-12-02-the-alert-that-trusted-the-wrong-score/`) was never read from or written to.
