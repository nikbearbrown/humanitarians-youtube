# BUILD-LOG — Shotgun Surgery: When One Concept Hides in Two Places

## 2027-01-01 — Plan, research, and audio lock

Read `brutalist/CLAUDE.md` and the whole `skills/make/ai-explainer/SKILL.md` first, per house rule.
Confirmed the prior STEM video's actual house convention by direct read of
`../2026-12-23-floor-effects/beat_sheet.json` and `scenes.py`: `builder: "ai-explainer"`, `persona:
"hai"`, `register: "Pragmatist"`, `voice_kokoro: "af_bella"`, `report_type:
"general-ai-topic-explainer"`, `series: "Humanitarians AI Fellows — Weekly STEM Video"`, and a
10-beat act spine (TITLE/EXEC-SUMMARY/HOOK/FRAMEWORK/WORKED-EXAMPLE/FALSIFIABILITY/REAL-WORLD-NOTE/
SCAFFOLDED-TASK/TAKEAWAY/SIGN-OFF) rendered as self-contained Manim scenes with house helpers
(`PALETTE`, `T()`, `fit()`, `panel()`, `box_around()`, `stat_row()`, `metric_panel()`,
`code_block()`). Mirrored this exactly, including metadata field values, rather than re-deriving
full Claude-brand bookend machinery the `ai-explainer` SKILL.md's default doctrine describes.

Confirmed this week's separate companion Work video already exists at
`../2027-01-01-the-score-that-didnt-get-the-memo/` — read only its `beat_sheet.json` metadata
(`builder: "work-report"`, `report_type: "weekly-work-report"` — a different schema), confirming it
is the sibling Work video, not a wrong attempt at this one. Left it completely untouched beyond
that one metadata read.

Read `/Users/pranavijs/mycroft/scripts/regulatory-intel/L1-VERIFICATION.md` directly before writing
any beat. Researched Shotgun Surgery / Divergent Change via live WebSearch/WebFetch (see
`FACTCHECK.md`/`SOURCES.md`): Wikipedia's "Code smell" article (Fowler 1999 origin), Refactoring.Guru
and SourceMaking's "Shotgun Surgery" catalog entries (definition, Divergent Change pairing, Move
Method/Move Field/Inline Class remedy), Olbrich, Cruzes, Basili & Zazworka's ESEM 2009 empirical
maintenance-impact study, and Palomba, Bavota, Di Penta, Oliveto, Poshyvanyk & De Lucia's IEEE TSE
2015 history-based detection study (HIST). Two of these references' own full PDFs could not be
independently re-fetched this session (one had no stable open PDF link; the other returned HTTP 403)
— flagged honestly in `FACTCHECK.md` #6 rather than silently treated as fully re-read.

`./art scenes "two keyword lists comparison, code collision panel, broad vs narrow list divergence
demo"` returned no library fit (logged as a miss) — confirmed custom Manim was the right call,
matching this fellow's established series convention.

