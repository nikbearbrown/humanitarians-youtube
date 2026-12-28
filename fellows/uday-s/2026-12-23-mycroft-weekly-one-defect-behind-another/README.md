# One Defect Behind Another

**Fellow:** Uday Sonawane
**Date:** 2026-12-23
**Format:** `cli-explainer` spine, applied as a weekly work report (Brutalist)
**Runtime:** ~4:17 (256.52s measured) · 12 beats
**Narrator:** Onyx (`am_onyx`) · Register: Pragmatist
**Channel chip / handle on cut:** `@HumanitariansAI`
**Subject:** `D:/Projects/mycroft` @ commit `5cbdda6`, branch `feat/retail-anxiety-index-step3`
**Deliverable (local):** `Mycroft_UdaySonawane_12_23_2026.mp4`

**Episode 18 of the Mycroft weekly, and the third of the recipe arc** — 16 built
the corpus, 17 ingested it, 18 validates its shape. The validator's real
decision turns out to be what it refuses to remove.

| Episode | Commit | Video |
|---|---|---|
| 1 | `9ef4e7f` | [Build the Defects First](../2026-08-27-weekly-fixtures-before-validators/) |
| 2 | `bdc1bc1` | [Transport, Do Not Repair](../2026-09-03-mycroft-weekly-transport-do-not-repair/) |
| 3 | `253ee74` | [Both Sets Scored 64](../2026-09-10-mycroft-weekly-both-sets-scored-64/) |
| 4 | `aa0c0fe` | [It Never Says Pass](../2026-09-17-mycroft-weekly-it-never-says-pass/) |
| 5 | `4157a8e` | [Passing For The Wrong Reason](../2026-09-25-mycroft-weekly-passing-for-the-wrong-reason/) |
| 6 | `8c13b87` | [The Status Is A Claim](../2026-10-02-mycroft-weekly-the-status-is-a-claim/) |
| 7 | `fbd30b6` | [Green Because It Wasn't Looking](../2026-10-09-mycroft-weekly-green-because-it-wasnt-looking/) |
| 8 | `d85106b` | [Two Hundred Percent](../2026-10-15-mycroft-weekly-two-hundred-percent/) |
| 9 | `93485c4` | [It Looked Complete](../2026-10-22-mycroft-weekly-it-looked-complete/) |
| 10 | `6428457` | [Unbuilt Is Not Broken](../2026-10-30-mycroft-weekly-unbuilt-is-not-broken/) |
| 11 | `0358ab9` | [The Lucky Case](../2026-11-05-mycroft-weekly-the-lucky-case/) |
| 12 | `b425b19` | [Every Row Was True](../2026-11-13-mycroft-weekly-every-row-was-true/) |
| 13 | `08b92d3` | [It Never Ran](../2026-11-18-mycroft-weekly-it-never-ran/) |
| 14 | `20795b2` | [The Fourth Gate](../2026-11-27-mycroft-weekly-the-fourth-gate/) |
| 15 | `3afab8c` | [One Defect, Ninety-Five Times](../2026-12-01-mycroft-weekly-one-defect-ninety-five-times/) |
| 16 | `2aa82a3` | [Fifty Either Way](../2026-12-08-mycroft-weekly-fifty-either-way/) |
| 17 | `fc94c49` | [It Arrives Still Wrong](../2026-12-15-mycroft-weekly-it-arrives-still-wrong/) |
| 18 | `5cbdda6` | **this one** |

## What this video is about

Episode 17's step was forbidden to change anything, so it could not do this kind
of damage. **This one is allowed to remove rows, and that is a new failure
mode:** a stage that drops a row makes it invisible to every stage after it, so
an over-eager validator does not merely lose data — it manufactures clean
results downstream.

**The framework (B02) — three questions for any validation stage:**

1. What did it catch, and only that?
2. What did it remove, and who needed it?
3. What does "clean" mean here?

**B06 is the hero**, and it is the same finding type reaching opposite
decisions. A post with a blank title is withheld, because nothing downstream can
score it. Two posts with no `id` are reported and **kept** — because the defect
catalogue says those two are a duplicate pair, and duplicates are step 4's job.
Withhold them for being incomplete and step 4 reports clean: truthfully, and
uselessly. One defect hidden behind another.

**B05 closes a loop opened in episode 16.** The corpus recorded 15 defects, each
naming the step and output field that must catch it, before this code existed.
The manifest assigns exactly five to step 3 — and step 3 reports exactly those
five, at exactly those fields, with nothing from steps 4–5 leaking in.

B07 is what "clean" is allowed to mean: the step names its own blind spots in a
`deferred_to_later_steps` field, and the audit refuses the word *pass* even on
the set with no findings at all.

## The beat where I am the subject

B09 carries two errors, and both are mine rather than the commit's.

**I counted a word instead of reading it.** Testing the claim "the audit never
says pass", I grepped for `pass` and got one hit in each file — which reads like
a contradiction. The hit *is* the disclaimer: *"It does not say pass; whether
the result is adequate is the human decision at gate 3."* The only occurrence of
the word is the sentence declaring it is not used. Counting would have reported
a defect that does not exist.

**I guessed the schema twice, wrong both times.** Two tallies looked for
top-level keys that live nested under `shape_validation` with different names.
Both returned empty structures I could have read as "no findings reported". The
fix, both times, was to print the actual keys first — the same error class as
episode 17's whole-file comparison, which is why it is on screen again.

## Sourcing

Repository-only, kept distinct in [`SOURCES.md`](./SOURCES.md): the tree at
`5cbdda6` read-only, and the recipe's **own self-test actually run** (80/80, its
docstring states it works outside the repo).

