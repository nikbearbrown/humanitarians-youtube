# FACTCHECK — rl-learning-by-trial

Every number in the video comes from running `code/qlearn_grid.py` (seed 7, pure Python, no libraries). Its output is saved in `code/results.json`. Run `python code/qlearn_grid.py` to reproduce it.

| # | Claim (beat) | Verdict | Source |
|---|---|---|---|
| 1 | Every agent gets a score after each move; nobody gives it the answers (B00, B01) | TRUE: the standard agent–environment framing (agent, state, action, reward) | Sutton & Barto, *Reinforcement Learning: An Introduction*, ch. 3 |
| 2 | Demo: 5×5 grid (3 walls, start top-left, goal bottom-right in the code); +10 goal, −1 wall/edge, −0.1 per step (B01) | TRUE: as written in the script (`WALLS = {(1,1),(2,3),(3,1)}`) | `code/qlearn_grid.py` |
| 3 | The loop is see state → pick action → get reward → update a table of move values; this is Q-learning (B02) | TRUE: tabular Q-learning, α = 0.5, γ = 0.9 | Watkins & Dayan (1992); the script |
| 4 | Games 1–10: 98.5% of moves random; 71.9 steps on average to reach the goal (B03) | TRUE: 10-game averages from the log | `results.json` (explore_pct, steps) |
| 5 | The chance of a random move falls to 5% by game 200 (B03) | TRUE: ε decays linearly from 1.0 to 0.05; 0.055 at game 200, 0.05 from game 201 | `results.json` (epsilon) |
| 6 | Next to the goal, moving down is worth 10.0; at the start the best moves are worth 4.26 (B04) | TRUE: Q(3,4)[down] = 10.0; Q(0,0)[down] = Q(0,0)[right] = 4.26 | `results.json` summary |
| 7 | Average steps: 71.9 (games 1–10) → 15.0 (91–100) → 8.6 (291–300) (B05) | TRUE | `results.json` log |
| 8 | The learned path is 8 steps, the shortest possible on this grid (B05) | TRUE: the greedy path is 8 moves; 8 is the Manhattan distance from (0,0) to (4,4), so nothing can be shorter | `results.json` greedy_path |
| 9 | Average score per game: −24.0 → +8.88 (B06) | TRUE: games 1–10 vs 291–300 | `results.json` log |
| 10 | Game agents and robots use the same idea with a neural network in place of the table (B06) | TRUE: deep Q-networks, e.g. Mnih et al. (2015), Atari | Mnih et al., *Nature* 518 (2015) |
| 11 | Narration says "seventy two" for 71.9 and the card shows 8.88 | Rounding, labelled; the cards show the exact values | — |

**Note:** the last 10 games average 8.6 steps, not 8.0, because 5% of moves are still random exploration. The greedy (best) path is exactly 8.
