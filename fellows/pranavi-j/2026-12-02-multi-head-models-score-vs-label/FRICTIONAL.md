# Frictional log — Multi-Head Models: When the Score and the Label Disagree

*Written contemporaneously, as the build happens — not reconstructed after the fact.*

## 2026-12-02 — Start, template study, source read

Read the living template in full — `2026-11-24-shared-state-in-singletons/` (`README.md`,
`BEAT-SHEET.md`, `beat_sheet.json`, `scenes.py`, `vertical/scenes.py`, `FACTCHECK.md`, `SOURCES.md`,
`BUILD-LOG.md`, `FRICTIONAL.md`, `verification/singleton_leak_demo.py`) — to mirror its structure,
helpers (`PALETTE`, `T()`, `fit()`, `panel()`, `box_around()`, `stat_row()`, `metric_panel()`), and
its documented house-style bugs (Pango small-font-size artifact, empty-`Text("")` bounding-box
inflation, the portrait `frame_width` patch, GATE A's stub-vs-real divergence) so this build applies
already-known fixes from the start rather than re-discovering them.

Read `/Users/pranavijs/mycroft/scripts/regulatory-intel/H1-VERIFICATION.md` in full before writing
anything — the exact gate-before/after JSON diff, the 411-row live-DB comparison (119 → 131, +12/−0),
and the 12 newly-included item titles are all taken directly from that file. Also read both
topically-adjacent reels' own `README.md` files directly
(`2026-10-21-calibration-why-confidence-isnt-accuracy/README.md`,
`2026-11-04-goodharts-law-proxy-metrics/README.md`) to confirm the disambiguation framing in
`FACTCHECK.md` #5 holds up against their actual stated mechanisms, not just their titles.

Confirmed the sibling "work" video's folder
(`2026-12-02-the-alert-that-trusted-the-wrong-score/`) was never read from or written to by this
build — listed it once to confirm it exists, touched nothing inside.

## 2026-12-02 — Verification demo, one real bug found and fixed in my own script

Wrote `verification/multihead_disagreement_demo.py` — a 20-item toy dataset (14 ordinary + 6
constructed edge-case items) and two independent, deterministic functions (`urgency_score()`,
`impact_level()`) mirroring H1's own root cause (a narrow keyword list bumping the numeric score, a
broader keyword list driving the categorical label). First real run FAILED its own assertion: 2 of
the 6 constructed edge-case items (`e03`, `e04`) accidentally contained substrings from
`NARROW_KEYWORDS` ("fraud" inside "defrauding"; "charged" in the original text) and so tripped the
numeric gate too, breaking the intended "misses all 6" edge-case property. Fixed by rewording those
two items (`"defrauding"` → `"misleading"`, dropping `"charged"` → `"implicated"`) to trip only the
broader keyword list, re-ran: all assertions passed. Real result: 70% overall agreement (14/20), 6/6
constructed edge-case items missed by the numeric-only gate, 0 newly excluded under the gate-on-both
version — captured verbatim in `verification/demo_output.txt`.

## 2026-12-02 — Audio generation