Independently computed here, not taken from the commit: a field-for-field
comparison of all 24 promoted clean-set posts against their raw ingested
sources — **zero differences** — and a tally of the catalogue's own
`expected_detection.step` values.

Deliberately **not** run: `npm run verify` (it compiles Python and would leave
`__pycache__`), `snickerdoodle run`, `snickerdoodle gate`, and the commit's
mutation run, which would mean writing a mutated copy of the step into the tree.
Both unreproduced claims are attributed on screen in B09.

## Package contents

| File | Role |
|---|---|
| `beat_sheet.json` | Narrative + visual plan; carries `source_repo` / `source_commit` |
| `README.md` | This file |
| `SOURCES.md` | Every figure, its access method, and what was deliberately not run |
| `FACTCHECK.md` | Claim-level verdicts, including both of my errors |
| `CHECKS-REPORT.md` | PROOF gate, the slug check, and the teaching arc |
| `SHOTLIST.md` | Per-beat shot plan |
| `PROMPTS.md` | Reproducible prompts used to build the video |
| `scenes.py` | Authored Manim scenes |
| `layout_audit.md` / `.json` | Frame-level layout audit |

Not tracked here (gitignored, local only): `clips/`, `media/`, `manim/`,
`pantry/`, `_qc/`, `mp3/`, `qc-sheet.png`, and the masters.

**No `BUILD-LOG.md`**, as with recent episodes. The frictional log for the
underlying engineering is
[`../frictional-logs/2026-12-23-retail-anxiety-step3.md`](../frictional-logs/2026-12-23-retail-anxiety-step3.md).

A **slug check now runs before anything is written**, recorded in
`CHECKS-REPORT.md`. Episode 17's build reused a delivered episode's slug and
overwrote source files in it; that is not repeatable now.

## Provenance warning

This video lives **outside** the repository it documents, so the subject commit
is not implied by folder location. `beat_sheet.json` (`source_repo`,
`source_commit` = `5cbdda6`) is the only link. The subject is a **feature
branch** (`feat/retail-anxiety-index-step3`), so that reference could be rebased
or squashed away upstream.

## Toolkit (rebuild)

```bash
git clone https://github.com/nikbearbrown/brutalist.art.git
cd brutalist.art
./setup --install
./setup
```

Audio-first, Kokoro-only, no API keys. Regenerate narration first, then let the
measured durations drive the scenes — timing is never fixed by hand.

## Publishing

Not authorized by this package. The master stays local until a human decides to
share or upload.
