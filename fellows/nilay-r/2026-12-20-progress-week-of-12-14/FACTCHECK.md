# FACTCHECK — progress week of 2026-12-14

All research sources are on branch `feat/claimcheck-explore`, commit 4da7fa7 (not pushed yet). Status key: **verified by Nilay** = a VERIFICATION.md step he ran; **Claude-checked** = Claude Code re-checked it against the source; **reported** = not verified; **general** = a plain description, no result claimed.

| Beat | Claim | Evidence | Status |
|---|---|---|---|
| B01 | RAGTruth labels some hallucination spans as true but not in the source (`implicit_true`). | Niu et al., ACL 2024, https://aclanthology.org/2024.acl-long.585/ ; `research/claimcheck-explore/README.md`, "The question". | general (dataset description) |
| B02 | The experiment ran on train only. | `claimcheck/data.py` train-only assert. | verified by Nilay (step 1) |
| B02 | An AI agent built and ran the experiment; Nilay re-ran the numbers, checked the prediction timing and tested the demo. | `VERIFICATION.md` table, steps 1–4 and 7 by Nilay, 5–6 by Claude. | verified by Nilay |
| B03 | Two RAGTruth-free checkers flag implicit_true sentences 10–19 points less in QA and Summary. Chart values: MiniCheck QA 66.0 vs 82.7, Summary 49.6 vs 68.7; FactCG QA 77.3 vs 87.3, Summary 65.2 vs 82.7. | `results/tables.md` rows minicheck_sentence_flag and factcg_sentence_flag; gaps −16.7, −19.0, −10.0, −17.4. | numbers verified by Nilay (step 4); reading reported |
| B04 | Almost every subtle unsupported label in QA/Summary is implicit_true; only 84 controls. | README, "Checks added after seeing the results". | reported |
| B05 | 60 labels checked by AI: 24 true (40%), 15 nothing to check, 9 in the source, 5 false, 7 couldn't check. | `label-check/resolved.tsv`, README Part 2 table. | reported; 6 of 60 re-checked by Claude Code |
| B06 | A controlled swap separates truth from subtlety; 85 candidates gave 29 usable pairs, below the pre-set gate of 60, so no checker ran. | `research/swap-control/PLAN.md` (commit cf018a9, gate fixed before judging) and `README.md`, `yield.tsv` (commit 2f0e134), branch feat/swap-control. | reported (AI-built, not verified by Nilay) |
