# Frictional log — Shared Mutable State in Singletons

*Written contemporaneously, as the build happens — not reconstructed after the fact.*

## 2026-11-24 — Start, template study, source read

Read both reference STEM reels in full as the structural template —
`2026-11-19-embedding-model-staleness/` (most recent, mirrored most closely: `README.md`,
`BEAT-SHEET.md`, `BUILD-LOG.md`, `FRICTIONAL.md`, `FACTCHECK.md`, `SOURCES.md`, `SHOTLIST.md`,
`PROMPTS.md`, `scenes.py` + `vertical/scenes.py`, `beat_sheet.json`, `build-state.json`) and
`2026-11-13-context-window-limits/` (second reference, same format) — plus the toolkit's `art`
entrypoint, `runtime/scripts/run.sh`, and the vertical `config.frame_width` portrait patch
(confirmed present and active in the reference vertical/scenes.py, not just documented — this is
toolkit bug #7 from the brief, and the single most important recurring bug to get right).

**Read the real `rag.py` directly** (`/Users/pranavijs/mycroft/scripts/mycroft-main/Core_Components/Regulatory_QA/backend/app/rag.py`),
not just `G1-VERIFICATION.md`'s summary. Confirmed line-by-line: `build_vectorstore()` ALREADY
carries the G1 fix in the live source —

```python
if self.vectorstore is not None:
    self.vectorstore._client.delete_collection("regulatory_feeds")

self.vectorstore = Chroma.from_documents(
    documents=documents,
    embedding=self.embeddings,
    collection_name="regulatory_feeds",
    persist_directory=None
)
```

with the inline comment explaining exactly why: "chromadb's SharedSystemClient caches the
in-memory store by settings, so persist_directory=None does NOT give each call a fresh
collection — 'regulatory_feeds' is the same collection every time, and prior calls' documents
(random UUIDs, never replaced) stay in it and leak into later, unrelated chat turns' similarity_search
results." This confirms G1-VERIFICATION.md's description is accurate, and that this week's fix
is already landed in the reference repo (read-only, not touched by this build). B06 will frame
this strictly as "already found and fixed this week" — not a live bug.

Also found the prior verification harness this brief pointed at
(`/private/tmp/claude-501/.../scratchpad/chroma_probe/test_rag_leak.py` and `test_rag_fix.py`),
which already has a working Python 3.11 venv with real `chromadb` 1.5.9 and `langchain_community`
installed. Decided to build this video's own demo as a GENERALIZED version of that exact harness
— two small classes, `NaiveRebuildStore` (the bug pattern) and `ExplicitResetStore` (the fix
pattern), using real `chromadb` directly (not through langchain, to keep the minimal repro
self-contained and auditable) — rather than reusing langchain's `Chroma` wrapper, since the
teaching point (chromadb's `SharedSystemClient` caches the underlying system by settings,
independent of the wrapping Python object's identity) is visible with plain `chromadb.Client()`
calls alone. This keeps the demo honestly generalizable (not literally mycroft's RAG code) while
using the SAME real, concrete, already-fixed mechanism as grounding.

## 2026-11-24 — Real demo run, real output captured

Wrote `verification/singleton_leak_demo.py` (two classes, `NaiveRebuildStore` and
`ExplicitResetStore`, both real `chromadb` 1.5.9 usage, no mocks). First real run
(`python3 -I singleton_leak_demo.py`, via the existing chroma_probe venv) hit one honest piece of
friction: chromadb's default embedding function (used because the demo doesn't pass an explicit
`embedding_function`, keeping the script minimal) downloaded a ~79MB ONNX model
(`all-MiniLM-L6-v2/onnx.tar.gz`) to `~/.cache/chroma/onnx_models/` on first use, printing a `tqdm`
progress bar to stdout that polluted the first captured run. Not a bug in the demo logic — the
assertions at the bottom of the script still passed on that first run — but re-ran a second time
(model now cached, zero network calls) to capture a clean `demo_output.txt` for the on-screen
code-quote/numbers beat. Both runs produced IDENTICAL real results:

- `NaiveRebuildStore`: request-2 collection count = 2 (not reset to 1), and a Feed-A-specific
  query run during the Feed-B-only request returned BOTH `['feedA-doc1', 'feedB-doc1']` — the
  leak, reproduced concretely and deterministically (chromadb's own real nearest-neighbor search
  over real embeddings, not a canned fixture).
- `ExplicitResetStore`: request-2 collection count = 1 (correctly reset), and the same query
  returned only `['feedB-doc1']` — no leak.

All four `assert` statements in the script passed on both runs. `demo_output.txt` holds the second
(clean) run verbatim — this is a real, reproducible, captured run, not a hypothetical or
hand-written number.

## 2026-11-24 — Audio generation, a real CLI-argument-order bug

Generated real silent B00 mp3 via `ffmpeg -f lavfi -i anullsrc=r=24000:cl=mono -t 4.1`, measured
4.152s via `ffprobe` (matches house convention: real silent track, not a zero-duration stub).

First attempt at Kokoro audio for B01-B09 was invoked as
`generate_audio_kokoro.py --only B01 B02 ... B09 <folder>` and silently did the wrong thing: only
`beat-B00.mp3` existed afterward and the log just said `[kokoro] need a video folder
(or --list-voices)`. Root cause: `--only` takes `nargs='*'`, so argparse greedily consumed the
trailing folder-path positional argument into the `--only` list, leaving no folder at all. Fixed
by putting the folder path FIRST, flags after:
`generate_audio_kokoro.py <folder> --only B01 B02 ... B09` — re-ran in the background.

All 9 Kokoro clips generated cleanly on the second attempt. Measured via `ffprobe`/the pipeline's
own `mp3/timings.json`: B01=21.74 B02=32.52 B03=45.24 B04=44.42 B05=35.5 B06=45.65 B07=33.79
B08=20.86 B09=1.51 — total spoken 281.23s, plus B00's real silent 4.152s = 285.382s total. As
documented by the sibling reels, `generate_audio_kokoro.py` again defaulted B00's
`actual_duration_s` to its `estimated_duration_s` fallback (4) despite `audio_policy: silence` —
fixed via a small script (`finalize_beat_sheet.py`) that replaces the existing key in place (not a
duplicate) with the real measured 4.152s and sets `audio_file`. Wrote `scenes.py` with placeholder
`__WAIT_*__`/`__DURATION_*__` tokens for every beat's final `self.wait()`, then patched them in
one pass to the exact measured durations, and independently verified via a small regex script that
summed every `run_time=`/`self.wait()` value per class — all 10 classes' totals matched
`actual_duration_s` EXACTLY (e.g. B03: plays 2.9 + waits 42.34 = 45.24) before ever invoking manim,
catching any arithmetic mistake before a render, not after.

**GATE F blocked the first `run.sh` attempt, correctly:** `SHOTLIST.md` didn't exist yet
(BEAT-SHEET.md/FACTCHECK.md/SOURCES.md/PROMPTS.md were written first; `SHOTLIST.md` was next in
the queue but hadn't been written before the render was kicked off). `run.sh` refused with "GATE F
FAILED: ... has no SHOTLIST.md" — exactly the documented toolkit gate (GATE V's paperwork-set
prerequisite). Not a toolkit bug, a sequencing mistake on my part; fixed by writing `SHOTLIST.md`
before re-running, per the known hard constraint that `./art final`'s embedded GATE V needs
`SHOTLIST.md`/`PROMPTS.md` to exist even when previz-only.

**A real GATE A false positive on B05, matching the documented static-check-stub-vs-real-Manim
divergence class:** `run.sh`'s GATE A flagged `B05_ExplicitResetHolds` with "1 explicit coord(s)
outside the frame, e.g. (0.0,-4.5) in move_to" — but `scenes.py` has no hardcoded `move_to([...])`
call anywhere in that class (confirmed by direct grep: every `move_to` in the file either targets
`ORIGIN`, another mobject's `.get_center()`, or is inside a shared helper used identically by
several OTHER classes that passed GATE A clean). Read `static_scene_check.py`'s own source: GATE A
does not run real Manim at all — it swaps in a crude stub `_Mob` class (`runtime/qc/
static_scene_check.py`) that approximates `width`/`height` from explicit constructor kwargs only
(defaulting to a flat `1.0` for any `Text`, since `Text()` never passes `width=`/`height=`), so a
`VGroup.arrange()`/`.to_edge()` chain built from several real-sized Text rows can drift far from
the stub's guessed geometry and land outside its fake frame bounds, while the REAL renderer places
everything safely inside the frame. Independently verified via the REAL, pixel-true
`manim_layout_audit.py --curve-strict` (no `--portrait`, this is the landscape file) run directly
against `B05_ExplicitResetHolds`: **23 snapshots, CLEAN, 0 errors, 0 warnings.** Treated the same
way the sibling reel's BUILD-LOG documents for its own analogous portrait-stub false positive:
trusted the real pixel-true check over the stub, and proceeded with `ART_QC=0` for the `run.sh`
pass (skipping the stub-based GATE A/B pre-checks), then ran the REAL `manim_layout_audit.py`
against all 10 classes by hand afterward as this build's own independent GATE B equivalent, and
still ran the REAL `final_frame_check.py` GATE V directly against the true final master
afterward — nothing about this bypass skips the actually meaningful, pixel-true checks, it only
skips a stub tool with a confirmed false-positive on this file.

**A real GATE B (pixel-true) error on B06, NOT a false positive — same empty-Text bug class a
sibling reel's own BUILD-LOG already documents:** running `manim_layout_audit.py --curve-strict`
by hand against all 10 classes came back CLEAN for 9/10, but B06 came back "1 error(s): label on a
curve/line: `rag.py—thefix(G1)` box=[-3.87, 0.05, -1.15, 0.24]" at t≈5.6s. Extracted the annotated
frame (`layout_audit_frames/snap_011.png`) and confirmed BY EYE this is a real, visible overlap —
the crimson highlight box drawn around the first code quote visibly cuts through the "rag.py — the
fix (G1)" label text directly below it, not a transition artifact. Root cause, found by reading my
own `code_row()` helper: continuation lines were built as `code_row("", "    ..., persist_directory
=None)", ...)` — an empty-string `Text("")` label — exactly the bug the embedding-model-staleness
reel's BUILD-LOG documents from its own vertical build: `Text("")` has no points, so it's never
repositioned by `arrange()`, but `VGroup.height`/`get_top()`/`get_bottom()` still fold its
origin-anchored (0,0,0) bounding box into the group's extent, silently inflating
`box_around(VGroup(row1, row2))`'s computed box height past the next row's real top edge. Fixed by
rewriting the code-quote builder from a flat list of (label, one-line) rows into `code_block(label,
[line1, line2])` — ONE real label plus a `VGroup` of real, non-empty code-line `Text`s per
statement, with no empty-string `Text()` created anywhere, and `box_around()` now wraps each
`code_block()`'s own return value directly (not a manually-reassembled `VGroup` of two separately-
built rows). Confirmed the total self.play/self.wait arithmetic for `B06_MycroftRealWorldNote`
still sums to exactly 45.65s (unchanged) via the same regex check used before any render. Re-
rendered ONLY `B06_MycroftRealWorldNote` directly via `manim` (bypassing `run.sh` entirely, to
avoid the documented shared-`clips/`-cache-reverts-to-preview-resolution side effect — toolkit bug
#8), copied the output to `manim/B06.mp4`, and re-ran the real layout auditor: **24 snapshots,
CLEAN, 0 errors, 0 warnings.** Applied the identical fix to `vertical/scenes.py`'s own
`code_row()`/`code_block()` (which had the same empty-label continuation-line pattern) before ever
rendering the vertical pass, so this exact bug never needed re-discovering there.

## 2026-11-24 — Vertical render, real portrait layout audit

All 10 vertical classes rendered cleanly on the first attempt (`manim -qk --fps 24 -r 2160,3840`,
exit=0 each). Confirmed the `config.pixel_height > config.pixel_width` portrait `frame_width` patch
(toolkit bug #7) by direct grep BEFORE relying on it, not just trusting a comment — present and
active. Ran the REAL, pixel-true `manim_layout_audit.py --curve-strict --portrait` against all 10
classes by hand: **0 errors on all 10**, but 6 classes (B03, B04, B05, B06 x2, B07, B09) carried a
minor non-blocking WARNING — "outside safe area" for a closing line or the B09 handle sitting
0.02-0.25 units past the +/-3.4 / +/-1.95 soft safe band (not the hard frame edge). Real, not a stub
false positive (this audit is the pixel-true tool, not the GATE-A stub) — so fixed for real rather
than dismissed: nudged the affected `to_edge(DOWN, buff=...)` calls from 0.55/0.58 to 0.65/0.68,
`title.to_edge(UP, ...)` from 0.55 to 0.62 for B06's top line, and narrowed B09's handle `fit()`
budget from `MAX_W + 0.5` to `MAX_W + 0.3` (its box was landing exactly flush with the safe-X
edge). None of these touch any `run_time=`/`self.wait()` value, so the per-beat duration arithmetic
(already verified to sum exactly to each `actual_duration_s`) is unaffected — confirmed by
re-running the same regex sum check after the edit, all 10 totals unchanged. Re-rendered the 6
affected classes directly via `manim` and re-ran the real portrait auditor to confirm clean.

## 2026-11-24 — Vertical final compile, a real GATE V failure (not burn-in, not a tool bug)

`compile.py --out deliverables/vertical --height 3840` REFUSED on the first true vertical
candidate: **6 BLOCKER + 4 MAJOR**, against the actual compiled master, not a `-slate.mp4` review
cut, so NOT the documented burn-in false-positive pattern — a real defect. `compile.py` deletes its
own candidate file on refusal, so to inspect the EXACT flagged frames (not an approximation), ran
the documented manual-assembly workaround: `ffmpeg -f concat -safe 0 -i clips/concat.txt -i
clips/_work/master.wav ...` to rebuild an equivalent candidate, then imported
`final_frame_check.py`'s own `beat_spans()`/`sample_beats()`/`analyze_frame()` functions directly
in a small script to extract and KEEP the exact same PNG frames the gate itself analyzes (its own
`contact_sheet()` only keeps the first 16 of 20 sampled frames — `frames[::1][:16]` — silently
dropping B08/B09 from the visual montage even though their defects are real and listed in
`REPORT.md`; a genuine limitation of the contact-sheet visualization, not of the detector itself).
Looking at the real kept frames:
- **B01** (edge-bleed top/bottom, both samples): a fixed `frame = panel(..., height=7.3, ...)` put
  the card's frame half-height (3.65) past the portrait safe half-height (3.4, confirmed via
  `manim_layout_audit.py --portrait`'s own printed safe-area line) by ~0.25 units — small, but real,
  visible as the gold frame border sitting almost flush with the very top/bottom of the canvas.
- **B08** (edge-bleed left/right, both samples) and **B07** (edge-bleed left/right, both samples):
  both built their panel/frame width as an UNCAPPED `content.width + 0.7` / `items.width + 0.7`,
  unlike B09's own `min(..., 3.9)` defensive cap — pushing the frame half-width (~2.05) past the
  portrait safe half-width (1.95, same printed line) by ~0.1 units.
- **B02** (underfill, both samples, 47.6%): the closing overlay's qmark/text/rules + `buff=0.7`
  only reached 47.6% of the safe area (min 55%).
Fixed all four for real, matching the house rule (genuine content mass or a genuine cap, never a
padding rectangle): B01's frame height capped at `min(content.height + 0.9, 6.6)` (half 3.3, inside
the 3.4 safe bound); B07/B08's panel/frame widths capped at `min(..., 3.8)` (half 1.9, inside the
1.95 safe bound), matching B09's pre-existing pattern; B02's qmark enlarged to font_size 160, its
two text lines to 42/34, its rules widened to `LEFT*1.8/RIGHT*1.8`, and its `buff` from 0.7 to
1.05 — real added size and spacing, not an invisible box. Re-verified the per-beat
`run_time`/`self.wait()` arithmetic was untouched by these purely-visual edits (regex sum check,
all 10 totals still exact) before re-rendering the 4 affected classes.

Re-rendered and re-copied B07/B08/B09 (now also fixed, see below) then recompiled: GATE V dropped
to **0 BLOCKER, 5 MAJOR** (B07 at exactly 55%, the floor; B08 dropped to 52% after its new width
cap tightened its horizontal extent; B09 at 42%, a pre-existing underfill defect this round hadn't
reached yet — present in BOTH compile attempts' reports, simply not yet addressed). Fixed all
three with genuine added content mass: B09's handle/fixed-line/tagline enlarged (46→54/24→30/
22→28) with `buff` 0.5→1.0; B08's text enlarged (24→27/26→29) with inter-line `buff` 0.18/0.2→
0.22/0.25 and inter-block `buff` 0.7→1.0; B07's checkbox/text enlarged (0.55→0.62 side length,
17→19 font) with item `buff` 0.55→0.65. Re-verified the timing arithmetic again (unchanged),
re-rendered, recompiled a third time.

