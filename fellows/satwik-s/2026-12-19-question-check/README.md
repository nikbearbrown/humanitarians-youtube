# Weekly Research Report: The 16 Questions That Did Not Fit

**Fellow:** Satwik Reddy Sripathi
**Week ending:** December 19, 2026
**Research project:** Personalized, Project-Driven Reading Roadmaps (CaNCURE)
**PM** Dr. Evin
**Research sources:** `sources/` - `weekly_report_2026-12-19.md`, `question_issues_review.md`, `question_issues_summary.json`, `question_issues_intro_sizes.png`, `question_issues_format_examples.md`, `question_issues_ch2_links.csv`, and `slides.html` (the 3-slide summary, with its `slides_assets/` folder). Every on-screen number traces to `question_issues_summary.json`.
**Source status:** Both problems are **diagnosed with evidence** (`scripts/summarize_question_issues.py`). Both fixes are **planned, not yet applied**: adding the section waits for the next faculty meeting, and the format fix waits for the reviewer's choice. **No question wording appears anywhere**: the format problem is shown with placeholder structure only. This makes **no learning-outcome claim**.

Last week 1,568 of the 1,584 questions in the question bank were mapped onto the approved reading order. The other
16 went to the faculty reviewer, and her feedback showed they come from two unrelated problems. So this week -

**I traced both: 8 questions point to Chapter 2's opening section, "Introduction to Cancer", which was missing from
the reading order because a textbook rename made it look like a chapter introduction, even though it is the base of
the whole roadmap; the other 8 are scientifically correct but stored in a shape the quiz cannot grade.**

The final beat sheet contains **10 beats**. The complete video is generated locally with the free Brutalist
toolkit, delivered as a **4K 16:9 master**, reviewed end to end (including a PROOF skeptical-explainer pass).

## What was done this week

- **Diagnosed the 8 topic mismatches:** Chapter 2 questions filed under "Defining Cancer: Uncontrolled Growth and
  Invasion", a section the textbook renamed "Introduction to Cancer"; confirmed by the reviewer as their home.
- **Found why that section was missing:** the reading order skips sections titled Introduction, Overview, Summary,
  Conclusion or References (the question-bank generator skips Introduction files too). The rule dropped 76 sections,
  and Chapter 2's introduction is the largest of them (about 10,300 characters).
- **Diagnosed the 8 format problems:** items and matches stored without numbers or letters; in Chapter 5 the answer is
  a sentence with matches in the same order as items, in Chapter 35 the answer is a single letter.
- **Prepared both fixes** and a structure-only explanation of the format problem.

## How this connects to the series

Week 20 mapped the question bank and sent 16 questions to the reviewer. Week 21 is what came back: the review loop
explained two failure modes the automated mapping could only flag, not explain.

---

<!-- BEGIN BRUTALIST REBUILD GUIDE -->

## Central question

> Last week 16 of 1,584 questions would not fit the reading order. Were they bad questions, or was something else
> wrong?

The answer: neither was a bad question. Eight point to a foundational section the reading order had dropped after a
textbook rename; eight are correct in content but stored in a shape the quiz cannot read.

## Main ideas presented (10 beats)

1. **The hook.** 1,568 of 1,584 questions fitted. Sixteen did not. The interesting part is why.
2. **Two different problems (framework-first).** Eight are about *where* a question belongs; eight are about *how* a
   question is stored. Same symptom, unrelated causes.
3. **Problem A: a section that no longer exists.** Eight Chapter 2 questions are filed under "Defining Cancer:
   Uncontrolled Growth and Invasion". The textbook renamed that section "Introduction to Cancer", and the reviewer
   confirmed that is their home.
4. **Why it was missing.** The reading order skips sections titled Introduction, Overview, Summary, Conclusion or
   References as chapter openers and recaps. The rename made a content section look like an opener.
5. **It is the base of the roadmap (the figure).** That section explains what cancer is. It is the largest of the 38
   skipped introductions, about 10,300 characters, and Chapter 2 underpins much of the book: Chapters 3, 4, 11 and 12
   build on it directly, and 11 topics in other chapters depend on Chapter 2. A title rule removed the foundation.
