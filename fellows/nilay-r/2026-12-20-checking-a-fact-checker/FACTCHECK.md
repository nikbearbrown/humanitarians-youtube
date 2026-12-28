# FACTCHECK — how do you check a fact-checker?

Research sources are on branch `feat/claimcheck-explore`, commit 4da7fa7 (not pushed yet). Status key as in videos/05, plus **numbers verified by Nilay** = VERIFICATION.md step 4 (re-computed tables), **reported** = not verified.

| Beat | Claim | Evidence | Status |
|---|---|---|---|
| B01 | A checker can miss unsupported content or raise false alarms on supported content. | Standard definition (confusion matrix); no result claimed. | general |
| B02 | Checkers give a support score in [0, 1]; flagged below a threshold; 0.5 used for every checker in this project. | `claimcheck/detectors.py` (scores), README "How each checker is scored" (support < 0.5 = flagged); MiniCheck outputs a support probability (Tang, Laban, Durrett, EMNLP 2024, https://aclanthology.org/2024.emnlp-main.499/). | verified (code) |
| B03 | MiniCheck flagged 10.7% (Summary), 32.7% (QA), 60.0% (Data2txt) of clean sentences. | `results/tables.md`, row minicheck_sentence_flag, clean column (n = 150 each). "Business records" = Data2txt sources are structured Yelp business data (README, P-E note: "JSON business records"). | numbers verified by Nilay (step 4) |
| B04 | AUROC = probability a randomly chosen item from one group gets a lower score than one from the other; 0.5 = chance, 1 = perfect. | Standard definition (equivalent to the Mann–Whitney U statistic / n1·n2). | general |
| B05 | MiniCheck AUROC 0.62 / 0.63 / 0.57 (QA / Summary / Data2txt): implicit_true sentences scored as more supported than other unsupported ones. | `results/auroc.json`; README "Without the 0.5 threshold". Check: AUROC was not listed among the step-4 numbers in VERIFICATION.md; treat as reported until re-checked. | reported |
| B06 | Three-question checklist. | Summary of B01–B05; no new claim. | general |
