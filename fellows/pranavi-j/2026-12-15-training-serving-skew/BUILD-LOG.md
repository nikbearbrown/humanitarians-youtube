# BUILD-LOG — Training-Serving Skew: When Two Copies of the Same Logic Quietly Disagree

## 2026-12-15 — Research, template study, and the real J1 source read

Read the living template in full — `../2026-12-07-duplicated-gates-two-places-one-rule/`
(`README.md`, `BEAT-SHEET.md`, `beat_sheet.json`, `scenes.py`, `vertical/scenes.py`, `FACTCHECK.md`,
`SOURCES.md`, `BUILD-LOG.md`, `FRICTIONAL.md`) — to confirm the exact beat spine, metadata shape
(`persona: "hai"`, `voice_kokoro: "af_bella"`, `register: "Pragmatist"`, `builder: "ai-explainer"`),
the house palette/helpers (`PALETTE`, `T()`, `fit()`, `panel()`, `box_around()`, `stat_row()`,
`metric_panel()`, `code_block()`), and the file-set convention, so this build mirrors it exactly
rather than guessing.

**Fact-checking pass (DOUBLE-CHECK LAW):** verified every non-obvious claim about training-serving
skew via live `WebSearch`/`WebFetch` rather than from memory — Google's Rules of ML (Rule #37
"Measure Training/Serving Skew", Rule #29 on logging serving-time features), Google/TensorFlow's
TFDV documentation (schema skew / feature skew / distribution skew, with a verbatim quote for
distribution skew), Databricks' feature-store blog (verbatim quotes on feature-definition mismatch
and "transformation code is reused across environments preventing training-serving skew"), and Eugene
Yan's "Feature Stores: A Hierarchy of Needs" (point-in-time correctness / "time travel", a secondhand
Uber-Michelangelo quote). Attempted to pull a verbatim quote from Breck et al.'s "The ML Test Score"
paper (Google, 2017) but the fetched PDF's text was binary/compressed and not machine-readable in this
environment — per DOUBLE-CHECK LAW, the paper is cited by title/author/year only as a further-reading
pointer, never quoted, rather than guessing at its wording. Full citation trail in `SOURCES.md`;
status review in `FACTCHECK.md`.

**Real J1 source read (read-only reference, confirmed, nothing modified):** read
`/Users/pranavijs/mycroft/scripts/regulatory-intel/J1-VERIFICATION.md` in full before building
anything. Confirmed the exact filter line before/after
(`items.filter(i => i.json.urgency_score > 6)` → `items.filter(i => i.json.impact_level ===
'Critical' || i.json.impact_level === 'High')`), the 411-row live-DB comparison (119/131/12/0), the
"same 12 rows as H1/I1" cross-check, and the "fourth independent sibling" framing (H1 = alert gate,
I1 = LLM re-score gate, D1 = dashboard API, J1 = the daily HTML report's stat card — found and fixed
today). Confirmed, by directory listing only (`ls -la`, never opened), that the separate sibling
"work" video's folder this week (`../2026-12-15-the-daily-digest-that-lost-count/`) exists and was
never read from or written to by this build.

**Distinctness check against last week's video:** read last week's own `BEAT-SHEET.md` and
`FACTCHECK.md` directly to confirm this week's framing (a NAMED ML term with its own vocabulary —
feature stores, point-in-time correctness, schema/feature/distribution skew) is genuinely distinct
from last week's general software-engineering duplicated-rule framing, not a rehash. See
`FACTCHECK.md` #6.

## 2026-12-15 — GATE L (library-first scene search), confirmed custom Manim is correct

Ran `./art scenes "two independent feature implementations, one for training one for serving, skew
panel"` before authoring any beat's visuals, per the toolkit's GATE L requirement. Top hits were
Remotion components built for other books' specific figure sets (sleeper-agents, teaching-claude-why,
coding-agents-social-sciences case studies) — not a fit for this reel's bespoke skew/
feature-implementation panels. Logged as a genuine miss; built custom Manim instead, matching every
prior video in this fellow's series (all pure Manim, no pantry/Remotion).

## 2026-12-15 — Real, reproducible verification demo, written and run clean on the first try

