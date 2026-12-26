# BUILD-LOG — Floor Effects: When a Measurement's Minimum Erases the Category Below It

## 2026-12-23 — Plan, research, and audio lock

Read `brutalist/CLAUDE.md` and the whole `skills/make/ai-explainer/SKILL.md` first, per house rule.
Confirmed the prior STEM video's actual house convention by direct read of
`../2026-12-15-training-serving-skew/beat_sheet.json` and `scenes.py`: `builder: "ai-explainer"`,
`persona: "hai"`, `register: "Pragmatist"`, `voice_kokoro: "af_bella"`, `report_type:
"general-ai-topic-explainer"`, `series: "Humanitarians AI Fellows — Weekly STEM Video"`, and a
10-beat act spine (TITLE/EXEC-SUMMARY/HOOK/FRAMEWORK/WORKED-EXAMPLE/FALSIFIABILITY/REAL-WORLD-NOTE/
SCAFFOLDED-TASK/TAKEAWAY/SIGN-OFF) rendered as self-contained Manim scenes with house helpers
(`PALETTE`, `T()`, `fit()`, `panel()`, `box_around()`, `stat_row()`, `metric_panel()`,
`code_block()`) — not the full Claude-composer-chrome register the `ai-explainer` SKILL.md's
brand-identity sections describe; this fellow's series runs a pared-down, Manim-only house
convention on that builder label, confirmed by direct inspection of the prior episode's actual
`scenes.py` rather than assumed from the skill doc's default brand description. Mirrored this
exactly, including metadata field values, rather than re-deriving the full Claude-brand bookend
machinery.

Also read the companion Work video's folder, `../2026-12-23-the-tier-that-couldnt-exist/`, to
confirm K1's real numbers and framing (it uses the `work-report` builder, a separate schema — not
touched or copied beyond reading its already-public `K1-VERIFICATION.md` reference). Read
`/Users/pranavijs/mycroft/scripts/regulatory-intel/K1-VERIFICATION.md` and the live
`workflow.dev.json` directly before writing any beat.

Researched floor/ceiling effects via live WebSearch/WebFetch (see `FACTCHECK.md`/`SOURCES.md`):
Wikipedia's Floor effect / Ceiling effect (statistics) articles, Utrecht University's Matilda
methodology reference, Koedel & Betts' educational-testing ceiling-effect paper, Duke CEMMT's
2025-12-24 post by Chad Cook PT PhD FAPTA (89,205-patient PROM ceiling-effect example), and Ott et
al.'s 2022 Nature Communications paper on AI benchmark saturation.

`./art scenes "four tier severity distribution bar panel, floor effect code collision, rare vs
impossible demo panel"` returned no library fit (logged as a miss) — confirmed custom Manim was the
right call, matching this fellow's established series convention.

Built a real, reproducible local demo, `verification/floor_effect_demo.py` (seed `20261223`,
N=100,000 per scenario): scenario A (floor==boundary) returns 0/100,000 in the bottom category,
proven for every integer `signal_points` 0–999 by direct exhaustive check (not just the sampled
run); scenario B (the one-number fix, floor<boundary) returns 42,731/100,000; scenario C (merely
rare, p=0.004, uncorrelated with any floor) returns 387/100,000 — the real falsifiability contrast
B05 uses. Output captured verbatim in `verification/demo_output.txt`.

Wrote `beat_sheet.json` (10 beats) mirroring the prior episode's metadata fields exactly where
applicable (voice, persona, register, series, builder, report_type), with NO `metadata.kind:
"fellows"` and NO `metadata.approvals` block, per the explicit instruction that this schema was
tried and rolled back two weeks prior. Confirmed by direct `python3 -c "... 'kind' in
d['metadata'] ..."` check before generating audio.

Generated Kokoro `af_bella` narration via `generate_audio_kokoro.py` — no gate refusal (confirming
the metadata is clean of the retired `kind: "fellows"` schema). Measured durations: B00 (silent,
ffmpeg `anullsrc`) 4.127347s, B01 20.76s, B02 22.34s, B03 20.59s, B04 22.22s, B05 26.42s, B06
25.78s, B07 20.18s, B08 9.07s, B09 1.51s — all written to `actual_duration_s`, ground truth for
every `scenes.py` timing computation below.

## 2026-12-23 — Landscape scenes, first render, and a real variable-naming inaccuracy caught

