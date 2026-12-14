# FACTCHECK — agent-results
All numbers: agentic-repl-v2 RESEARCH_PLAN §16 (one run per system; logs/once_runs.json).
| Beat | Claim | Source | Status |
|---|---|---|---|
| B01 | Each test run once, on unseen (sealed) questions, no second tries | §8 rule 1; §16 | ✅ |
| B02 | Agent frozen before testing; same model (DeepSeek V4.1 Flash), same BM25 index, same grading; IRCoT, retrieval, memory, agent | §16 intro; §14 frozen 2026-11-23; §16.2 item 1 | ✅ |
| B03 | MuSiQue test 1,000: 74.5 / 66.0 / 56.2 / 44.2; +8.5 over IRCoT | §16.1 | ✅ |
| B04 | Clean subset 558: 59.7 / 48.2 / 31.2; +11.5 over IRCoT | §16.1 | ✅ |
| B05 | HotpotQA 91.5 vs 87.8; clean 75.0 vs 66.1; LV-Eval 13.7 vs 12.1, p = 0.69, no difference | §16.1 | ✅ |
| B06 | "Gap much bigger on harder questions" (vs IRCoT: 4.4 / 13.0 / 12.7 pts at 2/3/4 steps; vs retrieval 14.9 / 21.8 / 22.3). Approved wording "widest on the hardest" changed: not true vs IRCoT (3-step 13.0 > 4-step 12.7). Four-step: agent 96, IRCoT 75, retrieval 59 of 166 (also 2-step 405/382/328 of 518; 3-step 244/203/175 of 316) | §16.1 by number of steps | ✅ |
| B07 | Correct and supported 547 / 326 / 137; out-of-steps answers (322 of 1,000) graded without the check | §16.1 citations; goal 3 | ✅ |
| B08 | 73.5 untouched tuning (200), 75.0 held-out, 74.5 test | §16.1 overfitting check | ✅ |
| B09 | $0.0092 / $0.0031 / $0.0011 per question; ≈3× and ≈8× (2.97, 8.36) | §16.1 cost | ✅ |
| B10 | DocFinQA test v1 58.9 vs retrieval 58.5 (p = 0.77); v1 tuned on MuSiQue only; guard rule §8.4 not applied; audit: searched question wording not table items, ran out of steps | §16.1; §16.2 items 3–4 | ✅ |
| B11 | v2: number-question guide + half-limit reminder, 15 steps; tuned on val 51–100 (50), confirmed on 101–300 (200); test 62.1, +3.7 over retrieval; not run on MuSiQue; v1 stays default | §16.2 item 4; §16.1 | ✅ |
| B12 | Not run: embedding retrieval, RLM-style ablation, second seed, GLM cross-model check | §16.2 items 1–2 | ✅ |
