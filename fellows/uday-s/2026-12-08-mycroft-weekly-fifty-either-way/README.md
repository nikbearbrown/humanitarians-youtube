# Fifty Either Way

**Fellow:** Uday Sonawane
**Date:** 2026-12-08
**Format:** `cli-explainer` spine, applied as a weekly work report (Brutalist)
**Runtime:** ~3:52 (231.74s measured) · 12 beats
**Narrator:** Onyx (`am_onyx`) · Register: Pragmatist
**Channel chip / handle on cut:** `@HumanitariansAI`
**Subject:** `D:/Projects/mycroft` @ commit `2aa82a3`, branch `feat/retail-anxiety-index-week1`
**Deliverable (local):** `Mycroft_UdaySonawane_12_08_2026.mp4`

**Episode 16 of the Mycroft weekly — and a build episode rather than a defect
hunt.** A frozen sample corpus and step 1, for a recipe nobody had started.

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
| 16 | `2aa82a3` | **this one** |

## What this video is about

The ask was to **measure the original before replacing it**. The subject is the
Signal Aggregator from the quarantined n8n workflow, and the title is what two
of its lines produce.

**The framework (B02) — three questions for any pipeline that ends in a number:**
measurement, substitution, and what the number is allowed to mean.

B04 quotes the Signal Aggregator verbatim. B05 copies two of its lines into a
standalone file and runs them — **fifty either way**, whichever branch is taken.
B06 establishes that this is not a toy case but what the two corpora actually
contain, and B07 shows the quiet path by which the score reaches ten.

**B08 is the part worth copying**, and it is the series' own method applied to a
fresh recipe: build the defect corpus first.

## The recount

B09 runs the recipe's own self-test independently rather than trusting its
reported result — the same discipline as the previous two episodes, here applied
to work being built rather than inherited.

## Sourcing

Three places, kept distinct in [`SOURCES.md`](./SOURCES.md): the repository at
`2aa82a3` read-only, the recipe's **own self-test actually run** (it works
outside the repo), and a scratch file outside it where the two lines were
executed on their own. No web sources.

## Package contents

| File | Role |
|---|---|
| `beat_sheet.json` | Narrative + visual plan; carries `source_repo` / `source_commit` |
| `README.md` | This file |
| `SOURCES.md` | Every figure, its access method, and which rows were run standalone |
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
[`../frictional-logs/2026-12-08-retail-anxiety-week1.md`](../frictional-logs/2026-12-08-retail-anxiety-week1.md).

## Provenance warning

This video lives **outside** the repository it documents, so the subject commit
is not implied by folder location. `beat_sheet.json` (`source_repo`,
`source_commit` = `2aa82a3`) is the only link. The subject is a **feature
branch** (`feat/retail-anxiety-index-week1`), so that reference could be rebased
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
