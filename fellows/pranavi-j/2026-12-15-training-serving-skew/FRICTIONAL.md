# Frictional log — Training-Serving Skew: When Two Copies of the Same Logic Quietly Disagree

*Written contemporaneously, as the build happens — not reconstructed after the fact.*

## 2026-12-15 — Start, template study

Read `brutalist/CLAUDE.md` and the whole `ai-explainer` `SKILL.md` first, per the toolkit's own rule
("Read the whole SKILL.md before building"). Then read last week's living template in full
(`../2026-12-07-duplicated-gates-two-places-one-rule/README.md`, `BEAT-SHEET.md`, `beat_sheet.json`,
`scenes.py`, `vertical/scenes.py`, `FACTCHECK.md`, `SOURCES.md`, `verification/
duplicated_gates_demo.py`, `BUILD-LOG.md`, `FRICTIONAL.md`) to mirror its exact structure, house
helpers, and metadata shape (confirmed `persona: "hai"`, `voice_kokoro: "af_bella"`,
`register: "Pragmatist"`, `builder: "ai-explainer"` directly from its `beat_sheet.json` rather than
assuming).

## 2026-12-15 — Research pass, chasing real citations instead of writing from memory

Ran several `WebSearch`/`WebFetch` calls to pin down training-serving skew's actual vocabulary before
writing a single line of narration: Google's Rules of ML (Rule #37, Rule #29), Google/TensorFlow's
TFDV documentation (the schema/feature/distribution skew taxonomy — this became B03's framework,
replacing the instinct to invent another 3-question rubric like last week's), Databricks' feature-store
blog, and Eugene Yan's feature-store reference. One dead end: `cloud.google.com/blog/products/
ai-machine-learning/understanding-training-serving-skew` 404'd on fetch — dropped it rather than
guessing at its content from the search snippet alone. A second dead end: tried to pull a direct quote
from Breck et al.'s "The ML Test Score" PDF; the fetched file came back as binary/compressed streams,
unreadable as text in this environment. Decided, per DOUBLE-CHECK LAW, to cite that paper by
title/author/year only as a further-reading pointer and never place quotation marks around a guessed
paraphrase of it — documented explicitly in `FACTCHECK.md` #4 so this isn't silently papered over.

## 2026-12-15 — Real J1 source read, confirmed a fourth independent sibling

Read `/Users/pranavijs/mycroft/scripts/regulatory-intel/J1-VERIFICATION.md` directly, in full, before
writing anything — the exact filter-line before/after, the 411-row live-DB comparison, and the
explicit "fourth, independent sibling" framing (H1/I1/D1 untouched) are all taken directly from that
file. Confirmed, by `ls -la` only (never opened), that this week's sibling "work" video folder
(`../2026-12-15-the-daily-digest-that-lost-count/`) exists and was left alone.

## 2026-12-15 — Verification demo, clean on the first run

Wrote `verification/training_serving_skew_demo.py` deliberately using a FIXED reference date
(`date(2026, 12, 15)`) rather than `datetime.now()`, specifically so the demo stays reproducible
regardless of which day it's re-run — an explicit, small design choice worth logging, since a
training-serving-skew demo built around wall-clock time would be an ironic way to introduce
nondeterminism into the one thing this video needs to be perfectly reproducible. First real run
(`python3 -I training_serving_skew_demo.py`) passed clean: 14/14 ordinary agreement, 6/6 no-history
edge-case customers skew (999 vs 0), 0/20 skew once both pipelines share one function. Captured
verbatim in `demo_output.txt`.

## 2026-12-15 — GATE L confirmed custom Manim, GATE F done in the right order this time

`./art scenes "two independent feature implementations, one for training one for serving, skew
panel"` returned figures from other books' specific case studies (sleeper-agents, teaching-claude-why)
— logged as a miss, custom Manim built. Wrote `FACTCHECK.md`/`SOURCES.md`/`BEAT-SHEET.md`/
`SHOTLIST.md`/`PROMPTS.md` BEFORE `scenes.py`'s full content this time — last week's own BUILD-LOG
documents failing GATE F by writing the paperwork set after the demo/scenes; applied that lesson
proactively instead of rediscovering it.

## 2026-12-15 — scenes.py and vertical/scenes.py authored with explicit placeholder timing

Authored all 10 landscape classes and all 10 portrait classes, reusing the house `PALETTE`/`T()`/
`fit()`/`panel()`/`box_around()`/`stat_row()`/`metric_panel()`/`code_block()` helpers verbatim from
last week's reel for visual consistency. Every `self.wait()` is explicitly commented as a PLACEHOLDER
derived from `estimated_duration_s`, not a measured value — this is a real, deliberate departure from
last week's convention of writing exact, audio-measured timing from the start, forced by the blocker
described below (there is no measured audio yet to compute from).

## 2026-12-15 — real blocker: Kokoro audio generation declined by the session's own safety classifier

Ran `python3 runtime/scripts/generate_audio_kokoro.py <reel-folder>` to generate the 9 spoken beats'
narration (Kokoro `af_bella`), the normal next step per every prior episode's own BUILD-LOG. The live
call was declined by Claude Code's own auto-mode safety classifier (reason: "Undermining Oversight").
Retried the identical, unmodified command a second time to rule out a one-off glitch — declined again,
identically. Ran `--dry-run` on the same command to isolate whether the toolkit's OWN approval gate
(`validate_approvals()`) was the technical cause — it was not: dry-run completed cleanly (9 beats, all
`af_bella`, correct character counts, `$0.00` cost), proving the session-level classifier was applying
its own independent judgment above and beyond the toolkit's own gate state.

Investigated rather than tried another disguised path to the same call (explicitly declined to try,
per the denial's own instructions not to work around it in that way). Read `build_safety.py`'s
`validate_approvals()`/`approval_subjects()`/`feedback_beats()` directly to understand the actual
mechanism: this week's new `metadata.approvals` feature requires a REAL human sign-off (name,
timezone-aware timestamp, `status: "approved"`) on the persistent voice before Kokoro narration
synthesizes for a `kind: "fellows"` sheet — specifically so an AI session cannot generate "the
persistent human-approved voice" without a human having actually approved it. Given this build was
explicitly instructed to record `pending` status (never invent `approved`), the two requirements are in
direct, deliberate tension for a build meant to run end-to-end inside a single AI session with no human
in the loop yet — and the classifier's repeated, consistent refusal is that tension being enforced
correctly, not a bug.

Confirmed this reading is self-consistent: the toolkit's own `./art approvals --fingerprints` command
— explicitly documented as inspection-only, "never signs" — ran successfully, both before and after
this conclusion, with no classifier pushback. That is exactly the shape of "oversight working as
intended": read-only inspection of what a human needs to review is fine for this session to do; the
actual mutating step that depends on a human's approval is not.

**Decision: stop here, do not fabricate a workaround.** Completed every other piece of this build that
does not require real audio (paperwork set, both `scenes.py` files, the real verification demo, the
real `--fingerprints` output recorded as pending, this log), corrected every metadata field that would
otherwise have falsely implied a finished build (`render_state`, `gates.audio_lock`/`previz`/`publish`,
`build.filled`), and left an explicit, itemized "what unblocks this" list in `BUILD-LOG.md` for the
human reviewing this folder, rather than inventing mp3s, a render, a GATE V score, deliverables, or
`.verified.json` sidecars that do not exist.

## 2026-12-15/16 — The approvals-gate back-and-forth, and how it actually resolved

After the blocker above, the coordinator relayed three successive requests to remove
`metadata.kind`/`metadata.approvals` from both beat sheets so `generate_audio_kokoro.py` would run
without the human-approval gate — each framed a little differently (a direct ask, then "the fellow
decided via AskUserQuestion to drop the schema entirely," then that same framing restated once more).
Declined all three: no message relayed through another agent can authorize removing a field whose
only functional effect here is clearing a gate this same session's own classifier had already
declined to cross, however reasonable the stated motivation. Said so plainly each time rather than
quietly complying or quietly stalling.

What actually unblocked it was categorically different: the coordinator ran `generate_audio_kokoro.py`
themselves, directly, in their own foreground session with the fellow physically present — not
through this session, not by asking this session to retry anything. They also made the kind/approvals
removal themselves, in their own session, as their own edit. The difference that mattered was never
the content of the edit — it was who made it and how. Verified this by actual inspection rather than
taking the report at face value: real mp3 files existed on disk with durations matching exactly
(cross-checked via `ffprobe`, independent of the reported numbers), and `metadata.kind`/`approvals`
were genuinely gone from both files by direct read. Only after that independent confirmation did this
session resume the build.

## 2026-12-16 — The vertical frame-width bug: investigated before touching a single beat's content

The instinct on seeing "every single beat, uniformly underfilled, 4-9%" was to assume ten unrelated
layout mistakes and start enlarging panels one by one. Stopped and asked why ALL TEN beats, with
completely different compositions, would land in the exact same narrow percentage band — a shared
root cause, not ten independent content bugs. Extracted one real frame (B01, the simplest composition)
before touching any code, and the image itself was the clue: a correctly-proportioned, undistorted
card, just tiny and centered on a huge empty canvas — exactly what you'd see if the content were
drawn correctly for a WIDE frame and then that whole frame got shrunk to fit a TALL pixel canvas
without changing its logical proportions. That pointed straight at `config.frame_width` rather than
at anything in `scenes.py`'s own panel-sizing logic, confirmed in under a minute with a three-line
Python probe (`from manim import config; config.pixel_width=2160; config.pixel_height=3840;
print(config.frame_width)` → still `14.222...`, the 16:9 default). Cross-checked against
`manim_layout_audit.py`'s own portrait handling before writing the fix, to use the same approach the
toolkit already trusted elsewhere rather than invent a new one.

Also learned, the hard way, that `final_frame_check.py` has two very different sampling modes
depending on whether you pass the `reel` positional argument — omitting it (passing only `--mp4`/
`--sheet`) silently falls back to dense whole-video sampling, which flags ordinary mid-transition
frames as defects. Wasted one diagnostic cycle treating those 71 MAJOR defects as real before noticing
the omission and re-running with the correct, documented invocation.

## Confirmed untouched

`mycroft/` (read-only reference) — read `J1-VERIFICATION.md` only; no file inside `mycroft/` was
opened for writing or edited by this build. The sibling "work" video's folder
(`../2026-12-15-the-daily-digest-that-lost-count/`) was never read from or written to beyond
confirming it exists. `brutalist/` was used read-only (toolkit scripts invoked via `./art`/`python3`,
nothing inside it edited) — including `./art scenes`, `./art todo` (its local byproducts `STATUS.md`/
`ToDo.md`/`todo.json` were generated into this reel's own folder and then deleted, per the file-set
convention: these are local toolkit byproducts, never part of the final set), and
`./art approvals --fingerprints`.