Real silent B00 mp3 via `ffmpeg -f lavfi -i anullsrc=r=24000:cl=mono -t 4.1`, measured 4.152s via
`ffprobe`. Kokoro `af_bella` audio for B01–B09 generated via `generate_audio_kokoro.py <folder>
--only B01 B02 ... B09` (folder-first, flags-after — the correct argument order, learned from the
template's own documented `argparse nargs='*'` gotcha, applied correctly on the first attempt here).
All 9 clips generated cleanly. As the template's own build documented, `generate_audio_kokoro.py`
defaulted B00's `actual_duration_s` to its `estimated_duration_s` fallback (4) despite
`audio_policy: silence` — fixed by re-reading and patching the beat_sheet.json in place with the
real measured 4.152s and `audio_file` key. Measured durations: B00=4.152 B01=25.8 B02=30.19
B03=40.01 B04=27.53 B05=27.38 B06=33.48 B07=27.0 B08=18.6 B09=1.51 — total 235.652s.

## 2026-12-02 — scenes.py authored with pre-computed, independently-verified timing

Wrote all 10 landscape beats' `self.play`/`self.wait` arithmetic directly (not placeholder tokens),
then independently verified via a small regex script summing every `run_time=`/`self.wait()` value
per class against `actual_duration_s` — found 2 real arithmetic mistakes before ever invoking Manim:
B02 computed 28.99s against a 30.19s target (1.2s short — a new disambiguation-tag `self.play` had
been added without updating the final wait) and B04 computed 27.73s against a 27.53s target (0.2s
over). Both fixed by adjusting the final `self.wait()` value; re-ran the checker, all 10 classes
matched their `actual_duration_s` exactly before any render.

## 2026-12-02 — Landscape render, real GATE V underfill (not burn-in, a real defect)

All 10 landscape classes rendered cleanly on the first `manim -qk --fps 24` attempt (3840x2160,
exit=0 each). Real pixel-true `manim_layout_audit.py --curve-strict` run by hand against all 10
classes: **CLEAN, 0 errors, 0 warnings on all 10** on the first pass.

`compile.py --out deliverables/landscape --height 2160` REFUSED on the first attempt. Per the
documented convention (`compile.py` deletes its own candidate on refusal), rebuilt an equivalent
candidate directly via `ffmpeg -f concat -safe 0 -i clips/concat.txt -i clips/_work/master.wav ...`
and ran `final_frame_check.py` directly against it to see the exact flagged frames: **0 BLOCKER, 2
MAJOR** — both on `B08_Statement` (`underfill`, 47% of the safe area, below the 55% floor). Fixed
with genuine added content mass (not a padding rectangle): font sizes 34/28/30/30 → 44/38/38/38,
inter-line buffs 0.4/0.3 → 0.45/0.35, inter-block buff 1.0 → 1.1. Re-rendered `B08_Statement`,
re-audited (CLEAN), rebuilt the candidate, re-ran GATE V directly: **0 BLOCKER, 0 MAJOR**. Re-ran the
official `compile.py` — passed cleanly this time. GATE V re-confirmed directly against the exact
compiled file (not just the compiler's internal check): **0 BLOCKER, 0 MAJOR**
(`frames=20 BLOCKER=0 MAJOR=0`).

**Landscape final:** `deliverables/landscape/MultiHeadDisagreement_SaiPranaviJ.mp4` — 3840x2160,
24fps, h264/aac, **235.875s (5661 frames)**.

## 2026-12-02 — Vertical build, hand-authored portrait redesign

`vertical/scenes.py` hand-authored as a true portrait re-layout of all 10 beats (MAX_W=3.4,
stat_row label-over-value stacking, frame/panel widths pre-emptively capped at `min(..., 3.8-3.9)`
and heights at `min(..., 6.6-6.9)` from the START — applying the template's own documented fix
proactively rather than re-discovering the same edge-bleed BLOCKER class). Timing arithmetic
independently verified to match `../scenes.py` beat-for-beat before any render (all 10 classes
exact). Scaffolded via `./art vertical ... --no-endcard --handle "@HumanitariansAI"` (copied 10
parent mp3s into `vertical/mp3/`; patched `metadata.aspect` from the scaffold's leftover `"16:9"` to
`"9:16"`), then rendered all 10 classes directly via `manim -qk --fps 24 -r 2160,3840 scenes.py
<Class>` (all exit=0 on the first attempt).

**Real pixel-true portrait layout audit, first pass:** `manim_layout_audit.py --portrait
--curve-strict` came back 0 errors on all 10, but 5 classes (B03, B04, B05, B06, B07) carried
non-blocking "outside safe area" WARNINGs on their title/closing lines — the same minor class the
template's own BUILD-LOG documents. Fixed by nudging each affected `to_edge(UP/DOWN, buff=...)` from
~0.35-0.5 to ~0.6-0.68. Re-rendered and re-audited: B03/B04/B07 came back CLEAN, but B05 and B06
still showed small residual warnings (title/closing boxes 0.02-0.2 units past the ±3.4 safe
half-height). A second, larger nudge (both to 0.72) fixed B06 but pushed B05's closing text far
enough up to collide with its own `caught_box` highlight rectangle above it (a real
`label on a curve/line` ERROR, not a warning) — because B05's closing/bottom_rule are positioned
independently via `to_edge(DOWN, ...)` rather than chained off the content above, the fix for one
edge pushed into the other. Resolved properly by trimming the inter-element buffs earlier in B05's
chain (panel_label/box/pressure_block/rank_row/strict_tag/caught_tag, each tightened by ~0.07-0.13
units) to free vertical room, THEN setting closing's buff to a moderate 0.64 — re-rendered,
re-audited: **CLEAN, 0 errors, 0 warnings**. Final full re-audit confirmed **all 10 vertical classes
CLEAN, 0 errors / 0 warnings** before compiling.

**Real GATE V underfill on the first true vertical candidate (not burn-in, genuine defects):**
rebuilt an equivalent candidate via the manual `ffmpeg concat` workaround and ran
`final_frame_check.py` directly: **0 BLOCKER, 6 MAJOR** — `B02` (47%, both samples), `B08` (54%,
just under the 55% floor, both samples), `B09` (40%, both samples). Fixed with genuine added content
(never a padding box): B02's overlay `qmark`/text/disambig font sizes and rule widths enlarged
(110→170 / 34→42 / 15→18, rules 1.5→1.8, inter-element buff 0.4→0.55); B08 matched the landscape
fix's proportions (30/22→38/28, buffs 0.12/0.1→0.16/0.14, block buff 0.7→0.9); B09 needed the
largest change — its single-line handle/fixed_line/tagline were re-wrapped onto 2 lines each with
larger fonts (handle 50→72 split across 2 lines, fixed_line 26→40 split, tagline 24→34 split,
buff 0.5→0.85) since a single bump in font size alone only reached 50% fill on the first retry.
Re-rendered, re-audited (all CLEAN), rebuilt the candidate, re-ran GATE V directly: **0 BLOCKER, 0
MAJOR**. Re-ran the official `compile.py` — passed cleanly on the first attempt this time. GATE V
re-confirmed directly against the exact compiled file: **0 BLOCKER, 0 MAJOR**.

**Vertical final:** `deliverables/vertical/MultiHeadDisagreement_SaiPranaviJ.mp4` — 2160x3840, 24fps,
h264/aac, **235.875s (5661 frames)** — frame-exact match with the landscape master (confirmed via
`ffprobe -count_frames` on both files independently).

## 2026-12-02 — Deliverable naming, checksum-verified before deleting the slug duplicate

Learned directly from the template's own documented near-miss (deleting a freshly-compiled file
before copying it to the canonical name): for BOTH masters, copied the slug-named `compile.py`
output to the canonical `MultiHeadDisagreement_SaiPranaviJ.mp4` name FIRST, verified the copy's
`sha256sum` matched the source file exactly, and only THEN removed the slug-named duplicate. No
mistake repeated here.

## Confirmed untouched

`mycroft/` (read-only reference) — `git status` before and after this build shows only the same two
pre-existing, unrelated modified `package-lock.json` files in `Goal_Setting_System`/
`Insider_Trading_System`; `regulatory-intel`/`workflow.dev.json` never appears in `git status` at
all. The sibling "work" video's folder (`../2026-12-02-the-alert-that-trusted-the-wrong-score/`) was
listed once to confirm it exists and was never read from or written to otherwise. `brutalist/` was
used read-only (toolkit scripts invoked, nothing inside it edited).
