# It Arrives Still Wrong

**Fellow:** Uday Sonawane
**Date:** 2026-12-15
**Format:** `cli-explainer` spine, applied as a weekly work report (Brutalist)
**Runtime:** ~4:11 (250.57s measured) · 12 beats
**Narrator:** Onyx (`am_onyx`) · Register: Pragmatist
**Channel chip / handle on cut:** `@HumanitariansAI`
**Subject:** `D:/Projects/mycroft` @ commit `fc94c49`, branch `feat/retail-anxiety-index-step2`
**Deliverable (local):** `Mycroft_UdaySonawane_12_15_2026.mp4`

**Episode 17 of the Mycroft weekly, and a direct sequel to episode 16** — step 2
of the same recipe. The ingest step, whose entire discipline is refusing to
help.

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
| 17 | `fc94c49` | **this one** |

## The title was changed, and why that matters

The working title was **"Transport, Do Not Repair"** — which is the title of
episode 2, delivered 2026-09-03. The slug was chosen from the working title
without checking whether that folder already existed, and three regenerable
source files in the September build tree were overwritten before the collision
was caught.

The episode was moved to its own slug and retitled, so that no two episodes on
the channel share a title. `CHECKS-REPORT.md` records the collision; the
September package published here is unaffected.

## What this video is about

The ask was to **carry every listing in unchanged, and record what the step is
not allowed to call**. A loader that quietly tidies its input deletes the
evidence the validation stage was going to test, so the discipline is to
transport, not repair.

**The framework (B02) — three questions for any ingest stage:**

1. Does it fix what it carries?
2. What did it record about what it *cannot* do?
3. Same bytes twice?

**B05 is the hero**, and it is the transport claim checked three ways straight
out of git: five readable listings whose `records` field matches its fixture
exactly, a truncated file matching on SHA-256 at both ends, and a listing that
declares eight records while holding seven — arriving still wrong, with
`recount_performed: false` written beside it.

B07 is the credential finding: the original workflow types its Supabase key
into the node. The step reports it, cites the recipe's stop condition, and
**deliberately does not escalate** — with the reason recorded, because sample
mode never runs the node.

## The beat that argues against itself

B09 carries a counting convention and a non-finding.

The commit says "six deliberate breaks"; the step-2 block has five numbered
`# Break N` comments, because one is asserted two ways. Episode 16 found the
same shape — **two weeks running makes it a convention, not a slip**, and the
video says so instead of calling it an error.

The non-finding is `--input` and `--output`: declared in the code, absent from
the recipe, and exactly what `check` normally reports as
`built-not-documented`. It reports five defects and none of them is that. The
reason is in the source — a `PLUMBING` set that exempts those flags by design.
It is on screen as something I went looking for as a defect and found to be a
decision.

## Sourcing

Repository-only, kept distinct in [`SOURCES.md`](./SOURCES.md): the tree at
`fc94c49` read-only, the recipe's **own self-test actually run** (51/51, its
docstring states it works outside the repo), and `snickerdoodle check`, which
episode 15 established is read-only. No web sources.

Three things were deliberately **not** run, and are listed as such:
`npm run verify` (it compiles Python and would leave `__pycache__`),
`snickerdoodle run`, and `snickerdoodle gate`. The commit's claim that verify
passes is attributed, not reproduced, and is not shown as a figure.

[`FACTCHECK.md`](./FACTCHECK.md) also records a mistake of mine: a first pass
compared whole files and reported all five as differing. The ingested file
wraps the listing in a provenance envelope, so "content-identical" is a claim
about `records` — and against `records` it holds.

## Package contents

| File | Role |
|---|---|
| `beat_sheet.json` | Narrative + visual plan; carries `source_repo` / `source_commit` |
| `README.md` | This file |
| `SOURCES.md` | Every figure, its access method, and what was deliberately not run |
| `FACTCHECK.md` | Claim-level verdicts |
| `CHECKS-REPORT.md` | PROOF gate, the title collision, and the teaching arc |
| `SHOTLIST.md` | Per-beat shot plan |
| `PROMPTS.md` | Reproducible prompts used to build the video |
| `scenes.py` | Authored Manim scenes |
| `layout_audit.md` / `.json` | Frame-level layout audit |

Not tracked here (gitignored, local only): `clips/`, `media/`, `manim/`,
`pantry/`, `_qc/`, `mp3/`, `qc-sheet.png`, and the masters.

**No `BUILD-LOG.md`**, as with recent episodes. The frictional log for the
underlying engineering is
[`../frictional-logs/2026-12-15-retail-anxiety-step2.md`](../frictional-logs/2026-12-15-retail-anxiety-step2.md).

## Provenance warning

This video lives **outside** the repository it documents, so the subject commit
is not implied by folder location. `beat_sheet.json` (`source_repo`,
`source_commit` = `fc94c49`) is the only link. The subject is a **feature
branch** (`feat/retail-anxiety-index-step2`, stacked on the unmerged week-1
branch), so that reference could be rebased or squashed away upstream.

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
