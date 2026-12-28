# Weekly STEM Video: Duplicated Gates — When the Same Rule Lives in Two Places

**Fellow:** Sai Pranavi J.
**Week ending:** December 7, 2026
**Project manager:** TBD — Shraddha is no longer the PM for this project; replacement still being
confirmed with the program as of 2026-12-07.
**Presented to PM/group this week:** No.
**Series:** Humanitarians AI Fellows — Weekly STEM Video (`ai-explainer`)
**Source status:** General software-engineering/AI-pipeline topic explainer, not a report of a live
incident. Describes a well-documented, generic fact about duplicated-logic drift (the "shotgun
surgery" code smell, applied to a data/ML pipeline) qualitatively, backed by one real, reproducible
local demo over a from-scratch toy dataset. Names one real, ALREADY-FIXED bug (I1, found and fixed
today) in a reference project's regulatory-intelligence alert pipeline as an honest, historical
illustration — confirmed by direct source read, never a live bug report. See `FACTCHECK.md` and
`SOURCES.md`.

## Watch

- Landscape (4K 16:9): `deliverables/landscape/DuplicatedGates_SaiPranaviJ.mp4` — [Drive folder](https://drive.google.com/drive/folders/1CEOHpGbRn3Emcw7lTBi6FmzmsYSFRqjT)
- Vertical (4K 9:16): `deliverables/vertical/DuplicatedGates_SaiPranaviJ.mp4` — [Drive folder](https://drive.google.com/drive/folders/1s8a8j_KtHv4FvPiCOncJYgLw34aBBswA)

This video teaches a reusable 3-question test — **Name the Rule / Count the Copies / Collapse to One
Source** — for reasoning about any system where the same business rule or invariant must be checked
in more than one place (two pipeline stages, two services, two functions): encoding it as two
separate, independently-maintained copies of the same condition creates a synchronization hazard,
because nothing forces the copies to stay equal. The framework is taught in full before any example,
walked through a worked example (a 20-item toy dataset and two gate functions meant to encode one
rule, demonstrated with a real, reproducible local run — not a hypothetical), stress-tested against a
falsifiability case where the identical toy dataset does NOT drift because both gates call one shared
predicate function instead of each carrying their own literal copy, tied to a real, already-fixed bug
found today in a reference project's actual alert-gating pipeline, and closed with a concrete audit
task the viewer can run today against any system they already maintain where a rule might be checked
more than once.

## What this covers (and what it deliberately leaves out)

Covered: a hook showing a generic "one rule, two copies" panel, posing the video's real question —
the same rule, or just two copies that match today? — with an on-screen disambiguation tag against
last week's topically-adjacent video (B02); all 3 tests shown together, before any example (B03); a
worked example (B04) where two gates meant to encode the identical rule — one updated to the current
business definition, one left as a stale, separate copy of the old definition (I1's own real gate
shape) — agree on 14 ordinary items but silently diverge on all 6 constructed edge-case items (the
item alerts, but is never reviewed), tagged "AGREES TODAY — NOT THE SAME COPY"; a falsifiability case
(B05) using the SAME real demo's second analysis pass, where both gates call one shared predicate
function and the gap drops to 0/20 — not a re-match, a structural guarantee — tagged "ONE SOURCE —
CANNOT DRIFT"; a real-world note (B06) naming and verbatim-quoting a reference project's actual,
already-fixed gate-condition JS as an honest, historical illustration, not a live bug report; a
concrete audit task distinct from the framework card (B07); and a closing takeaway.

Deliberately left out: this is not a report of any ongoing engineering work — the real-world tie-in
(I1) was found and fixed by a separate engineering pass today, documented in full in a SEPARATE
sibling "work" video this week (`../2026-12-07-the-review-that-never-got-the-memo/`, not touched by
this build); this STEM video uses I1 only as one named, generic, already-fixed illustration of a
general, reusable lesson. The only quantified figures anywhere in this video come from this build's
own real, reproducible local demo (`verification/`) and from `I1-VERIFICATION.md`'s own real,
already-published numbers — never a fabricated statistic. This is also a distinct topic from sixteen
adjacent, already-covered videos in this series — see `FACTCHECK.md`/`SOURCES.md` for the full list,
including explicit disambiguation against the single most topically adjacent one: last week's
multi-head-models video (`2026-12-02-multi-head-models-score-vs-label`, TWO INDEPENDENTLY-COMPUTED
signals over the same input that were never meant to be identical, only correlated — a different
question from this week's ONE conceptual rule that was duplicated into two copies that WERE meant to
stay identical and drifted apart because nothing enforced that identity).

## Real, reproducible evidence (not hypothetical numbers)

`verification/duplicated_gates_demo.py` (output captured verbatim in `verification/demo_output.txt`
from a real run on 2026-12-07) defines two small, independent, deterministic signal functions —
`urgency_score()` (a numeric signal built from a narrow keyword list) and `impact_level()` (a
categorical signal built from a broader keyword list) — and two pairs of gate functions over a
20-item toy dataset (14 ordinary items + 6 constructed edge-case items): `alert_gate()` and
`review_gate_stale()` (two unsynchronized literal copies of the same intended rule), and
`alert_gate_fixed()`/`review_gate_fixed()` (both calling one shared `is_alert_worthy()` predicate).
Real measured results: the two unsynchronized gates agree on all 14 ordinary items, but on all 6
constructed edge-case items the alert gate says yes while the stale review gate says no — a
"alerts but never reviewed" gap of 6/6 — while the single-shared-predicate version shows a gap of
exactly 0/20. See `verification/demo_output.txt` for the full real output and `FRICTIONAL.md` for how
this evidence was found and verified.

## Production state

- Plan: **approved (Gate P)** — signed 2026-12-07
- Fact-check gate: **resolved** — see `FACTCHECK.md`
- Narration approval: **approved** — Kokoro `af_bella`, cleared 2026-12-07
- Voice: **Bella (`af_bella`)** — persistent for this fellow's whole series
- Previz: **complete** — 10/10 beats real Manim (scenes.py landscape + vertical/scenes.py portrait),
  no slates, real pixel-true `manim_layout_audit.py` clean on both (0 errors/0 warnings)
- Final render — **16:9 landscape:** `DuplicatedGates_SaiPranaviJ.mp4` — **3840x2160, 24fps, h264/aac,
  228.958s (5494 frames)**. GATE V on the true clean master (verified directly, not a review slate):
  **0 BLOCKER, 0 MAJOR.**
- Final render — **9:16 vertical (full-length, native portrait, not a Shorts cut):**
  `DuplicatedGates_SaiPranaviJ.mp4` — **2160x3840, 24fps, h264/aac, 228.958s (5494 frames)** —
  frame-exact match with the landscape master. GATE V on the true clean master: **0 BLOCKER, 0 MAJOR.**
- Publishing: **ready for review, not authorized** — masters stay in this folder only; requires
  fellow/PM sign-off per `brutalist/docs/FELLOWS-SUBMISSION.md`. Drive links:
  [landscape](https://drive.google.com/drive/folders/1CEOHpGbRn3Emcw7lTBi6FmzmsYSFRqjT) /
  [vertical](https://drive.google.com/drive/folders/1s8a8j_KtHv4FvPiCOncJYgLw34aBBswA)

## Built under the toolkit's official submission spec

Built under `brutalist/docs/FELLOWS-SUBMISSION.md` (effective 2026-09-07): `ProjectName_VolunteerName.mp4`
naming (no date/aspect suffix), separate `deliverables/landscape/` and `deliverables/vertical/`
folders, and a true full-length 4K 2160x3840 vertical companion built via `./art vertical` (not a
Shorts-style cut) — every beat, no cuts, no added endcard.

## Useful project files

- `BEAT-SHEET.md` — the narrative beat sheet as drafted and approved (Gate P), including the
  explicit disambiguation against last week's multi-head-models video
- `beat_sheet.json` / `vertical/beat_sheet.json` — the same plan in the pipeline's structured
  schema, both aspects
- `FACTCHECK.md` — claim-level review confirming the mechanism, worked example, falsifiability
  case, the real-world note's accuracy, and the distinctness review
- `SOURCES.md` — claim → source mapping
- `SHOTLIST.md` / `PROMPTS.md` — beat-by-beat medium/timing table and pantry/asset status (no
  pantry assets needed — all Manim)
- `scenes.py` / `vertical/scenes.py` — the Manim source for both aspects
- `verification/duplicated_gates_demo.py` / `verification/demo_output.txt` — the real,
  reproducible local demo and its captured real output, backing this video's one quantified claim
- `BUILD-LOG.md` — dated build decisions, bugs found and fixed, and gate history
- `FRICTIONAL.md` — contemporaneous build log of what resisted and what Claude contributed

## A note on the two Project 29 videos this week

This fellow shipped a second, separate video this week covering the SAME underlying bug (I1) in full
engineering detail: `../2026-12-07-the-review-that-never-got-the-memo/` (the "work" video). This
STEM video and that work video are deliberately different documents serving different purposes —
this one teaches the general, reusable lesson (duplicated rules / synchronization hazards) using I1
as one honest, named illustration among several; the work video reports the actual engineering fix.
This build never read from or wrote to that sibling video's folder.
