# BUILD-LOG — insider-signals-scoring/vertical

Portrait 9:16 companion, 12 beats, review cut
`insider-signals-scoring-vertical-slate.mp4` (65.71 s, 1216 × 2160 review
compile, SHA-256 `a74245cf…645b6b19`), built 2026-12-06 with `./art vertical`
then `./art run`. Same narration and audio as the 16:9 reel
(`mp3/timings.json` copied from the parent; `shorts.py` doesn't copy it;
`actual_duration_s` synced). No toolkit edits. **Review cut only: `./art final`
not run. Not committed.** Toolkit state and data: see `../BUILD-LOG.md`.

## What changed from the 16:9 sheet

| Beats | Portrait handling | Why |
|---|---|---|
| B00, B10 | `ClaudeComposerAsk916`, largeText, `runningText: ""`, `modelLabel: "Claude"` | insider-buying-noise pattern |
| B06, B08, B09 | `FormBCard916`, `icon: "BOX"` on every item | FormBCard916 crashes without icons |
| B01–B05, B07 | native portrait Manim in `scenes.py` (frame 4.5 × 8, safe ±1.95 × ±3.4, labels ≥ size 32) | no portrait Remotion equivalents |
| B11 | Manim `B11_OutroCard` replaces `OutroSeries` (no `OutroSeries916`) | same text as landscape |

Portrait-only text changes (numbers unchanged):

| Beat | 16:9 | 9:16 |
|---|---|---|
| B02 | "Earlier filters (Rules 1–4, 10)", "Fund issuers (Rule 12)"; footer on one line | "Earlier filters", "Fund issuers"; note and footer on two lines each |
| B03 | horizontal timeline; "One company's filings, by date · Illustration"; "Joint filers count as one insider" | time runs down a vertical axis; "Illustration"; "Joint filers / count once"; "Insider C / outside window" |
| B04 | role and size tables side by side; example under both | tables stacked; for the last ~1.8 s the size table gives way to the example "3 × 2 + 2 × 1 = 8 / CEO $250k + director $50k / Illustration, not a real cluster" |
| B05 | "All 4,341 clusters, ranked by score"; one-line equations | "4,341 clusters, by score"; ⌈0.9 × 4,341⌉ on two lines; "T_strong = 12" with "score at rank 3,907" beneath |
| B07 | single-line SKIP and by-period lines | stacked on three lines each |

## Gate results

| Gate | Result |
|---|---|
| A | B04 ERROR "shapes never change" (pre-checked in scratch) → header underlines passed straight to `play()`. Then warnings only (B01 text-only) |
| W | pass, all seven scenes |
| B (strict) | B02 title above the safe top (y 3.42) → title size 40 at 3.05; then title/row overlap, note/footer overlap, "−12,600" on the box line → rows re-spaced, numbers moved to the label line, "Fund issuers (Rule 12)" → "Fund issuers". B03 "Joint filers" on Insider B's stack → moved between B and C. B05 caption/marker and note/limitation overlaps → re-spaced. Then CLEAN, all seven |
| Measured, not gate-caught | Bounding boxes measured with real Manim before the last render: B04 example 4.3 wide, B03 d₀ formula 3.94 wide, B07 equation at the edge and SKIP/by-period touching, B02 box 0.02 past the right edge, B02 fund bar touching the box → all fitted / re-spaced; re-measured inside ±1.95 |
| T | **PASS, 12/12** (min text-run 104 px vs 72 px portrait floor) |
| V on the review cut | 24 BLOCKER, all `edge-bleed` top/bottom from the review burn-ins (timecode and beat label are wider than the checker's exclusion zones in portrait; same false positive as the earlier verticals). Kept as `_qc/REPORT-review-cut-burnins.md` (also `_qc/REPORT.md`) |
| V strict on a scratch concat of `clips/*.mp4` | **24 frames, 0 MAJOR, 2 BLOCKER: B00_50 and B00_85 `edge-bleed` right/bottom** (`_qc/REPORT-clean-clips.md`). Diagnosis below |

### The B00 BLOCKER is the compile pad strip, not scene content

Same cause as insider-buying-noise/vertical B06/B08. The review compile
scales 2160 × 3840 to 1215 × 2160 and pads to 1216 with `0xF3EBDD`; the 2-px
column at x = 1214–1215 reads (243, 235, 218) after x264, 30 from the
checker's background (248, 248, 248) against a threshold of 28. Using the
checker's own `_background` / `_ink_mask` / `_safe_for` on B00_50: the only ink
right of the safe edge is that column (4,040 px, x = 1214–1215) and the only
ink below it is the same column (214 px). Diagnostic only, not a pass: with
the column replaced by its neighbour, both frames return 0 BLOCKER / 0 MAJOR.
In the earlier reel, a `--height 3840` final has no padding and passed. The fix
(pad colour or an even scaled width) is in `compile.py`, a toolkit change; not made.

### The B00 AI-narration caption sits outside title-safe (open)

The clean-clip check cannot see the `channel_title` caption (compile adds it
after the clips). Measured from `compile.make_channel_title_png` + its overlay
position: 9:16 review cut caption y 2052–2120 vs safe bottom 2052; 9:16 final
(3840 tall) caption y 3685–3800 vs safe bottom 3648, x 430–1730 of 2160. It
also overlaps the beat-label burn-in on this review cut (review-only). Likely
consequence: a 9:16 `./art final` would flag B00 bottom edge-bleed on the
caption's right part (x > 60%, outside the checker's burn-in exclusion). Not
fixed: needs a decision (see `../BUILD-LOG.md`).