Built a real, reproducible local demo, `verification/shotgun_surgery_demo.py` (seed `20270101`,
N=200 per scenario): Scenario A (shotgun surgery — one concept, two independent copies) shows
100%/100% divergence (tag flips correctly, score silently doesn't) with 0 crashes when a new
phrasing is added to only the authoritative list; Scenario B (the consolidated fix) shows 0%
divergence on the identical edit; Scenario C (two unrelated concepts that merely share a number
today) correctly shows 0% required propagation — the contrast B05 uses to separate "same concept,
scattered" from "code that merely looks similar." Output captured verbatim in
`verification/demo_output.txt`.

Wrote `beat_sheet.json` (10 beats) mirroring the prior episode's metadata fields exactly where
applicable (voice, persona, register, series, builder, report_type), with NO `metadata.kind:
"fellows"` and NO `metadata.approvals` block. Confirmed by a `generate_audio_kokoro.py --dry-run`
pass with no gate refusal before generating real audio.

Generated Kokoro `af_bella` narration via `generate_audio_kokoro.py` — no gate refusal. Measured
durations: B00 (silent, ffmpeg `anullsrc`) 4.056s, B01 21.02s, B02 24.22s, B03 25.66s, B04 24.05s,
B05 28.51s, B06 29.28s, B07 18.67s, B08 11.50s, B09 1.51s — all written to `actual_duration_s`,
ground truth for every `scenes.py` timing computation below. Total runtime 188.666667s.

## 2027-01-01 — Landscape scenes, a real GATE B layout bug found and fixed at the root

Wrote `scenes.py` (10 classes), palette/helpers copied verbatim from the sibling STEM reel.
Hand-computed each scene's `self.wait()` arithmetic from the measured durations above.

All 10 classes rendered without crashing, but **GATE B (the pre-GATE-V layout audit,
`manim_layout_audit.py`) caught a real, genuine text-on-text overlap in B05** on the first full
`./art run` attempt: `title.to_edge(UP, buff=0.65)` placed the title's own bottom edge LOWER than
`top_rule.to_edge(UP, buff=0.5)` (a smaller buff puts an object CLOSER to the frame's top edge, so
the rule ended up ABOVE the title, not below it as a divider) — and `panel_label.next_to(top_rule,
DOWN, buff=0.35)` was then positioned relative to the rule, landing squarely inside the title's own
vertical span (a measured 93% bounding-box overlap). Verified this was real (not a GATE B false
alarm) by constructing the exact mobjects in a standalone Python/Manim probe outside the render
pipeline and printing their y-extents directly — confirmed a genuine ~0.3-unit overlap, not an
audit quirk. **This exact `title.to_edge(UP, ...)` / `top_rule.to_edge(UP, smaller buff)` /
`next_to(top_rule, DOWN, ...)` pattern turned out to be copied verbatim from the sibling
`floor-effects` reel's own B04/B05 scenes** — a latent bug in the reference pattern this build was
told to mirror, not something introduced fresh here; floor-effects' own build apparently never hit
it (confirmed the same numbers DO overlap there too, via the same standalone probe against its
exact text) — its GATE B pass for that beat simply never sampled a frame that triggered it. Fixed
at the root for this build's B04 and B05: `top_rule.next_to(title, DOWN, buff=0.25)` instead of a
second independent `to_edge(UP, ...)` call, which is robust to title height regardless of exact
text content. B04 had not yet failed any gate but shared the identical risky pattern, so it was
fixed and re-rendered proactively rather than left as a ticking GATE-B risk. `vertical/scenes.py`
was written using the safer `next_to(title_block, DOWN, ...)` idiom from the start, so it never hit
this class of bug.

A second, independent real defect, caught by GATE V's `final_frame_check.py` run directly against a
true overlay-free candidate (see below): **B03's two term cards, scaled `1.42`×, measured 13.58
units wide against the frame's ±6.3 safe half-width (12.6 total)** — a real edge-bleed, not a false
positive (confirmed by constructing the exact card geometry in a standalone probe and measuring its
width directly: 9.56 unscaled × 1.42 = 13.58 > 12.6). The identical `1.42` scale factor is also
copied verbatim from the sibling `floor-effects` B03 scene, where its own body text happened to be
narrower (8.66 unscaled × 1.42 = 12.29, just barely under the 12.6 cap) — this build's body text
(longer lines: "too many responsibilities in one place.", etc.) pushed the same scale factor over
the edge. Fixed by reducing the scale to `1.25` (11.95 wide, safe margin ~0.65), re-rendered, and
re-verified clean.

## 2027-01-01 — GATE V: the documented review-slate burn-in false positive, landscape clean

`./art run` (review slate) reported **BLOCKER 20 / MAJOR 0** on every attempt on this reel — the
same documented, uniform, every-beat, both-samples `edge-bleed` pattern this fellow's sibling
`floor-effects` reel's own BUILD-LOG records (the top-right running-timestamp `drawtext` overlay,
added only by `compile.py --review`, itself sits outside the title-safe inset — a furniture
artifact of the review cut, not a defect in any beat's own composition). Confirmed by building a
true, overlay-free candidate directly from the per-beat conformed clips (`ffmpeg -f concat` over
`clips/concat.txt`, bypassing `--review`) and re-running `final_frame_check.py` against THAT file
directly: **0 BLOCKER, 0 MAJOR** once the real B03/B04/B05 defects above were fixed — the first
overlay-free test (before the B03 scale fix) caught a real **2 BLOCKER** (`edge-bleed`, B03 only,
both samples) that the review slate's own 20-BLOCKER noise had been masking entirely. Final
overlay-free re-test, after the B03 fix: **0 BLOCKER, 0 MAJOR.**

## 2027-01-01 — Vertical build

`./art vertical` scaffolded `vertical/beat_sheet.json` (10 beats, `kind: "vertical"` auto-set by
`shorts.py` — a separate, harmless convention, left as-is; confirmed NO `metadata.approvals` block
was added) and copied this fellow's `vertical/` paperwork set (`FACTCHECK.md`, `PROMPTS.md`,
`SHOTLIST.md`) verbatim from the top-level files. It also reset `metadata.aspect` to its own
`"16:9"` default, patched back to `"9:16"` immediately after. Kokoro mp3s were copied byte-for-byte
from `../mp3/` into `vertical/mp3/` (confirmed identical via `shasum -a 256` spot-check on B00, B01,
B05, B09) — same measured durations, no re-synthesis needed.

