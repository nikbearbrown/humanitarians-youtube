# Script draft v1: progress update, week of 2026-12-14

Drafted 2026-12-19/20 by Claude Code; approved for recording 2026-12-21.
- **Editing.** Edit "On screen" (the card headline; \n = new line) and "Narration" freely. "Visual" says what the card shows.
- **Sources.** `research/claimcheck-explore/README.md`, `results/tables.md` and `VERIFICATION.md` on branch `feat/claimcheck-explore` (commit 4da7fa7), plus the local draft REPORT.md for this week. Every number is in FACTCHECK.md.
- **Length.** About 330 words, roughly 2 min.

## B00 cold open
On screen: Progress update: week of Dec 14\nNilay R. · Humanitarians AI
Visual: title card + AI-voice disclosure.
Narration: Hi, I am Nilay and this video is about what I learned this week: whether hallucination checkers let true but unsupported sentences slip through.

## B01 the question
On screen: True, but not in the source
Visual: DIAGRAM. Source → answer; one phrase highlighted, tagged "true, but not in the source". Label: RAGTruth `implicit_true`.
Narration: The RAGTruth dataset labels some hallucinations as true. The source doesn't say them, but the annotators judged them correct. I wanted to know how automatic checkers treat those sentences.

## B02 how it was checked
On screen: Built, then checked
Visual: checklist: numbers re-run, predictions committed first, demo tested. Footnote: "Train split only. Test split kept for my blind audit."
Narration: An AI agent built and ran this week's experiment, on the training data only. Then I verified it: I re-ran the numbers, confirmed the predictions came before the results, and tested the demo.

## B03 result
On screen: They flag these sentences less
Visual: CHART. Bars for MiniCheck and FactCG in QA and Summary: implicit_true vs other unsupported flag rates (QA 66.0 vs 82.7 and 77.3 vs 87.3; Summary 49.6 vs 68.7 and 65.2 vs 82.7). Footnote: RAGTruth train, 95% CIs in the report.
Narration: Two checkers that were never trained on RAGTruth flagged these true sentences ten to nineteen points less often than other unsupported sentences, in question answering and summaries.

## B04 the catch
On screen: True, or just subtle?
Visual: DIAGRAM: "lower flag rate" ← "because it's true?" / "because it's subtle?". Stat: "only 84 controls".
Narration: But there's a catch. In RAGTruth, almost every subtle unsupported label is also a true one. So I can't tell whether the checkers miss them because they're true, or because they're subtle.

## B05 are the labels right?
On screen: Only 40% held up
Visual: CHART: segmented bar of 60 labels: 24 true, 15 nothing to check, 9 in the source, 5 false, 7 couldn't check. Tag: "AI-judged, not yet verified by me".
Narration: Next, an AI agent checked sixty of these labels against the web. Only forty percent held up as true and not in the source. Some were actually in the source, and five were false. I haven't verified that part myself yet.

## B06 next
On screen: A swap test, and why RAGTruth can't run it
Visual: DIAGRAM: same sentence, one fact swapped: true version vs false version → checker. Funnel: 85 candidates → 29 usable pairs, gate 60. Tag: "AI-built, not yet verified by me".
Narration: The clean test is to hold the sentence fixed and swap only one fact, true against false. An AI agent tried to build those pairs from RAGTruth. Out of 85 candidates, only 29 survived the checks, below the 60 set in advance, so the test didn't run. A dataset built for this, like the WiCE pilot, is the next step. Thanks for watching.
