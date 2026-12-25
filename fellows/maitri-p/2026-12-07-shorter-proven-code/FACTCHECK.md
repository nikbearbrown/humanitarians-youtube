# FACTCHECK — shorter-proven-code

Claims were checked against `results/SUMMARY.md` in https://github.com/maitripasale/policy-decompilation (commits `6db8a1b`–`2e8968a`).

| # | Claim (beat) | Verdict | Source |
|---|---|---|---|
| 1 | Last week's exact code was up to almost 10,000 nodes (B00) | TRUE: Acrobot 9,837 / 9,805 / 9,809 | SUMMARY.md, per-agent detail |
| 2 | CROWN-style linear bounds are never looser than interval bounds; more neurons proven fixed fold away (B01) | TRUE by construction (fellow's implementation); switching neurons e.g. MountainCar 52 → 31, 45 → 36, 28 → 15 | SUMMARY.md, "Tighter bounds and certified rules" |
| 3 | MountainCar exact code 6,473 → 2,930 (−55%), 5,592 → 3,689 (−34%), 2,692 → 750 (−72%) (B02) | TRUE | SUMMARY.md |
| 4 | "Just as faithful as before" (B02) | TRUE: tight agreement equals certified agreement per agent (100.00% / 99.92% / 99.89%; the last two are last week's float32 ties) | SUMMARY.md |
| 5 | CartPole and Acrobot: no change (B02) | TRUE: CartPole 24 → 24 neurons (+0%); Acrobot formula +0% | SUMMARY.md |
| 6 | Certified rules: one-line answer where the network is proven to pick one action, shared exact formula elsewhere (B03) | TRUE | `src/` compact certified decompiler, commit `6db8a1b` |
| 7 | States decided by one rule: MountainCar 65–96%, CartPole 30–50%, Acrobot 3–9% (B04) | TRUE: MountainCar 65.1–96.0%; CartPole 29.6–49.6% (test), 30.2–49.6% (final); Acrobot 2.5–9.1% (test), 2.8–8.1% (final) | SUMMARY.md |
| 8 | Per-region formulas made CartPole 1,650 → 66,000 nodes; inlining made Acrobot 9,809 → 9,975 (B05) | As reported by the fellow (intermediate versions, not in the final results) | Fellow's notes |
| 9 | MountainCar v2 test returns −109 / −133 / −102 (was −138 / −200 / −185) (B06) | TRUE: −109.2 / −132.7 / −102.4 (was −138.3 / −200.0 / −185.3) | SUMMARY.md, per-agent detail |
| 10 | v2 certified code 300/300 held-out games (was 274/300) (B06) | TRUE: final test pooled 300 of 300 | SUMMARY.md, MountainCar-v0_v2 |
| 11 | 104 tests passing, 25 new; all 12 agents re-run, earlier numbers reproduced (B07) | As reported by the fellow (pytest count; files define 79 test functions, some parametrized) | `tests/` |
| 12 | Rules program longer in total (B08) | TRUE: e.g. CartPole 1,650 → 3,114 / 3,754 / 3,402 | SUMMARY.md |
| 13 | CartPole 22–24 of 24 and Acrobot 51–64 of 64 neurons switch on visited states (B08) | As reported by the fellow | Fellow's analysis |
