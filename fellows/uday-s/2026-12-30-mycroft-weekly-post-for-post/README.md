# Post For Post

**Fellow:** Uday Sonawane
**Date:** 2026-12-30
**Format:** `cli-explainer` spine, applied as a weekly work report (Brutalist)
**Runtime:** ~4:06 (246.09s measured) · 12 beats
**Narrator:** Onyx (`am_onyx`) · Register: Pragmatist
**Channel chip / handle on cut:** `@HumanitariansAI`
**Subject:** `D:/Projects/mycroft` @ commit `faa9a33`, branch `feat/retail-anxiety-index-step4`
**Deliverable (local):** `Mycroft_UdaySonawane_12_30_2026.mp4`

**Episode 19 of the Mycroft weekly, and the fourth of the recipe arc** — 16
built the corpus, 17 ingested it, 18 validated its shape, 19 ports the original
workflow's two cleaning nodes to Python and proves the output matches.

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
| 18 | `5cbdda6` | [One Defect Behind Another](../2026-12-23-mycroft-weekly-one-defect-behind-another/) |
| 19 | `faa9a33` | **this one** |

## The title policy changed this week

Episodes 13–18 were named after flaws — *It Never Ran*, *The Fourth Gate*, *One
Defect Behind Another*. From this episode the weekly reel is framed as a report
on **what was built**, and the title names the accomplishment.

That changed three things in the cut, recorded in
[`CHECKS-REPORT.md`](./CHECKS-REPORT.md): B01 opens with what was built rather
than a problem statement, the hero beat is the result rather than a defect, and
the verification ledger is one beat near the end instead of the spine. The
rigour itself is unchanged — parity and all seven hashes were still reproduced
independently out of git.

## What this video is about

The original n8n workflow cleans its posts in two code nodes. This commit ports
both to Python, and the question the episode answers is whether the port
actually matches.

**The framework (B02) — three questions for any rewrite of working code:**

1. Same output?
2. Can you prove it again tomorrow?
3. What if the original is wrong?

**B05 is the hero: 24 of 24 and 10 of 10**, same order, all nine of the fields
the original emits. I compared the port's `verified_records` against the
reference's record of the original's own node-1B output, field for field, out
of git — the parity claim is reproduced here rather than quoted from the commit.

**B06 is the answer to question two.** A committed harness runs the original's
five code nodes unchanged and records the SHA-256 of the workflow file and all
six fixtures. I recomputed all seven and they match, and the self-test insists
the workflow hash still equals the one step 1 recorded weeks ago — so a baseline
cannot quietly drift when someone edits a fixture.

**B07 is question three, and it is the design decision rather than a complaint.**
A faithful port inherits the original's bugs. `"1.2k"` becomes null exactly as
the original does it — *and* gets flagged. Reproduce the behaviour, report it,
and let a later step decide in the open.

## The guardrail beat

B08 is the mutation run: eight bugs planted in a copy of the step, all eight
caught. The interesting one is the "improvement" — deduplicating the id-less
pair and merging subreddits alphabetically — because that is what a careful
engineer would actually do, and it breaks parity immediately. The reference is
what makes that visible rather than invisible.

## Sourcing

Repository-only, kept distinct in [`SOURCES.md`](./SOURCES.md): the tree at
`faa9a33` read-only, and the recipe's **own self-test actually run** (114/114,
its docstring states it works outside the repo).

Independently computed here, not taken from the commit: the full field-for-field
parity comparison, the seven SHA-256 recomputations, and a tally of the
catalogue's `expected_detection.step` values confirming exactly eight defects
belong to step 4.

Deliberately **not** run: the mutation run (it means writing a mutated copy of
the step into the tree), `npm run verify`, `snickerdoodle run`, and
`snickerdoodle gate`. Both unreproduced claims are attributed on screen in B08
and B09.

## My own error, third week running

B09 names it rather than quietly fixing it. I guessed the output field names
before reading the schema — looking for `records` and `verified` — got zero
matches, and briefly produced a parity failure that was entirely my own doing.
The real key is `verified_records`.

Episode 17 compared whole files instead of the `records` field; episode 18
guessed `parse_errors` as a top-level key. Three repetitions makes it a habit
worth naming on screen, and the fix is the same each time: print the keys before
comparing anything.

## Package contents

| File | Role |
|---|---|
| `beat_sheet.json` | Narrative + visual plan; carries `source_repo` / `source_commit` and the title-policy note |
| `README.md` | This file |
| `SOURCES.md` | Every figure, its access method, and what was deliberately not run |
| `FACTCHECK.md` | Claim-level verdicts, the parity table and every hash |
| `CHECKS-REPORT.md` | PROOF gate, the title policy, the slug check, and the teaching arc |
| `SHOTLIST.md` | Per-beat shot plan |
| `PROMPTS.md` | Reproducible prompts used to build the video |
| `scenes.py` | Authored Manim scenes |
| `layout_audit.md` / `.json` | Frame-level layout audit |

Not tracked here (gitignored, local only): `clips/`, `media/`, `manim/`,
`pantry/`, `_qc/`, `mp3/`, `qc-sheet.png`, and the masters.

**No `BUILD-LOG.md`**, as with recent episodes. The frictional log for the
underlying engineering is
[`../frictional-logs/2026-12-30-retail-anxiety-step4.md`](../frictional-logs/2026-12-30-retail-anxiety-step4.md).

## Provenance warning

This video lives **outside** the repository it documents, so the subject commit
is not implied by folder location. `beat_sheet.json` (`source_repo`,
`source_commit` = `faa9a33`) is the only link. The subject is a **feature
branch** (`feat/retail-anxiety-index-step4`), so that reference could be rebased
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
