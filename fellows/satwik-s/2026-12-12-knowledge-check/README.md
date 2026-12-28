# Weekly Research Report: Wiring the Question Bank into the Knowledge Check

**Fellow:** Satwik Reddy Sripathi
**Week ending:** December 12, 2026
**Research project:** Personalized, Project-Driven Reading Roadmaps (CaNCURE)
**PM**: Jash and Dr. Evin
**Research sources:** `sources/` - `weekly_report_2026-12-12.md`, `knowledge_check_mapping.md`, `knowledge_check_summary.json`, `knowledge_check_summary.png`, `knowledge_check_gate_trace.txt`, `coverage.csv`. Every on-screen number traces to `knowledge_check_summary.json`.
**Source status:** The mapping and the end-to-end check are **measured and reproducible** (`scripts/build_knowledge_check.py`, `summarize_knowledge_check.py`). The students in the test are **simulated**. The pass rule and difficulty levels are **pending the faculty reviewer's decision**, so the test reflects the current one-question rule. The question bank is **faculty content under review and is never shown on screen**. This makes **no learning-outcome claim**.

With the reading order approved, the next piece is the optional knowledge check: the step that lets a student skip
what they already know. It tests a prerequisite topic and, only on a pass, skips everything beneath it. That only
works if every topic that can stop a student has real questions. So this week -

**I mapped the full question bank onto the approved reading order: every topic is covered, every topic that can
stop a student has 7 to 8 questions, and in an end-to-end test a student who knows the material skipped 86 of 89
topics in 3 questions, while a student with one gap was held on exactly that gap. The mapping also caught a real
section the reading order had dropped, and a pass rule that is too easy to guess through.**

The final beat sheet contains **10 beats**. The complete video is generated locally with the free Brutalist
toolkit, delivered as a **4K 16:9 master**, reviewed end to end (including a PROOF skeptical-explainer pass).

## What was done this week

- **Re-cloned and checked the question bank** against the October-renumbered textbook: 1,568 of 1,584 questions
  match their section exactly; none match only in another chapter.
- **Built the knowledge check from the approved reading order** (`scripts/build_knowledge_check.py`): strict mapping
  by chapter and section title, "Read this first" links stop a student, the other levels only suggest reading, and
  real question pools replace the earlier placeholders.
- **Measured coverage:** 196 of 196 topics have questions; all 108 "Read this first" topics have 7 to 8.
- **Ran it end to end** with two simulated students toward Theranostics (89 topics behind it).
- **Sent a validation workbook** to the faculty reviewer with six decisions and 16 questions to confirm
  (`scripts/make_question_review.py`).

## How this connects to the series

Week 19 closed the faculty review of the reading order. Week 20 uses that approved order for what it is for: deciding
what each student can skip. It is the step that turns one reading order into many personalized, shorter roadmaps.

---

<!-- BEGIN BRUTALIST REBUILD GUIDE -->

## Central question

> Now that the reading order is approved, can the knowledge check actually test each prerequisite with real
> questions, and let a student skip what they already know without letting them guess their way through?

The answer: yes for coverage and mechanics (every gating topic has 7 to 8 questions; a knowledgeable student skips
86 of 89 topics in 3 questions; a gap is pinpointed), with one fix to decide: one correct answer is too easy to
guess, so two correct answers are recommended.

## Main ideas presented (10 beats)

1. **The challenge (hook).** A reading order tells every student what comes first. The knowledge check is what makes
   it personal: it lets each student skip what they already know. But only if every topic can be tested.
2. **How the check works (framework-first).** Test a prerequisite topic. Pass: trust it and skip everything beneath
   it. Fail: go one level deeper to find where the gap really is. Only "Read this first" links can stop a student.
3. **The alignment trap.** The questions were written in July; the textbook was renumbered in October. Questions carry
   a chapter number and section title, so the test is whether each title still exists in its own chapter.
4. **Aligned.** 1,568 of 1,584 match exactly; none match only in another chapter. 16 need a person: 8 with an old
   Ch2 title, 8 in a format the grader cannot read.
