# FACTCHECK: progress update, week of 2026-12-21

Sources are pushed on the research repo. **Reported** = AI-run result, not yet independently verified by Nilay.

| Beat | Claim | Evidence | Status |
|---|---|---|---|
| B01 | RAGTruth counts true-but-unsupported spans as hallucinations; other benchmarks count them as fine. | `paper/evidence.md`, docs/paper-draft 549157c (RAGTruth, FaithBench) | checked by AI against the papers |
| B02 | The rule moves AUROC by at most 0.036. QA strict → left out: LettuceDetect 0.957 → 0.963, HHEM 0.894 → 0.901, MiniCheck 0.794 → 0.830. QA order unchanged; Summary HHEM vs MiniCheck not settled. | `lenient-auroc-results.md`, docs/lenient-rule-plan 48c4174 | reported, tagged on screen |
| B03 | Flagged vs other unsupported 0.56–0.66; other unsupported vs clean 0.80–0.98. | same file, point 3 | reported, tagged on screen |
| B03 | AI raters judged about a third of flagged spans true (56 of 180). | `flag-by-verdict-results.md`, feat/flag-by-verdict 8dffa02 | reported, tagged on screen |
| B04 | 101 test labels: QA 46, Data2txt 44, Summary 11; six verdicts; GENERIC asked third. | `test-counts.txt` 94831de; `codebook.md` and its 2026-12-27 amendment, e9c94bf | script output; codebook text |
| B05 | Predictions committed and AI-assisted; pilot not run yet. | `predictions.md`, b1fb797 and e9c94bf | commit |

**Changed in review:** B02 "ranking didn't change at all" narrowed to QA; B03 "can't tell them apart" softened to "barely"; B04 "before I look at a single one" removed, because 6 test spans had been seen earlier.
