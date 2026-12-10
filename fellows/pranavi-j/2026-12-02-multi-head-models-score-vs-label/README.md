# Weekly STEM Video: Multi-Head Models — When the Score and the Label Disagree

**Fellow:** Sai Pranavi J.
**Week ending:** December 2, 2026
**Project manager:** TBD — Shraddha is no longer the PM for this project; replacement being
confirmed with the program (see [HOURS.md](../HOURS.md) and the Dec 2026 Frictional PM reporting
requirement). Update this line once confirmed.
**Presented to PM/group this week:** No.
**Series:** Humanitarians AI Fellows — Weekly STEM Video (`ai-explainer`)
**Source status:** General AI/ML topic explainer, not a report of a live incident. Describes a
well-documented, generic fact about multi-head/multi-signal disagreement qualitatively, backed by
one real, reproducible local demo over a from-scratch toy dataset. Names one real, ALREADY-FIXED bug
(H1, found and fixed this week) in a reference project's regulatory-intelligence alert pipeline as
an honest, historical illustration — confirmed by direct source read, never a live bug report. See
`FACTCHECK.md` and `SOURCES.md`.

## Watch

- Landscape (4K 16:9): `deliverables/landscape/MultiHeadDisagreement_SaiPranaviJ.mp4` — [Drive folder](https://drive.google.com/drive/folders/1elFtUx4rux-prTe-vWs-Oq8YOqTxd7Lx)
- Vertical (4K 9:16): `deliverables/vertical/MultiHeadDisagreement_SaiPranaviJ.mp4` — [Drive folder](https://drive.google.com/drive/folders/1s4FEiLi3j7Ft12mcgAW5JORYoVnYdAq9)

This video teaches a reusable 3-question test — **Name the Constraint / Trace the Logic / Gate on
Both** — for reasoning about multi-head models and multi-signal systems: a system (classical
rule-based, or a real multi-task ML model with two output heads — e.g. a regression head predicting
a continuous severity score and a classification head predicting a discrete category) that produces
two outputs over the same input which are correlated in the training/design data but not
mathematically constrained to agree. The framework is taught in full before any example, walked
through a worked example (a 20-item toy dataset and two independent scoring functions, demonstrated
with a real, reproducible local run — not a hypothetical), stress-tested against a falsifiability
case where the identical toy dataset does NOT silently drop the severe edge cases because the gate
checks both signals instead of trusting one, tied to a real, already-fixed bug found this week in a
reference project's actual alert-gating logic, and closed with a concrete audit task the viewer can
run today against any two-signal system they already maintain.

## What this covers (and what it deliberately leaves out)

Covered: a hook showing a generic "one input, two heads" panel, posing the video's real question —
correlated, or actually constrained? — with an on-screen disambiguation tag against the two most
topically-adjacent videos in this series (B02); all 3 tests shown together, before any example
(B03); a worked example (B04) where a numeric-only gate (score > 6, H1's own real gate shape) looks
fine on 14 ordinary items but silently misses all 6 constructed edge-case items (the category reads
Critical/High while the score stays at baseline), tagged "LOOKS CORRELATED — ISN'T CONSTRAINED"; a
falsifiability case (B05) using the SAME real demo's second analysis pass, where the gate checks
both signals and catches everything with zero newly excluded, tagged "GATED ON BOTH — NOTHING
MISSED"; a real-world note (B06) naming and verbatim-quoting a reference project's actual,
already-fixed alert-gate JSON as an honest, historical illustration, not a live bug report; a
concrete audit task distinct from the framework card (B07); and a closing takeaway.

Deliberately left out: this is not a report of any ongoing engineering work — the real-world tie-in
(H1) was found and fixed by a separate engineering pass this week, documented in full in a SEPARATE
sibling "work" video this week (`../2026-12-02-the-alert-that-trusted-the-wrong-score/`, not touched
by this build); this STEM video uses H1 only as one named, generic, already-fixed illustration of a
general, reusable lesson. The only quantified figures anywhere in this video come from this build's
own real, reproducible local demo (`verification/`) and from `H1-VERIFICATION.md`'s own real,
already-published numbers — never a fabricated statistic. This is also a distinct topic from
fourteen adjacent, already-covered videos in this series — see `FACTCHECK.md`/`SOURCES.md` for the
full list, including explicit disambiguation against the two closest: the calibration video
(`2026-10-21-calibration-why-confidence-isnt-accuracy`, whether a SINGLE model's stated confidence
matches its own accuracy rate — a different question from two separate signals disagreeing with each
other) and the Goodhart's Law video (`2026-11-04-goodharts-law-proxy-metrics`, a proxy metric
breaking down specifically UNDER OPTIMIZATION PRESSURE — this video's mechanism has no adversary and
no optimization pressure at all).

## Real, reproducible evidence (not hypothetical numbers)

`verification/multihead_disagreement_demo.py` (output captured verbatim in
`verification/demo_output.txt` from a real run on 2026-12-02) defines two small, independent,
deterministic functions — `urgency_score()` (a numeric signal built from a narrow keyword list) and
`impact_level()` (a categorical signal built from a broader keyword list) — over a 20-item toy
dataset (14 ordinary items + 6 constructed edge-case items), mirroring the general shape of H1's own
real root cause. Real measured results: the two signals agree on 14/20 items (70%), but a
numeric-only gate (`score > 6`) misses all 6 constructed edge-case items (score stuck at baseline 5,
category Critical/High) while a gate-on-both version catches everything the old gate caught plus all
6 edge cases, with 0 newly excluded — a strict widening. See `verification/demo_output.txt` for the
full real output and `FRICTIONAL.md` for how this evidence was found and verified, including one
honest piece of friction (two constructed edge-case items initially tripped the narrow keyword list
too via substrings inside other words, fixed by rewording them and re-running).

## Production state

- Plan: **approved (Gate P)** — signed 2026-12-02
- Fact-check gate: **resolved** — see `FACTCHECK.md`
- Narration approval: **approved** — Kokoro `af_bella`, cleared 2026-12-02
- Voice: **Bella (`af_bella`)** — persistent for this fellow's whole series
- Previz: **complete** — 10/10 beats real Manim, no slates, both aspects, real pixel-true layout
  audit clean (0 errors/0 warnings) on all 20 classes combined
- Final render — **16:9 landscape:** `MultiHeadDisagreement_SaiPranaviJ.mp4` — **3840x2160, 24fps,
  h264/aac, 235.875s (5661 frames)**. GATE V on the true clean master (verified directly, not a
  review slate): **0 BLOCKER, 0 MAJOR.**
- Final render — **9:16 vertical (full-length, native portrait, not a Shorts cut):**
  `MultiHeadDisagreement_SaiPranaviJ.mp4` — **2160x3840, 24fps, h264/aac, 235.875s (5661 frames)** —
  frame-exact match with the landscape master (not just matching rounded seconds), all 10 beats
  kept, no drops, no duration cap. GATE V on the true clean master (verified directly, not a review
  slate): **0 BLOCKER, 0 MAJOR.**
- Publishing: **ready for review, not authorized** — masters stay in this folder only; requires
  fellow/PM sign-off per `brutalist/docs/FELLOWS-SUBMISSION.md`. Drive links:
  [landscape](https://drive.google.com/drive/folders/1elFtUx4rux-prTe-vWs-Oq8YOqTxd7Lx) /
  [vertical](https://drive.google.com/drive/folders/1s4FEiLi3j7Ft12mcgAW5JORYoVnYdAq9)

## Built under the toolkit's official submission spec

Built under `brutalist/docs/FELLOWS-SUBMISSION.md` (effective 2026-09-07): `ProjectName_VolunteerName.mp4`
naming (no date/aspect suffix), separate `deliverables/landscape/` and `deliverables/vertical/`
folders, and a true full-length 4K 2160x3840 vertical companion built via `./art vertical` (not a
Shorts-style cut) — every beat, no cuts, no added endcard.

## Useful project files

- `BEAT-SHEET.md` — the narrative beat sheet as drafted and approved (Gate P), including the
  explicit disambiguation against calibration and Goodhart's Law
- `beat_sheet.json` / `vertical/beat_sheet.json` — the same plan in the pipeline's structured
  schema, both aspects
- `FACTCHECK.md` — claim-level review confirming the mechanism, worked example, falsifiability
  case, the real-world note's accuracy, and the distinctness review
- `SOURCES.md` — claim → source mapping
- `SHOTLIST.md` / `PROMPTS.md` — beat-by-beat medium/timing table and pantry/asset status (no
  pantry assets needed — all Manim)
- `scenes.py` / `vertical/scenes.py` — the Manim source for both aspects
- `verification/multihead_disagreement_demo.py` / `verification/demo_output.txt` — the real,
  reproducible local demo and its captured real output, backing this video's one quantified claim
- `BUILD-LOG.md` — dated build decisions, bugs found and fixed, and gate history
- `FRICTIONAL.md` — contemporaneous build log of what resisted and what Claude contributed
- `STATUS.md` / `ToDo.md` — per-beat fill ledger; nothing outstanding

## A note on the two Project 29 videos this week

This fellow shipped a second, separate video this week covering the SAME underlying bug (H1) in full
engineering detail: `../2026-12-02-the-alert-that-trusted-the-wrong-score/` (the "work" video). This
STEM video and that work video are deliberately different documents serving different purposes —
this one teaches the general, reusable lesson (multi-head/multi-signal disagreement) using H1 as one
honest, named illustration among several; the work video reports the actual engineering fix. This
build never read from or wrote to that sibling video's folder.