`vertical/scenes.py` (already written before `./art vertical` was run) sets
`config.frame_height`/`frame_width` explicitly at import time whenever a portrait pixel resolution
is detected — checked for proactively per this project's house rule, matching the sibling reel's
documented fix from the start.

First `./art run .../vertical --height 3840` attempt hit a real **GATE B (strict) layout warning on
B02**: the title-block text (`title_block.to_edge(UP, buff=0.48)`) crossed the safe top edge by
0.12 units (measured directly: top y = 3.52 against a ±3.4 safe half-height). This was NOT copied
from floor-effects (that reel used the same portrait buff values on shorter single-purpose titles
that happened to fit) — the fix was to increase every 2-line `title_block.to_edge(UP, ...)` buff
from `0.46–0.48` to `0.65` across B02/B03/B04/B05/B06 (confirmed safe via a standalone Python/Manim
probe before editing: top y = 3.35 at buff 0.65, comfortably under the 3.4 limit). Re-rendering
surfaced two FURTHER real, independent layout issues, each fixed and independently re-verified
before moving on, rather than assumed fixed by analogy:

- **B03 bottom-edge overflow** (citation block pushed past the bottom safe edge once the title
  moved down 0.17 units) — fixed by tightening the title→cards and cards→citation buffs (0.35→0.12)
  and the inter-card buff (0.4→0.2), re-verified via probe: citation bottom at -3.16, safely inside
  -3.4.
- **B05 bottom-edge overflow** (`closing_block.to_edge(DOWN, buff=0.48)` placed its bottom edge at
  -3.52, past the -3.4 limit) — fixed by raising the buff to 0.65 (and, preemptively, the same
  buff on B06's and B07's analogous standalone closing lines, which were at 0.46 and 0.55
  respectively — both independently confirmed to be over or within 0.05 of the same limit via the
  same probe method, fixed before they could fail their own GATE B pass).
- **B06 horizontal edge-bleed, borderline** (note-card rows measured exactly at the ±1.95 safe
  half-width boundary, 0 margin) — fixed by capping `head_t`/`body_t` `fit()` widths explicitly
  (2.9/3.25 instead of the default 3.4 cap) rather than just shrinking fonts, confirmed via probe
  (right edge at 1.925, margin 0.025).