5. **Coverage (the figure, left).** All 196 topics have questions; all 108 topics that can stop a student have 7 to 8,
   so no student gets stuck on an untestable topic, and different students get different questions.
6. **It works (the figure, right).** Toward Theranostics, 89 topics deep: a student who knows it all answers 3
   questions and skips 86 topics; a student who does not know Nanoparticles for Drug Delivery is held on exactly that
   topic after 6 questions.
7. **What it caught: a dropped section.** Ch9 "Overview of the Cell Cycle" was left out because sections titled
   Overview, Introduction or Summary are skipped as boilerplate. A title rule threw away real content.
8. **What it caught: an easy pass.** One correct answer skips a whole branch; a lucky guess on a four-option question
   is 1 in 4. Two correct answers make it 1 in 16, and every gating topic has enough questions for that.
9. **The honest boundary.** Simulated students; pass rule and difficulty pending the reviewer; question wording never
   shown; no learning-outcome claim. Sent to the reviewer: six decisions and 16 questions to confirm.
10. **Verdict / CTA.** A skip-what-you-know check is only as good as its coverage and its pass rule: test every
    gating topic, and make passing harder to guess than to know.

## Current implementation boundary

- **Mapping and coverage measured**; check run end to end.
- **Simulated students** only.
- **Pass rule and difficulty pending** the faculty reviewer; numbers reflect the current one-question rule.
- **Question wording is held** and never shown. **No learning-outcome claim.**

## The reusable framework

1. **Check alignment before mapping:** content written against an older version must be verified, not assumed.
2. **Map strictly and log the rest:** never guess a home for an item; send the leftovers to a person.
3. **Measure coverage where it matters:** every point that can block a student must be testable.
4. **Test the mechanism end to end, then question its rule:** a working gate can still be too easy to pass.

## Research grounding

Testing a topic and skipping what lies beneath it on a pass is the idea behind adaptive testing: ask fewer, better
targeted questions by using what each answer reveals. The guessing risk is simple probability: one four-option
question is guessed right 1 time in 4; two in a row, 1 in 16. Details in `sources/knowledge_check_mapping.md`.

## Research prompt

> Research the "Wiring the Question Bank into the Knowledge Check" explainer. Begin with
> `sources/weekly_report_2026-12-12.md`, `knowledge_check_mapping.md`, `knowledge_check_summary.json`,
> `knowledge_check_summary.png` and `knowledge_check_gate_trace.txt`. Identify: how the check works (test, skip on
> pass, descend on fail; only Read this first blocks); the alignment check (1,568 of 1,584 exact, 0 cross-chapter, 8
> old Ch2 title, 8 unreadable matching); coverage (196 of 196 topics; 108 gating topics with 7 to 8 questions); the
> test (3 questions, 86 skipped; 6 questions, 83 skipped, gap pinpointed); the dropped Ch9 Overview section; the pass
> rule (1 in 4 vs 1 in 16). Return a claim table with exact source lines. Do not invent numbers. Never show question
> wording, never present the pass rule as decided, and never claim a learning gain.

## Fact-check prompt

> Audit `beat_sheet.json` beat by beat against `sources/`. For each claim: beat ID, claim, verdict
> (SUPPORTED / QUALIFY / UNSUPPORTED / OUTDATED), evidence, source, correction. Attend to: 1,584 / 1,568 / 8 / 8; 196
> topics; 108 gating topics with 7 to 8 questions; 3 asked and 86 skipped; 6 asked and 83 skipped; 89 topics behind
> Theranostics; Ch9 Overview dropped by the title rule; 1 in 4 and 1 in 16; simulated students; decisions pending; no
> question wording on screen; no learning claim.

## Typical commands

```bash
PYTHONUTF8=1 ".venv/Scripts/python.exe" runtime/scripts/generate_audio_kokoro.py "/abs/path/to/knowledge-check"
TMPDIR=d:/_remotion_tmp TEMP=d:/_remotion_tmp TMP=d:/_remotion_tmp \
  PYTHONUTF8=1 ART_REMOTION_SCALE=2 ART_REMOTION_CONCURRENCY=2 \
  python runtime/scripts/remotion_scenes.py "/abs/path/to/knowledge-check"
```