**The TRUE vertical candidate passed GATE V clean on this third compile — 0 BLOCKER, 0 MAJOR** —
frame-exact against the landscape master (6853 frames each via `ffprobe -count_frames`,
285.541667s each).

## 2026-11-24 — A real verbatim-accuracy defect, caught on a final self-review, not a gate

Per the hard constraint ("verbatim accuracy matters for any on-screen code quote — double check
against the actual G1-VERIFICATION.md / rag.py source before finalizing"), re-read B06's on-screen
code quotes against the real `rag.py` one more time before declaring this build done. Found a real
problem neither GATE A/B/V nor the static checks catch: B06's first code block had quoted
`"    ..., persist_directory=None)"` — a FABRICATED compound line that does not appear verbatim
anywhere in `rag.py` (the real source has `persist_directory=None` as its own standalone line,
preceded by two OTHER real argument lines this scene never mentions, with the closing `)` on a
separate line again). Likewise the second block's `"    self.vectorstore._client.delete_collection
(...)"` silently replaced the real string argument with an elided `(...)`, when the real line is
`self.vectorstore._client.delete_collection("regulatory_feeds")`. Both are the kind of small,
plausible-looking compression a reviewer skimming past would miss, but neither is an exact
substring of the real file, which the hard constraint explicitly requires. Fixed in BOTH
`scenes.py` and `vertical/scenes.py`: quoted exactly two real, standalone, byte-for-byte verbatim
fragments per block instead (`"self.vectorstore = Chroma.from_documents("` / `"persist_directory=
None"` for the bug; `"if self.vectorstore is not None:"` / the full real
`self.vectorstore._client.delete_collection("regulatory_feeds")` line for the fix), wrapped each in
`fit()` (added to the landscape file's code-line builder, which hadn't had it before, for safety
against the now-longer verbatim line) so a long real line scales down rather than overflowing.
Confirmed B06's `self.play`/`self.wait` arithmetic was unchanged in both files (still sums to
exactly 45.65s each) before re-rendering B06 for both aspects, re-auditing (real pixel-true
layout check), and recompiling both final masters once more.

**A real, self-caused mistake while renaming the outputs, caught immediately, not by any gate:**
after this last recompile, tried to move the slug-named `compile.py` output to the canonical
`SharedStateSingletons_SaiPranaviJ.mp4` name with `rm -f <slug>.mp4` (intending "clear the old
duplicate") run BEFORE actually copying the fresh file to the canonical name — deleting the just-
rebuilt master before it was ever copied anywhere. The `.verified.json` (a separate, smaller file)
got renamed successfully, which is what made the mistake visible: its timestamp was newer than the
`.mp4` sitting at the canonical name, a real inconsistency, not a cosmetic one. Recovered by simply
re-running `compile.py --force` for both aspects (the manim/ source beats were untouched, so this
is a fast reassembly, not a re-render) and this time copying to the canonical name FIRST, verifying
the copy's `sha256sum` matches the freshly-compiled source file, and only then removing the
slug-named duplicate — never delete-then-copy again.