- **B06 underfill MAJOR** (51%, then 54%, against the 55% minimum) surfaced ONLY once the
  horizontal fix above was applied and GATE V was re-run against a true overlay-free candidate —
  the narrower `fit()` caps that fixed the edge-bleed had shrunk the visible content below the fill
  floor. Fixed honestly (not by re-inflating width past the safe edge): increased font sizes
  (15→17 head, 12→13 body), badge size (0.34→0.42), and — most of the gained area — vertical
  spacing (intra-card 0.12→0.22, inter-card 0.3→0.55), all re-verified via the same standalone
  probe to confirm both the x-margin (0.025) and the new y-extents stayed inside the safe area
  before re-rendering. Final overlay-free re-test: **0 BLOCKER, 0 MAJOR.**

`./art run .../vertical --height 3840` (review slate) after all fixes: **BLOCKER 20 / MAJOR 0** —
the same documented burn-in false positive, now 0 MAJOR. Direct test against an overlay-free
vertical candidate (`ffmpeg -f concat` over `vertical/clips/concat.txt`): **0 BLOCKER, 0 MAJOR.**

## 2027-01-01 — True final masters (never the review slate)

Built via `compile.py`'s own true-master path, no `--review` flag, so no burn-in overlay is ever
added and the `.verified.json` sidecar is real, auto-generated by `compile.py` itself from the
actual exported file:

```
python3 runtime/scripts/compile.py <reel>          --height 2160 --out deliverables/landscape
python3 runtime/scripts/compile.py <reel>/vertical --height 3840 --out deliverables/vertical
```

Both commands succeeded on the first true-master attempt after the fixes above. Independently
re-verified both, directly against the real deliverable files (not the internal check alone), via a
direct invocation of `runtime/qc/final_frame_check.py <reel>[/vertical] --mp4 <deliverable>`:

- **Landscape** — `deliverables/landscape/ShotgunSurgery_SaiPranaviJ.mp4` — 3840x2160, 24fps, h264/
  aac, **188.666667s**. GATE V on the true clean master: **0 BLOCKER, 0 MAJOR**. sha256:
  `a0ea5e32d255995c53efa7ff1e1986244e362e4f9de72dc8757fa24c79ec6656`.
- **Vertical** — `deliverables/vertical/ShotgunSurgery_SaiPranaviJ.mp4` — 2160x3840, 24fps, h264/aac,
  **188.666667s** (identical runtime to the landscape master — all 10 beats kept, no drops, no
  duration cap). GATE V on the true clean master: **0 BLOCKER, 0 MAJOR**. sha256:
  `8f18b3be972e310466ec052d373bbac800ed804a37c9285e9578bb466b7794c2`.

Both masters originally compiled under their slug-named filenames
(`2027-01-01-shotgun-surgery.mp4` / `2027-01-01-shotgun-surgery-vertical.mp4`); renamed to the
submission-spec filename (`ShotgunSurgery_SaiPranaviJ.mp4`) immediately after, with only the
`.verified.json` sidecar's `output` path string patched to match — every other field (SHA-256,
duration, per-input hashes, timestamp) is exactly what `compile.py` computed, unchanged by the
rename (confirmed: `shasum -a 256` on the renamed file matches the sidecar's recorded `sha256`
exactly, both aspects — shown above).

**Distinguishing the two GATE V numbers, explicitly, per this project's build standard:** the
review-slate GATE V pass (`./art run`) always reports BLOCKER 20 on this reel (10 beats × 2
samples) — a documented, uniform, furniture-only false positive from the review burn-in overlay
crossing the title-safe inset, present on every single beat identically, never a real per-beat
defect. The TRUE FINAL MASTER's GATE V pass (checked directly against each real deliverable file,
never the slate) is the number that counts, and is genuinely **0 BLOCKER / 0 MAJOR** on both
aspects.

Nothing in `brutalist/` was modified (toolkit scripts invoked read-only). Nothing in `mycroft/` was
modified (read-only reference; `extractKeywords()`/`calculateBasicUrgency()` were read, never
edited, by this build). The sibling Work video's folder
(`../2027-01-01-the-score-that-didnt-get-the-memo/`) was read only for its already-public metadata
cross-reference, never opened as this build's own content.