Wrote `scenes.py` (10 classes), palette/helpers copied verbatim from the sibling STEM reel. Hand-
computed each scene's `self.wait()` arithmetic from the measured durations above (sum of
`run_time=`/explicit `self.wait()` calls, solve for the final wait), with a small (+0.07–0.16s)
deliberate overshoot margin on every beat — downsampling an overshot clip is reliable; upsampling
by less than one frame is not (same house rule as the sibling reel's own BUILD-LOG).

All 10 classes rendered clean on first `manim -qk --fps 24 -r 3840,2160` attempt (no crashes), with
one real bug caught before render: `B06_RealWorldNote`'s `note_card()` helper required a `color`
argument that the three call sites omitted — a `TypeError`, not a slate-worthy defect; fixed by
passing the three cards' colors explicitly and re-rendered.

**A second real defect, a factual-accuracy bug, caught during the FACTCHECK verbatim-accuracy
pass (not by any automated gate):** B04's first draft quoted `calculateBasicUrgency()`'s baseline
line as `let urgencyScore = 5;` — but a direct grep of the live `workflow.dev.json`'s real `jsCode`
showed the actual local variable in that function is `score`, not `urgencyScore` (`let score = 5;
// baseline`); `urgencyScore` is the name of a DIFFERENT function's parameter
(`determineImpactLevel(urgencyScore, ...)`) that receives `calculateBasicUrgency()`'s return value.
Caught before any render by re-reading the primary source directly (not trusting the first draft's
paraphrase), corrected to the real verbatim line, and added a second real line
(`return Math.min(score, 10);`) for both accuracy and canvas fill. See `FACTCHECK.md` #6 for the
full corrected citation.

## 2026-12-23 — GATE V: the documented review-slate burn-in false positive, and four real underfill defects

`./art run` (review slate) reported **BLOCKER 20 / MAJOR 5** on the first pass. Investigated rather
than assumed: all 20 BLOCKERs were `edge-bleed` ("content crosses the title-safe right/top edge"),
uniformly on EVERY beat at both 50%/85% samples — this is the SAME documented review-slate burn-in-
overlay false positive the sibling STEM reel's own BUILD-LOG records (the top-right running
timestamp `drawtext` overlay, added only when `compile.py` runs with `--review`, is itself outside
the title-safe inset — a furniture artifact of the review cut, not a defect in any beat's own
composition). Confirmed by building a true, overlay-free candidate directly from the per-beat
conformed clips (`ffmpeg -f concat` over `clips/concat.txt`, bypassing `--review`) and re-running
`final_frame_check.py` against THAT file: the 20 BLOCKERs vanished entirely, confirming they were
never real.

The **5 MAJOR `underfill`** defects were real (B02 44%/44%, B03 51%, B04 53%/53% — all below the
55% minimum) and were NOT a burn-in artifact. Investigated each:
- **B02**: the beat's final ~65–100% is a sparse "...and it has a name." overlay card, sampled by
  BOTH the 50% and 85% probes — enlarged it substantially (font_size 46→80/68, added a third line
  and top/bottom rules) rather than just trusting the original single small line.
- **B03**: both FLOOR EFFECT/CEILING EFFECT cards scaled up (`cards.scale(1.6)` in the first pass).
- **B04**: the code panel scaled up (`code_rows.scale(1.5)` in the first pass).

