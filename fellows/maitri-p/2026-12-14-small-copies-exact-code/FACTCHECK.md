# FACTCHECK — policy-decompilation-smaller-copies

All numbers checked against [maitripasale/policy-decompilation](https://github.com/maitripasale/policy-decompilation) at commit `2d471d9` ("Re-run benchmarks with smaller networks; add final report"): `FINAL_REPORT.md` §3.2–§5 and `results/SUMMARY.md` (Smaller networks tables).

| # | Claim (beat) | Verdict | Source |
|---|---|---|---|
| 1 | Last week's exact code: CartPole 1,650, Acrobot ~9,800 AST nodes (B00, B03) | TRUE: 1,650 / 1,650 / 1,656 and 9,837 / 9,805 / 9,809 | FINAL_REPORT §3.2; SUMMARY |
| 2 | On visited states, 22–24 of 24 CartPole and 51–64 of 64 Acrobot neurons switch (B01) | TRUE | FINAL_REPORT §3.2 |
| 3 | Small copies have 4–16 neurons, trained by imitation (DAgger) on seeds never used for evaluation (B02) | TRUE: seeds 4000–4229, disjoint from every evaluation seed. CartPole used 4 / 6 / 8 neurons; Acrobot and MountainCar 4 / 8 / 16 | SUMMARY (Smaller networks note); FINAL_REPORT §3.3 |
| 4 | Each copy's code equals the copy on 100% of test steps (B02) | TRUE: checked for all 27 small networks | FINAL_REPORT §3.3 |
| 5 | CartPole 1,650 → ~390 (8 neurons); Acrobot ~9,800 → ~1,210 (16); MountainCar 2,022–7,623 → ~700 (16) (B03) | TRUE: 392 / 392 / 390; 1,207 / 1,203 / 1,211; 720 / 718 / 627 | SUMMARY; FINAL_REPORT §3.3 |
| 6 | "3 to 11 times shorter" (B03 card) | TRUE per agent for the copies shown: 2.8× (MountainCar agent 1, 2,022 → 718) up to 10.6× (MountainCar agent 0, 7,623 → 720). The report's "4–30×" covers all copies including 4-neuron ones, so it isn't used here | computed from SUMMARY |
| 7 | Same move as the original: CartPole 99.5%, MountainCar 99.0%, Acrobot 97.2% (B04) | TRUE: 99.54% / 98.97% / 97.16%, held-out final test, 3 agents | FINAL_REPORT §3.3 |
| 8 | CartPole copies score 500 every game (B05) | TRUE: 8-neuron copies, return 500.0 on all 3 agents ("Yes, 500 every time") | FINAL_REPORT §3.3; SUMMARY |
| 9 | Acrobot copies play as well as the original (B05) | TRUE as the report states ("Yes"). Returns: −87.4 vs −86.4, −86.0 vs −85.0, −85.5 vs −82.6, within a few points | FINAL_REPORT §3.3; SUMMARY |
| 10 | Every MountainCar copy reaches the flag; the depth-8 tree fails on 2 of 3 agents (B05) | TRUE: copies −111.6 / −132.7 / −102.2; tree −200.0 (never reaches the flag) on agents 1 and 2 | SUMMARY; FINAL_REPORT §3.3 |
| 11 | Benchmark re-run on all 9 agents; explorer and demo updated; final report written (B06) | TRUE: commits `2d471d9`, `56fa733`, `40f11eb`; FINAL_REPORT.md | repo history |
| 12 | Short code is exact for the copy, not the original; agrees on 95–99.5% of moves (B07) | TRUE | FINAL_REPORT §4–§5 |
| 13 | Perfect whole games: 85, 50, 114 of 300 (B07) | TRUE: CartPole 8 neurons 85/300, Acrobot 16 neurons 50/300, MountainCar v2 16 neurons 114/300 | FINAL_REPORT §3.3 |

**Corrected from the notes:**
- The notes said copies of "4, 8 and 16 neurons". CartPole's were 4 / 6 / 8, so the video says "four to sixteen neurons".
- The notes said the copies "rarely" match a whole game perfectly. The report says that only about the 4-neuron copies, so the video gives the real counts instead.
