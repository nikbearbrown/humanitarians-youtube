# Weekly Research Report: Closing the Faculty Review Loop

**Fellow:** Satwik Reddy Sripathi
**Week ending:** December 5, 2026
**Research project:** Personalized, Project-Driven Reading Roadmaps (CaNCURE)
**Research sources:** `sources/` - `weekly_report_2026-12-05.md`, `faculty_review_loop.md`, `faculty_review_summary.json`, `faculty_review_summary.png`, `chapter_reading_order_review_changes.xlsx`, `evin_review_applied.md`, `reviewed_chapter_reading_order.csv`. Every on-screen number traces to `faculty_review_summary.json`.
**Source status:** The application is **measured and reproducible** (`scripts/apply_faculty_review.py`, `make_review_diff.py`, `summarize_faculty_review.py`) and **independently verified** (41/41 notes honoured on the output file). The reading order is **applied but not yet approved**: 4 links await the reviewer's decision. One reviewer, one round. This makes **no learning-outcome claim**.

The system's design says faculty review the machine's understanding of the textbook and their corrections are
authoritative. That only means something if each edit is applied exactly as the reviewer meant it, and she can
see what happened to every one. This week a faculty reviewer returned the chapter reading order with 41 notes.
So this week -

**I built the loop that applies a reviewer's edits faithfully and reports back: every note applied by a stable
key, her general rule applied everywhere, her explicit instructions protected, verified 41 out of 41, and
returned to her as her own file with every change colour-coded.**

The final beat sheet contains **10 beats**. The complete video is generated locally with the free Brutalist
toolkit, delivered as a **4K 16:9 master**, reviewed end to end (including a PROOF skeptical-explainer pass).

## What was done this week

- **Diagnosed a version mismatch.** The reviewer had marked up an older 317-row version; the current file has 141
  rows with different row numbers. Her row numbers could not be used, so every note was applied by **chapter
  pair**, which is stable across versions.
- **Applied 41 notes** (27 importance changes, 8 removals, 4 additions, 2 nesting questions) through the section
  level, so the edits survive when the chapter file is regenerated (`scripts/apply_faculty_review.py`).
- **Applied her nesting rule everywhere**, and **protected** the links she explicitly added or strengthened,
  flagging the 4 that turned out to be nested.
- **Verified independently:** 41/41 notes honoured; the only nested pairs still shown are the 4 flagged ones; 0
  side-effect changes.
- **Reported back in her own file** (`chapter_reading_order_review_changes.xlsx`): her rows and notes untouched,
  four columns added, each row colour-coded (`scripts/make_review_diff.py`).

## How this connects to the series

Weeks 15-18 measured the pipeline's components. Week 19 is the human step the method depends on: the faculty
review. Earlier weeks built and audited the reading order; this week closes the loop by taking a reviewer's
corrections back in and showing her exactly what changed.

---

<!-- BEGIN BRUTALIST REBUILD GUIDE -->

## Central question

> When a faculty reviewer marks up your system's output, how do you apply her edits exactly as she meant them,
> and show her, row by row, what happened?

The answer: apply each edit by a key that survives version changes, through the same derivation the system uses;
apply her general rule everywhere but never override her explicit instructions; verify on the output; and return
her own file with every change marked.

## Main ideas presented (10 beats)

1. **The challenge (hook).** "Faculty corrections are authoritative" is easy to write in a design document. It
   only holds if a reviewer's notes come back applied exactly as she meant them.
2. **What came back.** A 317-row reading order with 41 notes: 27 importance changes, 8 removals, 4 additions, 2
   nesting questions, and one general rule: do not show already nested chapters.
3. **The first trap: an older version.** The current file has 141 rows and different row numbers. Applying her
   row numbers would have edited the wrong rows. The fix: key every note by chapter pair, which does not change.
4. **Edit the source, not the display.** The reading order is derived from section-to-section links, so each
   note is translated into section-level changes and the chapter file is derived again. A display-only edit
   would be lost on the next regeneration.
5. **Her rule, everywhere.** Nesting removal runs across the whole file, not only the two places she marked: a
   chapter is listed only if it is not already covered through another listed chapter at the same or stronger
   importance.