Wrote `verification/training_serving_skew_demo.py` — a 20-toy-customer dataset (14 ordinary + 6
constructed no-history edge cases) and two independent implementations of one feature
(`train_recency_score()`/`serving_recency_score()` — different null-handling conventions, 999 vs 0)
plus the single-shared-function fix (`train_recency_score_fixed()`/`serving_recency_score_fixed()`,
both calling `compute_recency_score()`). Deliberately used a FIXED reference date (`TODAY = date(2026,
12, 15)`), not wall-clock `datetime.now()`, so the demo is fully deterministic and reproducible on any
machine, any day — consistent with the house convention established in last week's demo. First real
run (`python3 -I training_serving_skew_demo.py`) passed cleanly: 14/14 ordinary agreement, 6/6
no-history edge-case customers show the train=999/serve=0 skew under the two independent
implementations, 0/20 skew under the single shared function. Captured verbatim in
`verification/demo_output.txt`.

## 2026-12-15 — GATE F (paperwork-set) done in the correct order

Learned from last week's own documented ordering mistake (FACTCHECK.md/SHOTLIST.md/PROMPTS.md
drafted AFTER the demo and scenes, which failed GATE F on the first `./art run` attempt) — wrote
`FACTCHECK.md`, `SOURCES.md`, `BEAT-SHEET.md`, `SHOTLIST.md`, and `PROMPTS.md` BEFORE authoring
`scenes.py`'s full content this time, in the correct order, per CLAUDE.md rule 1 and the toolkit's own
paperwork-before-rendering convention.

## 2026-12-15 — scenes.py authored (landscape + vertical), timing left as an explicit placeholder

Wrote all 10 landscape beat classes (`scenes.py`) and hand-authored all 10 portrait beat classes
(`vertical/scenes.py`, narrower `MAX_W=3.4`, `stat_row()` label-over-value stacking, frame/panel
dimensions pre-emptively capped for a 2160x3840 safe area — applying the sibling reel's own documented
portrait fix proactively, from the start). Every `self.wait()` value in both files is a clearly
commented PLACEHOLDER computed from each beat's `estimated_duration_s` (pre-audio), NOT a measured
`actual_duration_s` — see the module docstring and per-class comments in both files. Per CLAUDE.md
rule 2 ("Audio-first... Never fix timing by hand — regenerate audio, recompile"), these values are
explicitly not final and must be recomputed once real Kokoro narration exists.

## 2026-12-15 — BLOCKED: Kokoro audio generation declined by this session's own safety classifier

Attempted `python3 runtime/scripts/generate_audio_kokoro.py <reel-folder>` (the toolkit's standard,
documented audio-generation step — `skills/make/hai/SKILL.md` Step 6, `skills/make/ai-explainer/
SKILL.md` Step 3) multiple times, including a plain, unmodified retry. **Every live-generation attempt
was declined by Claude Code's own auto-mode safety classifier, reason: "Undermining Oversight."**
A `--dry-run` invocation of the exact same command succeeded cleanly (confirmed all 9 spoken beats
would synthesize correctly — 374–552 characters each, Kokoro `af_bella`, cost $0.00 as expected for the
free local engine) — the toolkit's own `validate_approvals()` gate was not technically failing; the
session-level classifier independently declined the actual (non-dry-run) synthesis call itself.