6. **Problem B: correct, but unreadable.** Concept matching pairs numbered items with lettered matches. Eight questions
   store plain lists instead: no numbers, no letters.
7. **The two shapes (placeholders only).** Chapter 5: the answer is a sentence, and each match sits in the same
   position as its item, so going straight across would score. Chapter 35: the answer is a single letter, so nothing
   says which item matches which.
8. **Why the reviewer and the pipeline are both right.** She checked the answers with two models and found them
   correct; the content is right. The pipeline checks structure, and the structure is wrong. Two different checks.
9. **The fixes, and the honest boundary.** Add Introduction to Cancer as "Read this first" for the rest of Chapter 2
   and place the 8 questions there; rebuild the 8 pairings in the expected shape. Both planned, waiting on the faculty
   meeting and the reviewer's choice. No question wording shown.
10. **Verdict / CTA.** Skip rules need a content check, not just a title check, and content checks need a structure
    check beside them. The review loop is what surfaced both.

## Current implementation boundary

- **Both problems diagnosed with evidence.**
- **Fixes planned, not applied** (faculty meeting; reviewer's choice).
- The rename is inferred from two textbook copies; the current online version was not re-checked.
- **No question wording shown. No learning-outcome claim.**

## The reusable framework

1. **Separate the symptom from the causes:** one "doesn't fit" count can hide unrelated problems.
2. **Rules based on titles break when titles change:** check content size or role, not just the name.
3. **Check content and structure separately:** a correct question can still be unusable by software.
4. **Let the reviewer's evidence and the pipeline's evidence meet:** both were right, about different things.

## Research grounding

The finding is diagnostic rather than statistical: two failure modes (a title-based exclusion rule interacting with a
source rename, and a schema mismatch in otherwise valid items) traced with evidence from the textbook, the question
bank and its own generator instructions. Details in `sources/question_issues_review.md`.

## Research prompt

> Research the "16 Questions That Did Not Fit" explainer. Begin with `sources/weekly_report_2026-12-19.md`,
> `question_issues_review.md`, `question_issues_summary.json`, `question_issues_intro_sizes.png` and
> `question_issues_format_examples.md`. Identify: 1,584 / 1,568 / 16; the 8 Chapter 2 questions, the old and new
> section names, the reviewer's confirmation; the skip rule (76 sections: 38 introductions, 37 summaries, 1 overview);
> the Chapter 2 introduction's size (about 10,300 characters) and its role at the base of the reading order; the 8
> format problems (Chapter 5 x3: sentence answer, same-order matches; Chapter 35 x5: single-letter answer); content
> correct vs structure wrong. Return a claim table with exact source lines. Do not invent numbers, never show question
> wording, and never present the fixes as applied.

## Fact-check prompt

> Audit `beat_sheet.json` beat by beat against `sources/`. For each claim: beat ID, claim, verdict
> (SUPPORTED / QUALIFY / UNSUPPORTED / OUTDATED), evidence, source, correction. Attend to: 1,584 / 1,568 / 16; 8 + 8;
> "Defining Cancer: Uncontrolled Growth and Invasion" renamed "Introduction to Cancer"; 76 / 38 / 37 / 1; about 10,300
> characters; Chapters 3, 4, 11, 12 and 11 dependent topics; Chapter 5 x3 and Chapter 35 x5; content correct, format
> wrong; fixes planned not applied; no question wording on screen.

## Typical commands

```bash
PYTHONUTF8=1 ".venv/Scripts/python.exe" runtime/scripts/generate_audio_kokoro.py "/abs/path/to/question-review"
TMPDIR=d:/_remotion_tmp TEMP=d:/_remotion_tmp TMP=d:/_remotion_tmp \
  PYTHONUTF8=1 ART_REMOTION_SCALE=2 ART_REMOTION_CONCURRENCY=2 \
  python runtime/scripts/remotion_scenes.py "/abs/path/to/question-review"
```

## Beat-sheet and visual rules

- `beat_sheet.json` is the source of truth; audio duration is the clock.
- Split the 16 into two groups (B01) before explaining either.
- B04 is `question_issues_intro_sizes.png` (Chapter 2's introduction highlighted). B05 and B06 show the expected
  shape and the two broken shapes from `question_issues_format_examples.md`, using **placeholders only** ("item",
  "match", "A"). Each claim beat holds its figure >=2s.
- **ORANGE = Chapter 2's introduction / the missing foundation, SLATE = the other skipped sections, CRIMSON = the
  broken storage shape, TEAL = the expected shape and the fixes, GOLD = "content right, structure wrong".**
- **Never show question text, answer options, answers or matching pairs.** Section titles from the textbook are fine.
  Refer to the reviewer as "a faculty reviewer".
- Never present the fixes as applied; never claim a learning gain.

## Voice and narration

Kokoro `af_bella` ("Bella"); register pragmatist / skeptical-explainer; greeting "Hello, fellows"; sign-off
"This is Satwik for Humanitarians AI."

## Useful project files

- `sources/` - frozen story source (weekly report, the writeup, the summary json, the introduction-size figure, the
  structure-only format examples, and Chapter 2's reading-order links; no question wording)
- `output/question-review/` - PREMISE, SOURCES, NARRATION-GATE-P, PEDAGOGY, VISUAL-PLAN, FACT-CHECK, beat_sheet.json,
  mp3/, media/, `_qc/` (frames + REPORT.md), and `email_week21_question_review.md`
- `output/question-review/week21_question-review_dec19.mp4` - the 4K 16:9 master

## Build result for this report

- **Built.** Style: **process-teaching cut (~3 min)** — the journey (16 didn't fit → two problems → a section that
  moved → why it was skipped → it's the base of the roadmap → correct but unreadable → the two broken shapes → both
  checks were right → the fixes + honest boundary) while landing every key number. See
  `output/question-review/beat_sheet.json` `style_note`.
- **Master:** `output/question-review/week21_question-review_dec19.mp4` — **3840×2160** (4K 16:9), 30 fps, H.264
  yuv420p / AAC 192k.
- **Duration:** **196.33 s (3:16)** container; 196.18 s audio sum.
- **Loudness:** mean **−20.9 dB**, max −1.8 dB (target ≈ −21 dB).
- **PROOF gate:** GATE P signed (NARRATION-GATE-P.md + PEDAGOGY.md **VERDICT: PASS**); FACT-CHECK.md **VERDICT: PASS**
  (no corrections). Audio `af_bella`; durations are the master clock (`durationInFrames = round(actual_duration_s × 30)`).
- **Per-beat narration (measured, audio-first):** B00 19.84 · B01 17.49 · B02 22.06 · B03 20.42 · B04 22.14 ·
  B05 17.77 · B06 20.03 · B07 19.31 · B08 21.46 · B09 15.66 s.
- **QC:** 10/10 beats inspected by frame (`_qc/REPORT.md`) — all PASS, every number traced to
  `question_issues_summary.json`. **No question wording on any beat (placeholders only on B05/B06); reviewer unnamed;
  both fixes shown as planned not applied; rename inferred from two copies; no learning-outcome claim.**
- **Not published** (master stays in the reel folder; the MP4 is shared separately with the publishing team).

## Current limitations

- both fixes planned, not yet applied;
- the rename is inferred from two textbook copies;
- no question wording shown, by design;
- **no learning-outcome claim.**

## Future work

- add Introduction to Cancer to the reading order and place the 8 questions;
- apply the format fix for the 8 matching questions, ideally in the question bank itself;
- decide whether other substantial introductions (for example Chapter 9's overview) belong in the reading order.

## Final human checklist

- Does B01 split the 16 into two groups before explaining either?
- Does B04 show Chapter 2's introduction as the largest skipped section?
- Do B05 and B06 use placeholders only, with no question wording anywhere?
- Are the fixes presented as planned, not applied?
- Every figure traceable to `sources/`? No learning-outcome claim?
- Did a human watch the full output, and has an authorized reviewer approved publication?

## Publication note

The final MP4 is shared separately with the Humanitarians AI publishing team. A successful local build is not
itself permission to publish.

<!-- END BRUTALIST REBUILD GUIDE -->
