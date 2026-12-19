# FACTCHECK — policy-decompilation-evaluation

Claims were checked against `results/SUMMARY.md` in https://github.com/maitripasale/policy-decompilation.

| # | Claim (beat) | Verdict | Source |
|---|---|---|---|
| 1 | Seeds: decompile 500–529, test 1000–1099, training eval 2000–2019, final test 3000–3099 used once; 95% intervals; git commit and versions recorded (B01) | TRUE | `src/evaluate.py`; SUMMARY.md ("held-out final test (seeds 3000-3099)") |
| 2 | 3 independent agents per environment, 9 total (B02) | TRUE: "3 independently trained agent(s), seeds 0, 1, 2" for each environment | SUMMARY.md |
| 3 | Hand rules written before any result; random baseline (B02) | TRUE: "written before any result was seen" | SUMMARY.md |
| 4 | Final test, perfect games: CartPole certified 300/300, tree d8 0, hand 0; Acrobot 300/300, 28, 0; MountainCar 274/300, 16, 0 (B03) | TRUE | SUMMARY.md, "Final test, pooled" column |
| 5 | CartPole final-test same move: certified 100.00%, tree d8 93.20%, hand rule 85.33%, random 49.78% (B04) | TRUE | SUMMARY.md |
| 6 | All 35 MountainCar certified misses are float32 ties (B05) | TRUE: weights certified, 35 disagreements, 100.0% float32 tie | SUMMARY.md disagreement table (MountainCar) |
| 7 | Misses on agents 1 and 2 (B05) | TRUE: seed 0 100/100; seeds 1, 2 85/100 | SUMMARY.md |
| 8 | Tree mistakes 4.6–5.6× more common at close calls on CartPole and Acrobot (B06) | TRUE: CartPole ×4.6 (d4), ×5.6 (d8); Acrobot ×4.6 (d4), ×4.9 (d8) | SUMMARY.md disagreement tables |
| 9 | Rounding errors almost all close calls (B06) | TRUE: CartPole 4-digit 100.0%, 3-digit 99.8%; Acrobot 95.7%, 100.0% | SUMMARY.md |
| 10 | 4 digits: 89 / 73 / 56 of 100 CartPole games perfect; 3 digits: 1–25 (B06) | TRUE | SUMMARY.md, CartPole seeds 0/1/2 |
| 11 | 79 tests passing (B07) | As reported by the fellow (pytest count; the files define 66 test functions, some parametrized) | `tests/` |
| 12 | Explorer: side-by-side play, mismatch timeline, live rounding and code editing checked against the network (B07) | As built: `app/` (server + web), `python cli.py app` | Repo |
