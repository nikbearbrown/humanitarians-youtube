# One Defect, Ninety-Five Times

**Fellow:** Uday Sonawane
**Date:** 2026-12-01
**Format:** `cli-explainer` spine, applied as a weekly work report (Brutalist)
**Runtime:** ~4:15 (255.26s measured) · 12 beats
**Narrator:** Onyx (`am_onyx`) · Register: Pragmatist
**Channel chip / handle on cut:** `@HumanitariansAI`
**Subject:** `D:/Projects/mycroft` @ commit `3afab8c`, branch `feat/check-gate-tests-that-cannot-fail`
**Deliverable (local):** `Mycroft_UdaySonawane_12_01_2026.mp4`

**Episode 15 of the Mycroft weekly — a direct sequel to episodes 13 and 14.**
The gate defects found by reading are now detected by shape, across the whole
repository.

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
| 15 | `3afab8c` | **this one** |

## What this video is about

Episode 14 found gates that could not fail by reading one recipe. The ask here
was to detect those shapes **without reading** — across the repository — and the
title is what that turned up.

**The framework (B02) — three questions:**

1. Can the check fail at all?
2. Are you counting defects, or occurrences of one defect?
3. What does the number actually tell you to do?

B04 names four shapes verbatim; three of them cannot fail. B05 reproduces the
two that had not been proved before. B06 is the counting, and B07 is the
uncomfortable part — because a large number of findings can be **one defect
repeated**, which is a different problem from many defects.

## The recount corrects the commit message — again

B08 is the falsifiability beat, and as in episode 14 it goes against the author:
an independent detector was written from scratch, and it **corrects a claim in
the commit message**. Two weeks running, the recount has found the author's own
summary wrong.

B09 closes with two caveats, including that the checker is **not yet wired in**.

## Sourcing

Three places, kept separate in [`SOURCES.md`](./SOURCES.md): the repository at
`3afab8c` read-only, the repository's own read-only checker, and a scratch
folder outside it. The commit message is listed explicitly as the source of the
claim that B08 corrects.

## Package contents

| File | Role |
|---|---|
| `beat_sheet.json` | Narrative + visual plan; carries `source_repo` / `source_commit` |
| `README.md` | This file |
| `SOURCES.md` | Every figure, its access method, and which rows were reproduced |
| `FACTCHECK.md` | Claim-level verdicts |
| `CHECKS-REPORT.md` | PROOF gate, with the teaching arc |
| `SHOTLIST.md` | Per-beat shot plan |
| `PROMPTS.md` | Reproducible prompts used to build the video |
| `scenes.py` | Authored Manim scenes |
| `layout_audit.md` / `.json` | Frame-level layout audit |

Not tracked here (gitignored, local only): `clips/`, `media/`, `manim/`,
`pantry/`, `_qc/`, `mp3/`, `qc-sheet.png`, and the masters.

**No `BUILD-LOG.md`**, as with recent episodes. The frictional log for the
underlying engineering is
[`../frictional-logs/2026-12-01-gate-tests-that-cannot-fail.md`](../frictional-logs/2026-12-01-gate-tests-that-cannot-fail.md).

## Provenance warning

This video lives **outside** the repository it documents, so the subject commit
is not implied by folder location. `beat_sheet.json` (`source_repo`,
`source_commit` = `3afab8c`) is the only link. The subject is a **feature
branch** (`feat/check-gate-tests-that-cannot-fail`), so that reference could be
rebased or squashed away upstream.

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