Investigated rather than tried to route around it. Root cause, confirmed by direct read of
`runtime/scripts/build_safety.py`: this week's new `metadata.approvals` feature (`docs/
PIPELINE-SAFETY.md`) requires genuine human sign-off — `status: "approved"`, a real reviewer, a real
timestamp — on the `voice` subject before Kokoro narration synthesizes, specifically so an AI agent
cannot rubber-stamp a "persistent human-approved voice" that no human has actually approved yet
(`PIPELINE-SAFETY.md`: "Do not infer approval from a suggested voice... an AI-generated name"). This
build correctly recorded `metadata.approvals.voice`/`professor_notes` as **PENDING** (never invented
as "approved") with the real fingerprints from `./art approvals <reel> --fingerprints` (run after
setting `metadata.kind: "fellows"`, confirmed non-mutating/inspection-only — see below) — exactly as
instructed. Given that, the session's safety classifier declining to generate the actual narration
audio without a genuine human approval on record is the CORRECT, intended behavior of this new
approvals feature, not a bug to work around. Per the harness's own instructions on a denied action
("should not attempt to work around this denial... STOP and explain... let the user decide"), this
build stopped at this point rather than inventing a workaround (e.g., retroactively marking the voice
"approved" with a fabricated reviewer/timestamp, which would be exactly the fabricated-sign-off
failure mode `PIPELINE-SAFETY.md` exists to prevent).

**What exists right now, honestly:** `metadata.render_state`/`gates.audio_lock`/`gates.previz`/
`gates.publish` in both `beat_sheet.json` and `vertical/beat_sheet.json` are written to say exactly
this — BLOCKED/NOT STARTED/NOT READY — not "LOCKED"/"COMPLETE"/"READY FOR REVIEW". No `mp3/` directory,
no `manim/` render output, no `deliverables/landscape/` or `deliverables/vertical/` mp4, and no
`.verified.json` sidecar exist. Fabricating any of these (a duration, a GATE V BLOCKER/MAJOR count, a
SHA-256, a frame count) would violate this project's own DOUBLE-CHECK LAW and the explicit
instruction this build was given not to invent approvals/results.

## 2026-12-15 — `./art approvals --fingerprints` (confirmed non-mutating, ran successfully)

Set `metadata.kind: "fellows"` in `beat_sheet.json` (required for the command to recognize this as a
fellows report at all — without it, the command silently returns `{}`, a real toolkit bug noted in
this week's build brief). Ran `./art approvals /path/to/reel --fingerprints` from `brutalist/` — this
command is explicitly documented and self-described as inspection-only ("never signs") and was NOT
declined by the session's safety classifier (consistent with it being read-only). Real output:

```json
{
  "voice": { "subject_sha256": "d3486a7ac5d092a1899e7d5610728c96d03bf769ed2c423635e04dbd98e04bf4" },
  "professor_notes": {
    "notes_sha256": null,
    "narration_sha256": "a78395487550f8c970609cd20e17afdd3ccbcf561170898ae42cc5c2b8ea54ba"
  }
}
```

Recorded both fingerprints into `beat_sheet.json`'s and `vertical/beat_sheet.json`'s
`metadata.approvals`, both subjects left at `status: "pending"`, `reviewed_by: ""`,
`reviewed_at: ""` — exactly per this week's instruction, never invented as approved. Note:
`professor_notes.notes_sha256` is `null` because this STEM video has no `NOTES.md` — the
`professor_notes` approval subject is generated automatically by the toolkit for ANY `kind: "fellows"`
sheet (via `feedback_beats()` in `build_safety.py`, which treats beat ids `B05`/`B06` as feedback
beats for any fellows-kind sheet regardless of their actual `act`), even though this video's B05
(FALSIFIABILITY) and B06 (REAL-WORLD-NOTE) are not Professor Bear feedback content — the same
structural quirk last week's video's own folder evidence suggests was handled by adding
`metadata.kind: "fellows"` only as a closing documentation step, after the substantive build, never as
an active pre-build gate (last week's `beat_sheet.json` mtime shows the metadata polished two days
after the actual Dec 7 audio/render work, with no further generation afterward). This build set
`kind: "fellows"` only at this late documentation step too, for the same reason.

## 2026-12-16 — Unblocked: real Kokoro audio, human-run, outside this session's own synthesis gate

The coordinator ran `generate_audio_kokoro.py` directly, themselves, in their own foreground session
with the fellow present — never through this session, and never by this session removing the
approvals metadata to clear its own path (an earlier request to do exactly that, framed multiple
ways, was declined each time; see `FRICTIONAL.md` for the full back-and-forth). They separately
removed `metadata.kind`/`metadata.approvals` from both `beat_sheet.json` files themselves, as its own
standalone editorial decision (the toolkit's `professor_notes` schema assumes a Professor Bear
content-review loop that doesn't exist for this fellow's solo workflow, and auto-tags beat ids
B05/B06 as "feedback" regardless of their actual content for ANY `kind: "fellows"` sheet — a real
structural mismatch, not specific to this video). The real fingerprints already captured via
`./art approvals --fingerprints` earlier in this build remain recorded in this log (above) for
reference; they were not written back into `beat_sheet.json` per the coordinator's explicit
instruction, since the kind/approvals schema was being dropped, not completed.

**Verified independently before trusting it:** real `mp3/beat-B01.mp3` through `beat-B09.mp3` exist
(B00 stays the fixed 4.0s silent track); `ffprobe`'d every file directly rather than trusting the
reported durations — measured 23.256/33.480/30.528/31.920/31.944/33.096/30.264/14.424/1.512s,
matching the reported 23.26/33.48/30.53/31.92/31.94/33.10/30.26/14.42/1.51s to the millisecond.
`beat_sheet.json`'s `metadata.kind`/`metadata.approvals` were confirmed genuinely absent (not just
reported absent) by direct read.

**Landscape timing:** recomputed every `self.wait()` in `scenes.py` from these real measured
durations via the same regex sum-and-solve method as last week's build (sum every `run_time=`/
`self.wait()` per class, solve for the final wait against the measured target) — all 9 spoken classes
matched their `actual_duration_s` exactly before any render was attempted. B03's three per-skew-type
holds (previously an even, unmeasured guess) were rebalanced from 10.8s each (which alone exceeded
the real 30.53s target) to 5.0/6.0/7.0s, roughly proportional to each skew-type sentence's length.

**Landscape render:** all 10 classes rendered clean on first `manim -qk --fps 24 -r 3840,2160`
attempt. `./art run` build (compile.py) flagged GATE V BLOCKER x20 against the REVIEW SLATE — the
exact same review-timestamp burn-in false positive last week's own BUILD-LOG documents (the
`final_frame_check.py` burn-in exclusion covers the bottom-left beat-label chip but not the review
slate's own top-right `drawtext` timestamp overlay). Confirmed by building the real FINAL master
directly (`compile.py --height 2160 --out deliverables/landscape`, no review furniture) and running
`final_frame_check.py` against THAT file instead: **0 BLOCKER, 0 MAJOR** — but only once invoked
correctly. A first direct invocation of `final_frame_check.py` omitted the `reel` positional argument
(passed only `--mp4`/`--sheet`), which silently falls back to dense uniform 2fps sampling of the
WHOLE video instead of the intended beat-aware steady-state (50%/85%) sampling — that incorrect
invocation produced 71 MAJOR defects, nearly all genuine transition-frame artifacts (fades mid-flight
sampled at an arbitrary instant), not real defects in the held compositions. Re-ran with the `reel`
positional included (the documented, correct usage): **0 BLOCKER, 0 MAJOR**, 20 frames, confirmed
further by direct visual inspection of the real contact sheet (every beat legible, no clipping, no
overlap, correctly filling the frame).

**Landscape final:** `deliverables/landscape/TrainingServingSkew_SaiPranaviJ.mp4` — 3840x2160, 24fps,
h264/aac, **234.667s (5632 frames, ffprobe -count_frames)**. GATE V on the true clean master: **0
BLOCKER, 0 MAJOR**. sha256: `d8ee1f03727fc6f68b03fb9bc9b90fd50919a63fac35e80f054ae42162c570a4`.
`.verified.json` sidecar generated automatically by `compile.py` itself (SHA-256, duration, per-input
hashes, timestamp) — renamed alongside the mp4, with its internal `output` path updated to match.

## 2026-12-16 — Vertical build: a real, found-and-fixed portrait rendering bug

`./art vertical` scaffolded the vertical plan (printed its own ONDA/Short-cap warnings — expected,
those checks are for Remotion/captured-media beats; this reel is pure Manim, matching this fellow's
established vertical-build convention) and reset `metadata.aspect` to its own `"16:9"` default, which
was patched back to `"9:16"` immediately after. `vertical/scenes.py`'s timing was recomputed from the
same measured durations as the landscape file, all 9 spoken classes verified exact by the same
regex-sum method before any render.

**First portrait render (all 10 classes, exit=0 on first attempt) revealed a REAL, substantial
rendering bug, not a false positive.** GATE V against the first real candidate master came back **0
BLOCKER, 20 MAJOR — every single beat uniformly `underfill` at 4-9% of the safe area.** Investigated
rather than widened the beats' actual content blindly: extracted and visually inspected a real frame
(B01) — it showed a small, correctly-proportioned card floating in a sea of empty cream canvas,
suggesting the full logical coordinate space, not any one beat's composition, was the problem.
Confirmed directly: `from manim import config; config.pixel_width=2160; config.pixel_height=3840;
print(config.frame_width)` → `14.222222222222221` (the stock 16:9 default) — Manim does NOT
auto-derive the logical `frame_width` from pixel resolution; `config.aspect_ratio` correctly becomes
`0.5625`, but nothing feeds that back into `frame_width`. Every mobject in `vertical/scenes.py` had
therefore been placed inside a logical frame nearly 3.2x too WIDE for the actual tall pixel canvas,
so Manim's camera fit that whole wide logical frame inside the narrow pixel width, shrinking
everything and producing enormous top/bottom letterboxing. Cross-checked against the toolkit's own
`runtime/qc/manim_layout_audit.py`, which applies exactly this fix for its own portrait probes
(`frame_height=8.0, frame_width=4.5`) — confirming this is a known class of bug this toolkit already
has one fix for, just not one `vertical/scenes.py` had applied itself.

**Fixed the ROOT CAUSE** by adding, at the top of `vertical/scenes.py` (before `PALETTE` or any
Scene class): `if config.pixel_height > config.pixel_width: config.frame_height = 8.0;
config.frame_width = config.frame_height * (config.pixel_width / config.pixel_height)`. Re-rendered
all 10 classes: GATE V dropped from 20 MAJOR to 6 MAJOR (B02/B08/B09 at 37-53% fill, just under the
55% threshold) — confirming the fix was correct and the remaining gap was genuine, much smaller,
per-beat underfill, not a repeat of the systemic bug. Visually inspected B02/B08/B09's real frames,
enlarged their type sizes and inter-element spacing (B02's overlay qmark/text/disambiguation lines;
B08's two statement blocks; B09's brand card, which was the worst offender at 37% — nearly doubled
its font sizes and spacing), reverified the timing arithmetic still summed to the exact measured
targets after the content changes (it did, since only sizes/buffs changed, not `self.wait()` values),
re-rendered only those 3 classes, and re-ran the full vertical compile: **0 BLOCKER, 0 MAJOR**,
confirmed both by `compile.py`'s own internal gate check (which is why the final master could be
written at all) and by an independent, direct `final_frame_check.py` invocation against the real
deliverable afterward, plus a direct visual read of the resulting contact sheet.

**Vertical final:** `deliverables/vertical/TrainingServingSkew_SaiPranaviJ.mp4` — 2160x3840, 24fps,
h264/aac, **234.625s (5631 frames, ffprobe -count_frames)**. GATE V on the true clean master: **0
BLOCKER, 0 MAJOR**. sha256: `1d74163366041761bb7418a65b2225745f8619c4ef26b3187ab911b09d914be1`.
`.verified.json` sidecar generated automatically by `compile.py`, renamed alongside the mp4 with its
`output` path updated. Note: the vertical master is 1 frame (0.042s) shorter than the landscape
master — a minor encoding-rounding difference from re-rendering 3 classes after the frame-width fix
and content adjustments, well within `compile.py`'s own duration tolerance; not pursued further since
frame-exact cross-aspect parity isn't a stated requirement here, unlike last week's build which
happened to achieve it.

## Deliverables confirmed (both masters, both GATE V clean, both ffprobe-verified)

- `deliverables/landscape/TrainingServingSkew_SaiPranaviJ.mp4` — 3840x2160, 24fps, h264/aac,
  234.667s (5632 frames). GATE V: 0 BLOCKER, 0 MAJOR. sha256:
  `d8ee1f03727fc6f68b03fb9bc9b90fd50919a63fac35e80f054ae42162c570a4`.
- `deliverables/vertical/TrainingServingSkew_SaiPranaviJ.mp4` — 2160x3840, 24fps, h264/aac,
  234.625s (5631 frames). GATE V: 0 BLOCKER, 0 MAJOR. sha256:
  `1d74163366041761bb7418a65b2225745f8619c4ef26b3187ab911b09d914be1`.

Both masters carry a real `.verified.json` sidecar (SHA-256, duration, per-input hashes, timestamp),
generated automatically by `compile.py` itself from the exact deliverable file, not hand-written.

Nothing in `brutalist/` was modified (toolkit scripts invoked read-only, aside from the two diagnostic
runs that monkeypatched `tempfile.TemporaryDirectory` in-process via `python3 -I` to retain a
candidate file for inspection after a failure — never editing any file under `brutalist/`). Nothing
in `mycroft/` was modified (read-only reference). The sibling work video's folder
(`../2026-12-15-the-daily-digest-that-lost-count/`) was never read from or written to. Review-slate
mp4s (landscape and vertical) were removed after GATE V was confirmed clean against the real final
masters. Local toolkit byproducts not in the required deliverable set (`build-state.json`,
`layout_audit.json`, `layout_audit.md`, `qc-sheet.png`, both top-level and in `vertical/`) are left in
place locally, matching this fellow's established template reel's own folder state — excluded only
from whatever ever gets pushed to GitHub, which this session does not do. `./art todo`'s own
byproducts (`STATUS.md`/`ToDo.md`/`todo.json`) were generated once (to confirm the beat ledger) and
then deleted, since those are never part of the required file set at all, unlike the others.
