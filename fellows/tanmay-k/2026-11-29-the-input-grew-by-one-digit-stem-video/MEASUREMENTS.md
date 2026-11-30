# Week 33 — MEASUREMENTS (own code: `experiment/knapsack.c`, raw output `experiment/measurements.csv`)

Machine: this Mac, `clang -O2`, one thread, 2026-11-27. Seeded xorshift data (seed 424242), n = 50 items, item weights 1% to 11% of W,
values 1 to 1000. Each capacity run 5 times, the median is reported.

## Correctness (before any timing was trusted)
200 random small instances (12 to 20 items): the 1-D table, an independent 2-D table and brute force over all subsets gave
the same optimum on **200 of 200**. Every timed run gave the same answer on all five repeats. The number of cells counted by
the program equals the number predicted from the weights (sum of W - w_i + 1) at every W.

## Result
| W | digits | cells filled | cells vs previous | median time | time vs previous | ns per cell |
|---:|---:|---:|---:|---:|---:|---:|
| 1,000 | 4 | 47,047 | — | 0.000015 s | — | 0.32 |
| 10,000 | 5 | 472,854 | 10.05x | 0.000137 s | 9.1x | 0.29 |
| 100,000 | 6 | 4,706,430 | 9.95x | 0.001373 s | 10.0x | 0.29 |
| 1,000,000 | 7 | 47,243,424 | 10.04x | 0.012696 s | 9.2x | 0.27 |
| 10,000,000 | 8 | 467,036,505 | 9.89x | 0.190053 s | 15.0x | 0.41 |
| 100,000,000 | 9 | 4,687,981,229 | 10.04x | 2.428557 s | 12.8x | 0.52 |

## Rerun (same day, `experiment/measurements_rerun.csv`)
Cells, answers and the 200/200 correctness check are identical (the program is deterministic). Times: 10^7 took 0.1758 s (13.7x the 10^6 rung, first run said 15.0x) and 10^8 took 2.224 s
(12.7x, first run 12.8x). The first run's 15.0x was partly noise at 10^7. **Stable statement: the last two rungs cost about 13x per digit, ten before that.** Use the rerun figures
(0.176 s and 2.22 s) in the film, and say "about two seconds" for the last rung.

## What this supports, and what it does not
- **Supported:** the **work (cells) grows by a factor of ten, within 1.1%, for every extra digit of W**. The input grew by one digit each time.
- **Not as tidy:** the **time** is about 9x to 10x per digit up to W = 10^6, then 15x and 13x. Cost per cell rises from about 0.3 ns to
  0.5 ns once the table (8 bytes per entry; 80 MB at 10^7, 800 MB at 10^8) no longer fits in the machine's caches. Likely cause, not isolated here;
  the film may say "more than ten times" for the last two rungs, and must not say "exactly ten times slower" for time. Say the cell count is the clean ten.
- **Not measured:** other machines, other item counts, other data shapes, any approximation scheme. The weights scale with W by construction, so the table
  is 94% as large as n x W; state this when quoting the cell counts.
- n = 50 is an arbitrary round choice made before running; no other n was tried.

## For the film (numbers safe to say once FACTCHECK signs them)
Digits 4 to 9, cells 47 thousand to 4.7 billion; each added digit multiplies the cells by ten; the last rung takes about two and a half seconds.
