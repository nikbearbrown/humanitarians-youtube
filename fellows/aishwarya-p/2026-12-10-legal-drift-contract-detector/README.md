# 2026-12-10 - Legal Drift (contract change detector, progress video)

**Week covered:** 2026-12-05 - 2026-12-11

**Video:** `LegalDrift_AishwaryaPatil121026.mp4` (16:9) · `LegalDrift_AishwaryaPatil121026_Short.mp4` (9:16)

**YouTube:** Not yet published.

**Code:** `projects/legal-drift/` in [nikbearbrown/mycroft](https://github.com/nikbearbrown/mycroft), branch `aishwarya/legal-drift`

## Result

This week I built Legal Drift, a Python tool that compares two versions of a contract or policy. It finds every clause that changed and flags which changes carry legal risk (high, medium or low). It was built from scratch as a clean version of an idea first prototyped at a hackathon.

- **The diff needs no model.**
  - Each version is split into clauses, and clauses are matched by content, not by section number.
  - On the sample contract, a new section and one moved clause renumber six others. The diff finds exactly ten real changes (7 modified, 1 added, 1 removed, 1 moved) and doesn't report the renumbering.
  - Only Force Majeure is reported as moved, because its order actually changed.
  - This step is free and runs offline (`--diff-only`).
- **Only the changed clauses go to Claude,** in one request on this sample, with a rubric:
  - high: rights or exposure shift;
  - medium: business terms;
  - low: wording.
  The reply must match a fixed schema and is validated before it's used.
- **The first real run:** about 4k tokens in and 2k out (4,084 / 2,032). Claude rated 5 changes high, 2 medium and 3 low, which matches the levels planted in the sample.
  - It rated the payment change high because the customer's right to dispute an invoice was removed, not because of the shorter payment term.
  - It connected three separate edits (a smaller liability cap, a narrower confidentiality definition and a new data-use clause) into one finding: much less recourse after a data breach.
- **The code has 33 passing tests.** The real run is saved as `examples/sample_output.json`.

**Not shown:**
- The ratings are not shown to be reliable. This is one fictional contract, with changes I planted myself and answers I knew.
- Plain text only. Lettered sub-items stay inside their parent clause, and a clause that was heavily rewritten and renumbered becomes one removal plus one addition.
- Contract text is sent to an outside API. A risk level is a model's judgement, not legal advice.

---

## The built reel

| | |
|---|---|
| 16:9 master | 3840×2160, 24fps, 200.86s |
| 9:16 short | 2160×3840, 24fps, 169.32s. B00A and B06 were dropped to fit the 3:00 Shorts cap; the parent's outro audio is reused; a silent end card is added; no channel-title overlay in the short's beat sheet |
| beats | 9: 4 Remotion bookends (B00A, B00, B06, B07) and 5 Manim content beats (B01-B05) |
| voice | Kokoro `af_bella` |
| build | 9 of 9 beats filled (short: 8 of 8) |
| gates | GATE P: `PEDAGOGY.md` signed `VERDICT: PASS` · GATE F: `FACTCHECK.md`, `SHOTLIST.md`, `PROMPTS.md` · GATE L: clean · GATE A/W/B: clean on all five Manim scenes · GATE V master: 18 frames, 0 BLOCKER, 3 MAJOR · GATE V short: 16 frames, 0 BLOCKER, 7 MAJOR |

---

## Figure → beat map

| Beat | Act | Scene | Duration | What it argues |
|---|---|---|---|---|
| B00A | Intro | `ClaudeComposerAsk` | 14.34s | Presenter summary: two contract versions in, risk-flagged changes out |
| B00 | Intro | `ClaudeComposerAsk` | 11.97s | Cold open: a redline marks every comma, not which edits move liability |
| B01 | Setup | `B01_WhatItDoes` | 23.77s | Two versions in; the real c-007 JSON entry out, field by field |
| B02 | Method | `B02_DiffWithoutModel` | 33.34s | Content matching; six renumbered; ten real changes; only Force Majeure moved; free and offline |
| B03 | Method | `B03_ClaudeReadsChanges` | 23.02s | Only the 10 changes go to Claude in one request; the rubric; schema check |
| B04 | Finding | `B04_FirstRealRun` | 35.96s | Tokens; 5 high / 2 medium / 3 low vs planted; the payment finding; three linked edits |
| B05 | Limits | `B05_WhereItFallsShort` | 32.98s | Pipeline shown, ratings not shown; four limits; not legal advice |
| B06 | Next steps | `ClaudeComposerAsk` | 21.70s | Handoff: a policy-comparison prompt to try in Claude |
| B07 | Outro | `ClaudeTitleOutro` | 3.78s | Title restate |

Manim scenes are in [scenes.py](./scenes.py) and, redrawn for portrait, in [short/scenes.py](./short/scenes.py).

## Things not to get wrong

1. **"Matches the levels I planted" is not an accuracy result.** Ten matches on changes the author planted show that the pipeline runs end to end, nothing more. B05 says so on screen.
2. **The payment row's planted level is "medium/high",** and Claude said high. On screen that row shows the range, not a bare level.
3. **The payment finding is framed as Claude's main reason, not its only one.** Its explanation also mentions the shorter term, so "30 -> 15 days" is shown as "not the main reason", not as irrelevant.
4. **"One request" is true of this run.** With the default batch size of 20, longer documents are split into several requests.
5. **"Says which party it hurts" and "suggests what to push back on" describe the fields.** Some low-risk entries say "neither" or "both", or suggest a check instead of a push-back. B01's on-screen example is c-007, which names the Customer and recommends a push-back.
6. **The composer screens show the template's "Fable 5 · High" label.** The analysis itself ran on Claude Opus 5.5.

See [PEDAGOGY.md](./PEDAGOGY.md) for the evidence table and [FACTCHECK.md](./FACTCHECK.md) for the claim-by-claim check.

## Known defects

From the build's Gate V reports:

- **Master (3 MAJOR, no BLOCKERs):**
  - B03, `low-contrast`: the fading grey footnote is exactly at the 0.30 limit.
  - B07, `underfill`, twice: the shared outro template.
  - B01, B04 and B05 were enlarged to clear their `underfill` flags (8 MAJOR down to 3).
- **Short (7 MAJOR, no BLOCKERs, run on the clean final cut):**
  - B03, `low-contrast`, twice;
  - B05 at 50%, `underfill` (54% against a 55% minimum);
  - B07 and the end card, `underfill`, twice each.
  - Run against the review cut, the check also flags its burned-in beat labels, because the label exclusion zone is set for 16:9.
- **The short's B00 greeting** was shortened to "A few small edits:" because the original ran almost edge to edge in portrait.

## Files

- [README.md](./README.md): this page.
- [NARRATION.md](./NARRATION.md): the approved narration, one paragraph per beat.
- [beat_sheet.json](./beat_sheet.json): the edit: 9 beats, narration, scene per beat, measured audio durations.
- [scenes.py](./scenes.py): the five Manim content scenes (B01-B05).
- [short/beat_sheet.json](./short/beat_sheet.json) and [short/scenes.py](./short/scenes.py): the 9:16 short's edit and portrait scenes.
- [PEDAGOGY.md](./PEDAGOGY.md): act structure, evidence table, friction protected, `VERDICT: PASS`.
- [FACTCHECK.md](./FACTCHECK.md), [SHOTLIST.md](./SHOTLIST.md), [PROMPTS.md](./PROMPTS.md): the Gate F paperwork.
