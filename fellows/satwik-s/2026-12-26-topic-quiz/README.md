# Weekly Research Report: A Quiz That Shortens the Reading Plan

**Fellow:** Satwik Reddy Sripathi
**Week ending:** December 26, 2026
**Research project:** Personalized, Project-Driven Reading Roadmaps (CaNCURE)
**PM** Dr. Evin
**Research sources:** `sources/` - `weekly_report_2026-12-26.md`, `topic_quiz.md`, `simulation_summary.json`, `simulation_summary.md`, `topic_quiz_tradeoff.png`, and a worked example for the LNP-siRNA plan (`example_lnp_sirna_allocation.json`, `example_lnp_sirna_pre_topic_results.csv`, `example_lnp_sirna_pre_chapter_results.csv`, `example_lnp_sirna_pre_shorter_plan.md`), and `slides.html` (the 3-slide summary, with its `slides_assets/` folder). Every on-screen number traces to `simulation_summary.json` or the example files.
**Source status:** The quiz is **built and tested** (`src/roadmap_generator/assessment/topic_quiz.py`, 9 tests, `scripts/simulate_quiz_students.py`). It has been run on **simulated students only**: no real trainee has taken it. The choice of questions per topic is **open, waiting on the faculty reviewer**. **No question wording appears anywhere**: the sources contain topic titles, counts and scores only. This makes **no learning-outcome claim**.

Last week the 16 questions that did not fit were traced to two problems. The question bank is now mapped onto the approved reading order, so this week -

**I built the quiz that uses it: each topic in a student's plan gets a share of a 30-question quiz from how essential it is ("Read this first" counts twice as much as "Better to know"), each topic is scored with the faculty reviewer's own bands, and only topics answered perfectly are left out of the plan. Testing it showed a real trade-off: 30 questions can reliably check about 10 topics, or loosely check 30.**

The final beat sheet contains **10 beats**. The complete video is generated locally with the free Brutalist toolkit, delivered as a **4K 16:9 master**, reviewed end to end (including a PROOF skeptical-explainer pass).

## What was done this week

- **Built the quiz from the plan:** background topics and their tiers come from the approved reading order. Must read has weight 2, good to read weight 1, and curious extras are not quizzed.
- **Split 30 questions by those shares**, with at least 3 questions per must-read topic so a topic's score means something.
- **Scored each topic with the reviewer's bands** (100% No gaps, 67 to 99% Minor gaps, 34 to 66% Some gaps, under 34% Large gaps), and each chapter the same way, as in her quiz.
- **Shortened the plan carefully:** only a perfectly answered topic is left out. Gaps and untested topics stay.
- **Tested it with simulated students** on the LNP-siRNA and photothermal plans: one who knows everything, one with a single gap, and 2,000 random guessers.

## How this connects to the series

Week 20 mapped the question bank onto the reading order. Week 21 traced the 16 questions that did not fit. Week 22 turns the mapped questions into a quiz that changes the plan, which closes the loop from reading order to assessment.

---

<!-- BEGIN BRUTALIST REBUILD GUIDE -->

## Central question

> A student's plan has about 95 topics. Can 30 questions find the ones they already know, without luck fooling it?

The answer: partly. At 3 questions per topic the quiz is reliable but can check only 10 topics. At 1 per topic it checks 30, but a random guesser gets about 7 topics left out by luck. How to balance that is a decision for the faculty reviewer.

## Main ideas presented (10 beats)

1. **The hook.** The LNP-siRNA plan has 97 topics. A student surely knows some of them already. Which ones?
2. **Not every topic matters equally (framework-first).** "Read this first" topics are essential. "Better to know" topics help. Curious extras are optional. The quiz should reflect that.
3. **Topics get a share.** Must read counts 2, good to read counts 1. A topic's share is its weight over the total. In the LNP plan each must-read topic starts at about 2% of the quiz.
4. **But one question is not a test.** With one question per topic, a lucky guess looks like knowledge. So each must-read topic gets at least 3 questions.
5. **Scored the reviewer's way.** Each topic uses her bands: 100% No gaps, 67 to 99% Minor gaps, 34 to 66% Some gaps, under 34% Large gaps. Two right out of three is Minor gaps, not No gaps.
6. **Only a perfect score shortens the plan.** A topic with any gap stays, and so does every topic the quiz did not check. The plan only gets shorter when the evidence is clean.
7. **The worked example.** A simulated student with one gap: 10 topics checked, one Large gap, nine No gaps. The plan goes from 97 to 88, and the gap stays.
8. **The trade-off (the figure).** 3 per topic: 10 topics checked, 0.1 topics skipped by luck. 2 per topic: 15 and 0.6. 1 per topic: 30 and 7.5. Photothermal shows the same pattern.
9. **The honest boundary.** Simulated students only. The sample plans predate the faculty review. 24 questions wait on open fixes. The setting is the reviewer's call: 3 per topic, a longer quiz, or chapter-level scoring for some topics.
10. **Verdict / CTA.** A quiz that edits a plan has to be cautious. Leave out only what was proven, and say plainly what was not checked.