## Beat-sheet and visual rules

- `beat_sheet.json` is the source of truth; audio duration is the clock.
- Explain how the check works (B01) before any number.
- B04 and B05 are the two halves of `knowledge_check_summary.png` (coverage, then the two-student test); the test
  reflects `knowledge_check_gate_trace.txt` (topic names and PASS / FAIL / PRUNE only). Each claim beat holds its
  figure >=2s.
- **TEAL = mapped / passed / skipped, CRIMSON = gap / the lucky-guess risk, SLATE = questions asked, GOLD = the
  86-of-89 result, ORANGE = items sent to the reviewer.**
- **Never show question text, answer options or answers**: the question bank is faculty content under review.
  Refer to the reviewer as "a faculty reviewer".
- Never present the pass rule as decided; never claim a learning gain.

## Voice and narration

Kokoro `af_bella` ("Bella"); register pragmatist / skeptical-explainer; greeting "Hello, fellows"; sign-off
"This is Satwik for Humanitarians AI."

## Useful project files

- `sources/` - frozen story source (weekly report, the writeup, the summary json + figure, the gate trace, and the
  per-topic coverage counts; no question wording)
- `output/knowledge-check/` (to be produced) - PREMISE, SOURCES, NARRATION-GATE-P, PEDAGOGY, VISUAL-PLAN,
  beat_sheet.json
- final `.mp4` - the 4K 16:9 master

## Build result for this report

- **Built.** Style: **process-teaching cut (~3 min)** — the journey (how the check works → the alignment trap →
  aligned → coverage → the end-to-end test → the dropped section it caught → the easy-pass judgment call → the honest
  boundary) while still landing every key number. See `output/knowledge-check/beat_sheet.json` `style_note`.
- **Master:** `output/knowledge-check/week20_knowledge-check_dec12.mp4` — **3840×2160** (4K 16:9), 30 fps, H.264
  yuv420p / AAC 192k.
- **Duration:** **195.57 s (3:16)**, video stream; container 195.58 s.
- **Loudness:** mean **−20.9 dB**, max −1.7 dB (target ≈ −21 dB).
- **PROOF gate:** GATE P signed (NARRATION-GATE-P.md + PEDAGOGY.md **VERDICT: PASS**); FACT-CHECK.md **VERDICT: PASS**
  (no corrections). Audio `af_bella`; durations are the master clock (`durationInFrames = round(actual_duration_s × 30)`).
- **Per-beat narration (measured, audio-first):** B00 19.97 · B01 19.31 · B02 19.54 · B03 19.88 · B04 19.11 ·
  B05 20.99 · B06 20.69 · B07 20.35 · B08 21.27 · B09 14.46 s.
- **QC:** 10/10 beats inspected by frame (`_qc/REPORT.md`) — all PASS, every number traced to
  `knowledge_check_summary.json`. **No question wording on any beat; reviewer unnamed; pass rule shown as a
  recommendation pending the reviewer; simulated students; no learning-outcome claim.**
- **Not published** (master stays in the reel folder; the MP4 is shared separately with the publishing team).

## Current limitations

- simulated students only;
- pass rule and difficulty pending the faculty reviewer;
- question wording held, not shown;
- **no learning-outcome claim.**

## Future work

- apply the reviewer's decisions (pass rule, difficulty, the 16 questions, the Ch9 section);
- rebuild the sample roadmaps with the knowledge check in place;
- run the check with real trainees.

## Final human checklist

- Does B01 explain test / skip / descend before any number?
- Do B04 and B05 show coverage and the two-student test, with numbers matching the summary file?
- Is the pass rule presented as a recommendation pending the reviewer, not a decision?
- Is any question wording visible anywhere? (It must not be.)
- Every figure traceable to `sources/`? No learning-outcome claim?
- Did a human watch the full output, and has an authorized reviewer approved publication?

## Publication note

The final MP4 is shared separately with the Humanitarians AI publishing team. A successful local build is not
itself permission to publish.

<!-- END BRUTALIST REBUILD GUIDE -->