6. **The exception: never overrule her.** Four links she added or strengthened turned out to be nested, because
   her own edits chain together. They are kept as she asked and flagged for her decision.
7. **The result (the figure).** 317 rows down to 130: 111 unchanged, 13 changed, 8 removed, 2 added, 183 hidden as
   nested, 4 to confirm. Late chapters shrink most: Ch38 13 to 2, Ch37 12 to 2.
8. **Verified, independently.** A separate check reads the output file: 41 of 41 notes honoured, 0 side-effect
   changes, graph valid, tests green.
9. **Report back in her language.** Her own file, untouched, with status columns and colours. She filters to the
   orange rows and answers four questions instead of re-reading 130 rows. Honest boundary: applied, not yet
   approved; one reviewer, one round; sample roadmaps not yet rebuilt.
10. **Verdict / CTA.** A review loop is only real if it is faithful and visible: apply by a stable key, protect
    explicit instructions, verify on the output, and show the reviewer her own work with the changes marked.

## Current implementation boundary

- **Applied and independently verified** (41/41).
- **Not yet approved:** 4 links await the reviewer's decision.
- **One reviewer, one round**; the scripts are built to rerun on the next reviewed file.
- Sample roadmaps not yet rebuilt on the new graph. **No learning-outcome claim.**

## The reusable framework

1. **Key edits by something stable** (here the chapter pair), never by row numbers that change between versions.
2. **Apply edits to the source of truth**, not the generated view, so they survive regeneration.
3. **Apply the reviewer's general rule everywhere, but never let it override her explicit instructions**; surface
   the conflicts instead of resolving them silently.
4. **Verify on the output, independently**, then report back in the reviewer's own file.

## Research grounding

Transitive reduction of a directed acyclic graph (Aho, Garey and Ullman, SIAM Journal on Computing, 1972) is the
formal version of "do not show already nested chapters"; the tier-aware variant removes a link only if the
alternative path is at least as strong. Provenance tracking (in the spirit of the W3C PROV model) keeps faculty
decisions separable from derived links. Human-in-the-loop curation as triage keeps review tractable. Citations in
`sources/faculty_review_loop.md`.

## Research prompt

> Research the "Closing the Faculty Review Loop" explainer. Begin with `sources/weekly_report_2026-12-05.md`,
> `faculty_review_loop.md`, `faculty_review_summary.json`, and `faculty_review_summary.png`. Identify: the 41
> notes by kind (27/8/4/2); the version mismatch (317 reviewed vs 141 current) and why notes were keyed by chapter
> pair; applying through the section level; the nesting rule applied everywhere; the 4 protected links and why
> they are nested; the status counts (111/13/8/2/183/4, 0 side effects); 317 to 130 rows; Ch38 13 to 2 and Ch37 12
> to 2; 41/41 verification. Return a claim table with exact source lines. Do not invent numbers. Never present the
> reading order as approved, and never claim a learning gain.

## Fact-check prompt

> Audit `beat_sheet.json` beat by beat against `sources/`. For each claim: beat ID, claim, verdict
> (SUPPORTED / QUALIFY / UNSUPPORTED / OUTDATED), evidence, source, correction. Attend to: 41 notes and their
> split; 317 reviewed, 141 current, 130 now shown; status counts 111/13/8/2/183/4; 0 side effects; 41/41 verified;
> the 4 flagged links and their covering chapters; Ch38 13 to 2, Ch37 12 to 2, Ch31 19 to 9; "applied, not yet
> approved"; one reviewer, one round; no learning claim.

## Typical commands

```bash
PYTHONUTF8=1 ".venv/Scripts/python.exe" runtime/scripts/generate_audio_kokoro.py "/abs/path/to/closing-the-review-loop"
TMPDIR=d:/_remotion_tmp TEMP=d:/_remotion_tmp TMP=d:/_remotion_tmp \
  PYTHONUTF8=1 ART_REMOTION_SCALE=2 ART_REMOTION_CONCURRENCY=2 \
  python runtime/scripts/remotion_scenes.py "/abs/path/to/closing-the-review-loop"
```

## Beat-sheet and visual rules

- `beat_sheet.json` is the source of truth; audio duration is the clock.
- Show what came back and the version trap (B02, B03) before any result.
- B07 is the figure (`faculty_review_summary.png`: status bars + rows per chapter); B09 shows a cropped view of
  the colour-coded workbook; each claim beat holds its figure >=2s.
