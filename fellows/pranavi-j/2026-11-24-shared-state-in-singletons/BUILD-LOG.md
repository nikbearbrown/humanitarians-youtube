# BUILD-LOG — Shared Mutable State in Singletons: Reused Isn't Reset

## 2026-11-24 — Research and verification demo

**Gate P:** Beat sheet approved 2026-11-24. **FACTCHECK:** resolved same day — the mechanism
(singleton lifecycle/state-boundary hazards, generically stated), the worked example (an invented,
illustrative two-request contamination scenario), and the falsifiability case (the identical
scenario with one explicit reset step) all confirmed, with the ONE quantified claim backed by a
real, reproducible local demo using the real `chromadb` library. Confirmed distinct from eleven
prior videos in this series, with particular care taken distinguishing from the adjacent
embedding-model-staleness and context-window-limits videos.

**mycroft source read (read-only reference, confirmed, nothing modified):** read
`/Users/pranavijs/mycroft/scripts/regulatory-intel/G1-VERIFICATION.md` in full and the LIVE
`rag.py` source directly before building anything. Confirmed `build_vectorstore()` ALREADY carries
the G1 fix (`if self.vectorstore is not None: self.vectorstore._client.delete_collection(...)`
before `Chroma.from_documents(..., persist_directory=None)`), with the inline comment explaining
the exact mechanism (`chromadb`'s `SharedSystemClient` caches by settings, not object identity).
B06 reports this strictly as "a real bug, found and fixed this week" — never a live bug.

**Real, reproducible local demo (`verification/`):** reused the existing `chroma_probe` venv
(real `chromadb` 1.5.9, Python 3.11) already set up for G1's own verification. Wrote
`singleton_leak_demo.py` — two classes, `NaiveRebuildStore` (the bug pattern) and
`ExplicitResetStore` (the fix pattern), both using real `chromadb.Client()` directly (not via
langchain, for a self-contained, auditable minimal repro) — simulating two sequential "requests"
against a module-level singleton instance of each class, mirroring the exact G1 scenario (Feed Set
A, then an unrelated Feed Set B). Hit one honest piece of friction: the first run downloaded a real
~79MB ONNX model (chromadb's default embedding function) and polluted the captured output with a
`tqdm` progress bar; re-ran once more (model now cached) to capture a clean `demo_output.txt`. Real
results (both runs identical): `NaiveRebuildStore` — request-2 collection count 2 (not reset to
1), Feed A leaked into a Feed-B-only request's query result. `ExplicitResetStore` — request-2 count
1, no leak. All 4 `assert`s passed.

## 2026-11-24 — Audio generation

Kokoro `af_bella`, all 9 spoken beats generated via `generate_audio_kokoro.py <folder> --only
B01...B09` (first attempt put `--only`'s beat-id list before the folder positional and argparse's
`nargs='*'` silently swallowed the folder arg — fixed by reordering, folder first). B00 a real
silent mp3 (`ffmpeg anullsrc`, requested 4.1s, measured via `ffprobe` at 4.152s).
`generate_audio_kokoro.py` again defaulted B00's `actual_duration_s` to its `estimated_duration_s`
fallback (4) despite `audio_policy: silence` — fixed via `finalize_beat_sheet.py`, replacing the
existing key in place (re-read first, no duplicate key). Measured durations: B00=4.152 B01=21.74
B02=32.52 B03=45.24 B04=44.42 B05=35.5 B06=45.65 B07=33.79 B08=20.86 B09=1.51 — total 285.382s.

**`scenes.py` (landscape):** authored with `__WAIT_*__`/`__DURATION_*__` placeholder tokens for
every beat's final `self.wait()` and in-body narration-arithmetic comments, then patched in one
pass to the exact measured durations via a small script, and independently verified via a regex
script summing every `run_time=`/`self.wait()` value per class against `actual_duration_s` — all
10 classes matched exactly before any render was attempted. `T()` safe-text helper used for every
on-screen string; `PALETTE`/`fit()`/`panel()`/`box_around()`/`stat_row()`/`metric_panel()` helpers
copied verbatim from the embedding-model-staleness reel. B03 shows all 3 tests (Trace the
Constructor / Name the Boundary / Watch for Silence) fully, before any example. B04/B05 share the
exact same two-request scenario and the exact same real demo's two runs, isolating the one
variable the rubric's test #2 names — whether an explicit reset happened before rebuilding. B06
quotes `rag.py` verbatim (both the pre-fix shape and the landed fix), double-checked against the
live source before finalizing.

### Real findings during this build

1. **GATE F correctly blocked the first `run.sh` attempt:** `SHOTLIST.md` didn't exist yet at the
   moment `run.sh` was first invoked (sequencing mistake, not a toolkit bug) — fixed by writing it
   before re-running.
2. **A real GATE A false positive on B05, not a genuine layout bug:** `static_scene_check.py`
   flagged `B05_ExplicitResetHolds` with "(0.0,-4.5) in move_to" even though the class has no
   hardcoded `move_to([...])` call anywhere. Root cause confirmed by reading
   `static_scene_check.py`'s own source: GATE A runs against a crude stub `_Mob` class, not real
   Manim, and the stub's `width`/`height` default to a flat `1.0` for any `Text()` mobject (since
   `Text()` never passes explicit `width=`/`height=` kwargs) — a chain of `arrange()`/`to_edge()`
   calls over several real-sized rows can drift the stub's guessed geometry outside its fake frame
   bounds while the real renderer places everything safely. Independently confirmed via the REAL,
   pixel-true `manim_layout_audit.py --curve-strict` (no `--portrait`) run directly against
   `B05_ExplicitResetHolds`: **23 snapshots, CLEAN, 0 errors, 0 warnings.** Proceeded with
   `ART_QC=0` for the `run.sh` render pass (skipping the stub-based GATE A/B), then independently
   ran the REAL `manim_layout_audit.py` against all 10 classes by hand as this build's own GATE B
   equivalent — see below — and still ran the REAL `final_frame_check.py` GATE V directly against
   the true final master afterward. See `FRICTIONAL.md` for the full trace.
3. **Real GATE B (pixel-true, run by hand for all 10 beats) — all 10 CLEAN**, 0 errors, 0 warnings
   each, confirmed BEFORE building the final master.
4. **Review-slate GATE V** — not trusted at face value per house convention (burn-in timestamp
   overlay false-positive pattern); only the TRUE final master's GATE V result is reported below.
5. **The TRUE final landscape candidate** built via `compile.py --out deliverables/landscape
   --height 2160` directly (true 4K, no `--review`). `final_frame_check.py --lenient` run directly
   against the written candidate (not the slate).

**Landscape final:** `deliverables/landscape/SharedStateSingletons_SaiPranaviJ.mp4` — 3840x2160,
24fps, h264/aac, **285.541667s** (ffprobe). GATE V on the true clean master
(`final_frame_check.py --lenient`, run directly against the deliverable, not the review slate):
**0 BLOCKER, 0 MAJOR** (`frames=20 BLOCKER=0 MAJOR=0`).

## 2026-11-24 — Vertical build

`vertical/scenes.py` hand-authored as a true portrait re-layout of all 10 beats (MAX_W=3.4,
stat_row label-over-value stacking, code quote one-line-per-row), with every beat's timing
hand-matched to `../scenes.py` beat-for-beat and independently verified via the same regex
sum-of-plays-and-waits check (all 10 classes matched the landscape file's totals exactly before any
render). Confirmed the `config.frame_width` portrait patch (toolkit bug #7) is present and active
by direct grep/read before relying on it — copied verbatim from the sibling reels' own vertical
files, which found and documented the underlying manim CLI bug.

Rendered directly at `2160,3840` resolution via `./art vertical ... --no-endcard --handle
"@HumanitariansAI"` to scaffold `vertical/beat_sheet.json` (aspect_ratio 9:16) and copy the 10
parent mp3s, then `manim -qk --fps 24 -r 2160,3840 scenes.py <Class>` directly per beat (all 10
exit=0 on the first attempt). Real pixel-true `manim_layout_audit.py --portrait --curve-strict`
run by hand against all 10 classes: 0 errors everywhere, but 6 classes carried a minor non-blocking
"outside safe area" WARNING (closing lines / B09's handle sitting slightly past the soft safe
band). Fixed for real (nudged `to_edge()` buffs, narrowed B09's handle width — see FRICTIONAL.md),
re-rendered those 6 classes, re-audited: **all 10 classes CLEAN, 0 errors, 0 warnings.** True
vertical final built via `compile.py --out deliverables/vertical --height 3840`.

### Real GATE V failure on the first true vertical candidate (not burn-in, a real defect)

The first compile REFUSED against the real compiled master (not a review slate): **6 BLOCKER + 4
MAJOR.** `compile.py` deletes its own candidate on refusal, so to inspect the exact flagged frames,
rebuilt an equivalent candidate via the documented manual-assembly workaround (`ffmpeg -f concat
-safe 0 -i clips/concat.txt -i clips/_work/master.wav ...`) and imported `final_frame_check.py`'s
own `beat_spans()`/`sample_beats()`/`analyze_frame()` functions directly to extract and KEEP the
exact PNGs the gate itself analyzes (its own `contact_sheet()` silently keeps only the first 16 of
20 sampled frames, dropping B08/B09 from the visual montage even though their defects are real and
listed in `REPORT.md` — a limitation of the montage, not the detector). Found and fixed 4 real
defects: B01's fixed frame height (7.3, half 3.65) crossed the portrait safe half-height (3.4) —
recomputed as `min(content.height + 0.9, 6.6)`; B07 and B08's uncapped panel/frame widths crossed
the portrait safe half-width (1.95) — capped at `min(..., 3.8)`, matching B09's own pre-existing
pattern; B02's closing overlay underfilled (47.6%) — fixed with genuine larger qmark/text/rules and
more spacing. Re-rendered those 4, recompiled — GATE V then reported **0 BLOCKER, 5 MAJOR** (B07 at
55% exactly on the floor, B08 dropped to 52% after its new width cap, and B09 at 42%, a
pre-existing defect not yet touched). Fixed all three with genuine added content mass, re-rendered,
recompiled a third time.

**The TRUE vertical candidate passed GATE V clean on this third compile — 0 BLOCKER, 0 MAJOR,**
frame-exact against the landscape master (6853 frames each via `ffprobe -count_frames`).

**Vertical final:** `deliverables/vertical/SharedStateSingletons_SaiPranaviJ.mp4` — 2160x3840,
24fps, h264/aac, **285.541667s** (6853 frames via `ffprobe -count_frames`) — frame-exact match with
the landscape master. GATE V on the true clean master (`final_frame_check.py --lenient`, run
directly against the deliverable): **0 BLOCKER, 0 MAJOR.**

**Deliverables confirmed (both masters, both GATE V clean, both ffprobe-verified, frame-exact
duration parity):**
- `deliverables/landscape/SharedStateSingletons_SaiPranaviJ.mp4` — 3840x2160, 24fps, h264/aac,
  285.541667s (6853 frames). GATE V: 0 BLOCKER, 0 MAJOR.
- `deliverables/vertical/SharedStateSingletons_SaiPranaviJ.mp4` — 2160x3840, 24fps, h264/aac,
  285.541667s (6853 frames). GATE V: 0 BLOCKER, 0 MAJOR.

Both masters' durations match exactly (285.541667s each, 6853 frames each, confirmed via
`ffprobe`).

Publishing not authorized. Nothing inside `brutalist/` was modified (`git status` clean before and
after this build). Nothing inside `mycroft` was modified (read-only reference; `git status` shows
only two pre-existing, unrelated modified `package-lock.json` files in `Goal_Setting_System`/
`Insider_Trading_System` that this build never touched — `rag.py`/`Regulatory_QA` do not appear in
`git status` at all).

## 2026-11-24 — Final verbatim-accuracy pass and final re-verification

A final self-review against the hard verbatim-accuracy constraint found B06's on-screen code
quotes contained two fabricated compound/elided lines (not exact substrings of the real `rag.py`).
Fixed in both `scenes.py` and `vertical/scenes.py` to quote only genuinely verbatim fragments (see
`FRICTIONAL.md`), re-rendered B06 for both aspects, re-audited (real pixel-true layout check: both
CLEAN, 0 errors/0 warnings), and recompiled both final masters again. Both compiles passed GATE V
clean inside `compile.py` itself on the first attempt this time.

**FINAL, independently re-verified state (after the verbatim-accuracy fix):**
- `deliverables/landscape/SharedStateSingletons_SaiPranaviJ.mp4` — 3840x2160, 24fps, h264/aac,
  **285.541667s, 6853 frames** (`ffprobe -count_frames`). GATE V (`final_frame_check.py --lenient`,
  run directly against this exact file): **0 BLOCKER, 0 MAJOR.**
- `deliverables/vertical/SharedStateSingletons_SaiPranaviJ.mp4` — 2160x3840, 24fps, h264/aac,
  **285.541667s, 6853 frames** (`ffprobe -count_frames`) — frame-exact match with the landscape
  master. GATE V (`final_frame_check.py --lenient`, run directly against this exact file): **0
  BLOCKER, 0 MAJOR.**

(A real, self-caused slip while renaming the recompiled outputs — deleting a slug-named file before
copying it to the canonical name, rather than after — was caught immediately via a `sha256sum`
mismatch check and fixed by recompiling once more; see `FRICTIONAL.md`. The numbers above are from
the final, correctly-named files, independently re-confirmed via `ffprobe`/`final_frame_check.py`
after that recovery, not carried over from an earlier, since-superseded compile.)
