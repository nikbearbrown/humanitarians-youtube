# Script draft v1: How do you check a fact-checker?

Drafted 2026-12-19/20 by Claude Code; approved for recording 2026-12-21.
Topic chosen from the data: false alarms, misses, thresholds and AUROC are what the claim-check results needed to explain, and no earlier video covered them (01 proposal, 03 RAG, 05 hallucinations).
Sources: `research/claimcheck-explore/results/tables.md` and `auroc.json` (commit 4da7fa7); MiniCheck (Tang, Laban, Durrett, EMNLP 2024). Every number is in FACTCHECK.md.
About 360 words, roughly 2 min 15 s.

## B00 cold open
On screen: How do you check a fact-checker?\nNilay R. · AI explainer · Humanitarians AI
Visual: title card + AI-voice disclosure.
Narration: Hi, I am Nilay and this video is about how you check a fact-checker: how to tell whether an AI tool that flags unsupported sentences is any good.

## B01 two ways to be wrong
On screen: Two ways to be wrong
Visual: DIAGRAM, 2x2 grid: rows "really unsupported / really supported", columns "flagged / not flagged". Cells: hit, miss, false alarm, correct pass.
Narration: A checker can be wrong in two ways. It can miss a sentence that really isn't supported. Or it can raise a false alarm on a sentence that's fine. A good test counts both.

## B02 the threshold
On screen: A score, then a line
Visual: DIAGRAM: a 0-to-1 support scale with a line at 0.5; sentences as dots on either side.
Narration: Most checkers don't say yes or no. They give each sentence a support score between zero and one, and someone picks a line. Below the line, flagged. This project used 0.5 for every checker.

## B03 false alarms depend on the data
On screen: Same checker, very different false alarms
Visual: CHART: MiniCheck's flag rate on clean sentences: Summary 10.7%, QA 32.7%, Data2txt 60.0%. Footnote: RAGTruth train, 150 clean sentences per task.
Narration: Moving the line trades misses for false alarms. And the same line behaves differently on different data. On clean sentences, the checker MiniCheck raised false alarms on about one in ten news-summary sentences, one in three answers to questions, and six in ten descriptions of business records.

## B04 AUROC
On screen: AUROC: one number for every line at once
Visual: DIAGRAM: pick one sentence from each group at random → "does the checker score the right one lower?" → 0.5 = coin flip, 1.0 = always.
Narration: To compare checkers without picking a line, researchers use a number called AUROC. Pick one sentence from each of two groups at random. AUROC is how often the checker gives the right one the lower score. Half means a coin flip. One means always.

## B05 my case
On screen: 0.62: better than a coin flip, not by much
Visual: CHART: AUROC bars, MiniCheck QA 0.62, Summary 0.63, Data2txt 0.57. Tag: "AI-run analysis, not yet verified by me".
Narration: In my project the two groups were unsupported sentences, true ones versus other ones. MiniCheck's AUROC was about 0.6: it does treat true unsupported sentences as more supported, but only somewhat.

## B06 takeaway
On screen: Ask three questions
Visual: checklist: "How many misses?" / "How many false alarms, on data like mine?" / "How does it rank, whatever the line?"
Narration: So before trusting a fact-checker, ask three things. How often does it miss? How often does it raise false alarms on data like yours? And how well does it rank, whatever line you pick? Thanks for watching.