Re-rendering with these fixes dropped MAJOR to 0, but a direct re-test against an overlay-free
candidate (built the same way) revealed the FIRST ROUND of fixes OVERCORRECTED: B03/B04 now showed
real `edge-bleed` BLOCKERs (content crossing the left/right safe edge) — the review slate's 0 MAJOR
had masked this, since the uniform burn-in BLOCKER was already failing the gate for every beat
regardless. Root cause, found by inspection: `B03`'s `term_card()` helper did not `fit()` the
header text to the same width cap as the body text, so "CEILING EFFECT" at font_size 28 was already
close to the full safe width BEFORE the 1.6x scale was applied, which then pushed it well past the
edge; `B04`'s `code_block()` helper's `10.8`-wide fit cap, at 1.5x scale, produced a ~16.2-wide
panel against a ~14.2-wide logical frame. Fixed at the ROOT (not by shrinking blindly): added
`fit()` to `term_card()`'s header, reduced the scale factors to more conservative values (`cards.
scale(1.42)`, `code_rows.scale(1.3)` with the `code_block()` fit cap lowered to `9.2`), and
recovered the lost fill area honestly — by adding REAL additional verbatim code content to B04 (see
above) and by tightening B03/B08's vertical buffs — rather than by re-inflating the scale and
risking the same edge-bleed again. Final re-test against the overlay-free candidate: **0 BLOCKER, 0
MAJOR.**

## 2026-12-23 — Vertical build

`./art vertical` scaffolded `vertical/beat_sheet.json` (10 beats, `kind: "vertical"` auto-set by
`shorts.py` — a separate, harmless convention, left as-is per the toolkit's own note; confirmed NO
`metadata.approvals` block was added). It also reset `metadata.aspect` to its own `"16:9"` default,
patched back to `"9:16"` immediately after, matching the sibling reel's own documented behavior.
Kokoro mp3s were copied byte-for-byte from `../mp3/` into `vertical/mp3/` (confirmed identical via
checksum spot-check) — same measured durations, no re-synthesis needed.

`vertical/scenes.py` sets `config.frame_height`/`frame_width` explicitly at import time whenever a
portrait pixel resolution is detected (checked for proactively, per this project's house rule, NOT
discovered as a bug this time — the sibling reel's own BUILD-LOG already documents this exact class
of bug and the fix was applied from the start). All 10 portrait classes rendered clean on first
attempt at `-r 2160,3840`; a direct frame-extraction spot-check (B01, B03, B05, B06) confirmed real
canvas fill, no tiny-island symptom.

`./art run .../vertical --height 3840` (review slate): **BLOCKER 20 / MAJOR 0** on the first
attempt — the same documented burn-in false positive, already 0 MAJOR this time (the landscape
fixes' underlying helper changes — `fit()`'d headers, corrected `term_card()`/`code_block()` caps —
carried over cleanly to the portrait re-layout for B03/B04).

Testing directly against an overlay-free vertical candidate (`ffmpeg -f concat` over
`vertical/clips/concat.txt`) found **MAJOR 7**, NOT visible in the review-slate pass (the burn-in
overlay's own ink had been nudging the measured fill % up just enough to mask them): B02 at a
severe 3% (the vertical B02 overlay had NOT been updated to match the landscape enlargement — a
real miss, fixed by porting the same multi-line, bigger overlay treatment into the portrait file),
B03 at 47% (same header-fit fix applied, scale raised to a portrait-safe level, buffs widened), B08
at 49% (font sizes and buffs enlarged), B09 at 34% (the brand card was genuinely tiny in portrait —
font sizes roughly doubled, a wrapped two-line "explained with / Claude Code" treatment added).
First re-render of all four dropped MAJOR to 1 beat (B09, 51%, just under the 55% floor) —
enlarged B09 further (handle 48→58, body 32/22→40/34/28, buff 0.5→0.65) and re-rendered. Final
re-test against a fresh overlay-free candidate: **0 BLOCKER, 0 MAJOR.**

## 2026-12-23 — True final masters (never the review slate)

Built via `compile.py`'s own true-master path, no `--review` flag, so no burn-in overlay is ever
added and the `.verified.json` sidecar is real, auto-generated by `compile.py` itself from the
actual exported file:

```
python3 runtime/scripts/compile.py <reel>          --height 2160 --out deliverables/landscape
python3 runtime/scripts/compile.py <reel>/vertical --height 3840 --out deliverables/vertical
```

Both commands succeeded on the first true-master attempt after the fixes above (compile.py's own
internal `final_frame_check.py` invocation is part of its exit-0 success path — a command that
completes with a written `.mp4` has already passed GATE V internally). Independently re-verified
both, directly against the real deliverable files (not the internal check alone), via a direct
invocation of `runtime/qc/final_frame_check.py <reel> --mp4 <deliverable> --sheet
clips/_work/resolved-sheet.json`:

- **Landscape** — `deliverables/landscape/FloorEffects_SaiPranaviJ.mp4` — 3840x2160, 24fps, h264/
  aac, **173.291667s**. GATE V on the true clean master: **0 BLOCKER, 0 MAJOR**. sha256:
  `21332c7f4b5df88ad8f1f6dab0dab801bee7c48ee2ced15322406da75bc52087`.
- **Vertical** — `deliverables/vertical/FloorEffects_SaiPranaviJ.mp4` — 2160x3840, 24fps, h264/aac,
  **173.291667s** (identical runtime to the landscape master — all 10 beats kept, no drops, no
  duration cap). GATE V on the true clean master: **0 BLOCKER, 0 MAJOR**. sha256:
  `e018798274969f1606e99cd28d31146d58781b909e10618e85e1bd85de4b1969`.

Both masters originally compiled under their slug-named filenames
(`2026-12-23-floor-effects.mp4` / `2026-12-23-floor-effects-vertical.mp4`); renamed to the
submission-spec filename (`FloorEffects_SaiPranaviJ.mp4`) immediately after, with only the
`.verified.json` sidecar's `output` path string patched to match — every other field (SHA-256,
duration, per-input hashes, timestamp) is exactly what `compile.py` computed, unchanged by the
rename (confirmed: `shasum -a 256` on the renamed file matches the sidecar's recorded `sha256`
exactly, both aspects).

**Distinguishing the two GATE V numbers, explicitly, per this project's build standard:** the
review-slate GATE V pass (`./art run`) always reports BLOCKER 20 on this reel (10 beats × 2 samples)
— a documented, uniform, furniture-only false positive from the review burn-in overlay crossing the
title-safe inset, present on every single beat identically, never a real per-beat defect. The TRUE
FINAL MASTER's GATE V pass (checked directly against each real deliverable file, never the slate)
is the number that counts, and is genuinely **0 BLOCKER / 0 MAJOR** on both aspects.

Nothing in `brutalist/` was modified (toolkit scripts invoked read-only). Nothing in `mycroft/` was
modified (read-only reference; `calculateBasicUrgency()`/`determineImpactLevel()` were read, never
edited, by this build). The sibling Work video's folder
(`../2026-12-23-the-tier-that-couldnt-exist/`) was read only for its already-public
`K1-VERIFICATION.md` cross-reference, never opened as this build's own content.