- **CRIMSON = removed / the wrong-row trap, TEAL = applied and verified, SLATE = hidden as nested, GOLD = the 41/41
  verification, SAGE = the reviewer's own file returned. ORANGE stays reserved for the 4 "please confirm" links.**
- Refer to the reviewer as **"a faculty reviewer"** on screen and in narration unless she agrees to be named;
  crop the workbook so only chapter rows, statuses and colours are visible.
- Never present the reading order as approved; never claim a learning gain.

## Voice and narration

Kokoro `af_bella` ("Bella"); register pragmatist / skeptical-explainer; greeting "Hello, fellows"; sign-off
"This is Satwik for Humanitarians AI."

## Useful project files

- `sources/` - frozen story source (weekly report, the writeup, the summary json + figure, the colour-coded
  workbook, the per-note change log, and the reviewed file)
- `output/closing-the-review-loop/` (to be produced) - PREMISE, SOURCES, NARRATION-GATE-P, PEDAGOGY, VISUAL-PLAN,
  beat_sheet.json
- final `.mp4` - the 4K 16:9 master

## Build result for this report

**Built 2026-12-05 — PASS (process-teaching cut).** Master: `output/closing-the-review-loop/week19_closing-the-review-loop_dec05.mp4`

- **Style:** ~3-min **process-teaching cut** — narration framed as the journey (what I dug into → what went
  wrong and the lesson → how I built it → the judgment call → the result → what I'd do better), taught for
  someone who's never done it, while still landing the key numbers. (Rebuilt from an earlier 4:28 result-focused
  cut at the fellow's request; visual components unchanged, narration tightened.)
- **Format:** 3840×2160 (4K, 16:9), H.264 + AAC, +faststart.
- **Duration:** 194.77 s video stream (~3:14); format 194.86 s.
- **Loudness:** mean −21.1 dB, max −0.9 dB (in band).
- **PROOF gate:** PEDAGOGY.md VERDICT: PASS (GATE P cleared before audio); FACT-CHECK.md VERDICT: PASS, no corrections.
- **Audio:** Kokoro `af_bella` (Bella), 10 beats; per-beat durations drive timing (audio-first).
- **Per-beat narration durations (s):** B00 19.50 · B01 17.93 · B02 22.13 · B03 20.43 · B04 17.77 ·
  B05 17.40 · B06 24.80 · B07 14.50 · B08 20.70 · B09 19.67 (≈ sum 194.86 incl. B00/B09 extended to audio).
- **QC:** all 10 beats visually inspected at late timestamps (~86%); animations reach final state at the shorter
  durations, no overlaps, all figures match `sources/faculty_review_summary.json`. See
  `output/closing-the-review-loop/_qc/REPORT.md`.
- **Constraints honoured:** reviewer kept unnamed on screen and in narration ("a faculty reviewer" / "her");
  no email or next-steps handoff appears in any beat; B08 honest-boundary is research status only.
- **Explainer email** drafted separately: `output/closing-the-review-loop/email_week19_closing_the_review_loop.md`
  (to Prof. Nik; names the reviewer internally, as both are project co-authors).

## Current limitations

- applied but not yet approved: 4 links await the reviewer's decision;
- one reviewer, one round so far;
- sample roadmaps not yet rebuilt on the new graph;
- **no learning-outcome claim.**

## Future work

- apply the reviewer's answer on the 4 links and mark the reading order approved;
- rebuild the sample roadmaps on the approved graph;
- run the same loop on the topic-level reading order and on further review rounds.

## Final human checklist

- Does the video show what came back and the version trap before any result?
- Does B07 show the status breakdown and the per-chapter reduction?
- Is the reviewer referred to as "a faculty reviewer" unless she has agreed to be named?
- Is the reading order clearly described as applied, not yet approved?
- Every figure traceable to `sources/`? No learning-outcome claim?
- Did a human watch the full output, and has an authorized reviewer approved publication?

## Publication note

The final MP4 is shared separately with the Humanitarians AI publishing team. A successful local build is not
itself permission to publish.

<!-- END BRUTALIST REBUILD GUIDE -->