Eye check: frames at 15/50/85% of every beat from the clean-clip concat, read
on a contact sheet (`_qc/eye/sheet.png`), plus B02 at 85% after its last fix.
All text legible and inside the frame; numbers identical to 16:9; no
terracotta text.

## B11 in-scene disclosure (Gomathy's decision)

`B11_OutroCard` now carries "Narration: AI voice / (Kokoro)" (two lines,
32 pt, SOFT) at y −3.20…−2.40, inside safe ±3.4; underline at −2.09 clears it.
Only B11 re-rendered. GATE B pass; GATE T PASS (B11 min text-run 98 px ≥ 72 px).
GATE V on the review cut: 24 BLOCKER, all the known burn-in false positive
(`_qc/REPORT-review-cut-burnins.md`). On the clean-clip concat: 2 BLOCKER, B00_50
and B00_85 only, the known compile pad strip (`_qc/REPORT-clean-clips.md`);
B11 clean. Eye check at 64.6 s: disclosure legible, inside the frame.
Review cut `insider-signals-scoring-vertical-slate.mp4` 65.71 s,
sha256 1f67cb95cbe2b15d…

## Final (9:16, --height 3840): REFUSED on the B00 compile caption, held for Gomathy

`./art final vertical --height 3840` ran twice; both times compile's built-in GATE V
refused the candidate: 2 BLOCKER, B00_50 and B00_85, `edge-bleed` bottom only
(`_qc/REPORT-final.md`). Cause: the "Narration: AI voice (Kokoro)" compile caption.
Evidence: the rebuilt 2160 × 3840 clips have no ink below the title-safe bottom
(B00 ink bbox y 405–3571, safe bottom 3648; x 172–2017, inside 2052, so the old pad
strip is gone at this width); the caption is the only overlay compile adds to B00,
and on the review cut its right part lies outside the burn-in exclusion. No file
written to `vertical/InsiderSignalsScoring_GomathyS.mp4`. Nothing changed, per instruction.

## Caption removed; disclosure on B01 + B11; final written (Gomathy's decision, option 2)

The refusal above is resolved. `metadata.channel_title` removed from this sheet;
`B01_HesitantWriter` shows "Narration: AI voice / (Kokoro)" (32 pt, SOFT, y ≈ −2.8,
same as B11) for the whole beat. Only B01 re-rendered; layout audit CLEAN; review cut
recompiled (GATE V 24 BLOCKER = the known burn-in false positive). Eye check at 12.0 s:
legible, inside safe, clear of the typed lines.
`./art final --height 3840`: GATE T PASS; built-in GATE V passed; strict GATE V on the
master 24 frames, BLOCKER 0, MAJOR 0 (`_qc/REPORT-final.md`). B00 checked by eye: no caption.
`vertical/InsiderSignalsScoring_GomathyS.mp4` 2160 × 3840, 65.708 s,
sha256 522be1e816a70b00a97b1f3fdacfdf2e21bb0a3ac39b299dbb44b521c2af4f18.