## Current implementation boundary

- **Built and tested; simulated students only.**
- **Questions per topic: open, faculty reviewer's decision.**
- Sample plans built before the faculty review (project topics still valid; to be rebuilt).
- 24 of 1,584 questions left out pending fixes (8 Chapter 2 introduction, 8 Chapter 9 overview, 8 matching format).
- **No question wording shown. No learning-outcome claim.**

## The reusable framework

1. **Weight the check by what matters:** essential topics earn more of a short quiz.
2. **Set a floor on evidence:** one question per topic cannot tell knowledge from luck.
3. **Score in the reviewer's language:** reuse the faculty bands rather than inventing new ones.
4. **Only remove what was proven:** untested is not the same as known.
5. **Measure the trade-off before choosing:** simulate guessers to see how often luck wins.

## Research grounding

The finding is a measured design trade-off, not a learning result: with a fixed 30-question budget, coverage (topics checked) and reliability (topics wrongly left out by guessing) pull in opposite directions. Measured with seeded simulated students (2,000 guessers per setting) on two sample plans. Details in `sources/topic_quiz.md` and `sources/simulation_summary.json`.

## Research prompt

> Research the "A Quiz That Shortens the Reading Plan" explainer. Begin with `sources/weekly_report_2026-12-26.md`, `topic_quiz.md`, `simulation_summary.json`, `topic_quiz_tradeoff.png` and the `example_lnp_sirna_*` files. Identify: tiers (must read weight 2, good to read weight 1, curious not quizzed); 30 questions; at least 3 per must-read topic; the four bands (100 / 67 to 99 / 34 to 66 / under 34); the leave-out rule (perfect only); LNP plan 97 topics, 33 must-read with questions; 3/2/1 per topic: 10/15/30 checked, 87/82/67 plan if everything known, 0.073/0.633/7.543 guesser topics left out; the one-gap example (97 to 88, gap kept); photothermal 93 topics, 26 must-read, same pattern; 1,560 gradable, 24 left out. Return a claim table with exact source lines. Do not invent numbers, never show question wording, never claim a real student took the quiz.

## Fact-check prompt

> Audit `beat_sheet.json` beat by beat against `sources/`. For each claim: beat ID, claim, verdict (SUPPORTED / QUALIFY / UNSUPPORTED / OUTDATED), evidence, source, correction. Attend to: 97 / 33 / 10 / 15 / 30; 87 / 82 / 67; 0.1 / 0.6 / 7.5 (rounded from 0.073 / 0.633 / 7.543); 97 to 88 with the gap kept; "about 2%" per must-read topic (2.08 in `example_lnp_sirna_allocation.json`); 2 of 3 = Minor gaps; photothermal 93 / 26; 2,000 guessers; simulated only; setting not yet decided; no question wording on screen.

## Typical commands

```bash
PYTHONUTF8=1 ".venv/Scripts/python.exe" runtime/scripts/generate_audio_kokoro.py "/abs/path/to/topic-quiz"
TMPDIR=d:/_remotion_tmp TEMP=d:/_remotion_tmp TMP=d:/_remotion_tmp \
  PYTHONUTF8=1 ART_REMOTION_SCALE=2 ART_REMOTION_CONCURRENCY=2 \
  python runtime/scripts/remotion_scenes.py "/abs/path/to/topic-quiz"
```

## Beat-sheet and visual rules

- `beat_sheet.json` is the source of truth; audio duration is the clock.
- Introduce the three tiers (B01) before any numbers.
- B07 is `topic_quiz_tradeoff.png`. B06 shows the worked example from `example_lnp_sirna_pre_topic_results.csv` and `example_lnp_sirna_pre_shorter_plan.md` (topic titles and bands only). Each claim beat holds its figure >=2s.
- **TEAL = must read / "Read this first", SLATE = good to read / "Better to know", GOLD = curious extra, BLUE = the trade-off figure, CRIMSON = a gap / luck fooling the quiz, ORANGE = the open decision.**
- **Never show question text, answer options, answers or question IDs.** Topic titles from the textbook are fine. Refer to the reviewer as "a faculty reviewer".
- Never say a real student took the quiz; never claim a learning gain; never present the questions-per-topic setting as decided.

## Voice and narration

Kokoro `af_bella` ("Bella"); register pragmatist / skeptical-explainer; greeting "Hello, fellows"; sign-off "This is Satwik for Humanitarians AI."

## Useful project files

- `sources/` - frozen story source (weekly report, method writeup, simulation summary, trade-off figure, and the LNP-siRNA worked example; no question wording)
- `output/topic-quiz/` - PREMISE, SOURCES, NARRATION-GATE-P, PEDAGOGY, VISUAL-PLAN, FACT-CHECK, beat_sheet.json, mp3/, media/, `_qc/` (frames + REPORT.md), and `email_week22_topic_quiz.md`
- `output/topic-quiz/week22_topic-quiz_dec26.mp4` - the 4K 16:9 master

## Build result for this report

- **Built.** `output/topic-quiz/week22_topic-quiz_dec26.mp4`
- **Style:** process-teaching cut — the journey (tiers → weighted share → the ≥3 floor → bands → "only perfect shortens the plan" → a worked example → the trade-off → the open decision and honest boundary), told for someone who has never set up a background quiz, while still landing the key numbers.
- **Format:** 3840×2160, 30 fps, 10 beats. Duration 177.45 s audio / 177.6 s container (2:57).
- **Loudness:** mean −20.8 dB, max −1.5 dB.
- **Gate:** PROOF complete — PEDAGOGY `VERDICT: PASS` and FACT-CHECK `VERDICT: PASS` (no corrections) signed before audio (GATE P).
- **Beats (composition · seconds):** B00 ClaudeComposerAsk 17.73 · B01 W22Tiers 16.19 · B02 W22Shares 17.49 · B03 W22Floor 17.17 · B04 W22Bands 17.86 · B05 W22OnlyPerfect 14.34 · B06 W22WorkedExample 18.88 · B07 W22Tradeoff 21.31 · B08 W22Boundary 22.59 · B09 ClaudeTitleOutro 13.89.
- **QC:** 10/10 PASS — frames at ~86% of each beat inspected by eye, every number checked against `sources/` (`simulation_summary.json`, `example_lnp_sirna_*`). See `output/topic-quiz/_qc/REPORT.md`.
- **Constraints honoured:** no question text/options/answers/IDs on any beat; topic titles only (e.g. "Cellular Organelles and Their Functions"); reviewer unnamed; students shown as simulated; questions-per-topic framed as the reviewer's open decision; 24 of 1,584 questions held; no learning-outcome claim; the explainer email does not appear in any beat.
- **Audio fix:** B03's source narration peaked hot (−0.0 dB); a peak limiter (`alimiter=limit=0.84`, ≈ −1.5 dB) was applied to the master audio only (video copied losslessly).
- **Not published** — master stays in the reel folder (toolkit rule 6).

## Current limitations

- simulated students only;
- the questions-per-topic setting is not decided;
- sample plans predate the faculty review;
- 24 questions left out pending fixes;
- no question wording shown, by design;
- **no learning-outcome claim.**

## Future work

- get the reviewer's choice on questions per topic (or quiz length, or chapter-level scoring);
- apply the Chapter 2 and matching-format fixes and rebuild the sample plans on the approved order;
- run the quiz with real trainees and compare pre and post.

## Final human checklist

- Does B01 introduce the three tiers before any numbers?
- Does B07 show both panels of the trade-off figure with the right numbers?
- Is there no question wording or question ID anywhere?
- Is the setting presented as the reviewer's open decision?
- Is it clear the students are simulated?
- Every figure traceable to `sources/`? No learning-outcome claim?
- Did a human watch the full output, and has an authorized reviewer approved publication?

## Publication note

The final MP4 is shared separately with the Humanitarians AI publishing team. A successful local build is not itself permission to publish.

<!-- END BRUTALIST REBUILD GUIDE -->
