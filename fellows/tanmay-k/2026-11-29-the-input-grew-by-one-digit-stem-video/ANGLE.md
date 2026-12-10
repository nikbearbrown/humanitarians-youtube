# Week 33 topic video — ANGLE (final, 2026-11-30)

**Topic:** `claude-for-design/knapsack-pseudopolynomial` (library film: "Knapsack's Hidden Exponential: One Zero, Ten Times Slower").
**Formats:** one 16:9 long film (3840x2160, 3:41) and one 9:16 Short (2160x3840, 1:50), each with its own script, not a cut.
**Title:** "The Input Grew by One Digit" (kept by Tanmay, 2026-11-27).

## Thesis (measured in our own program, `MEASUREMENTS.md`)
The standard dynamic-programming knapsack fills about (number of items) x (capacity W) table cells. Add one zero to the capacity and the work is ten times larger, but the written size of the problem grew by one digit: the work follows the **value** of W, the input's size is the **length** of W. In our runs (50 items, capacity 1,000 to 100,000,000) every added zero multiplied the cells by between 9.89 and 10.05; the clock followed at about 9 to 10 times per zero up to a million and about 13 times after that (a cache effect we guessed and did not test). Teachable move: before calling an algorithm fast, ask what its input is, the value of a number or the digits that write it down.

## What the library film states, and what ours adds
The library film states only its title claim and runs a generic slider simulation with no measured numbers. Ours adds: a counted ladder of six capacities, the correctness check (three methods agree on 200 of 200 small problems; counted cells equal predicted cells), the timing and its honest 13x, the definition (pseudo-polynomial: polynomial in the value, not in the length) and the textbook boundary (weakly NP-hard; 3-Partition is strongly NP-hard, so "unless P equals NP" no such table trick exists for it).

## Shape
- **Long (11 beats):** the extra zero; what was built; the problem and the table, with the question "is the size the capacity itself or the digits?" asked before any run; the counted ladder; how clean the ten is; the clock; the wrong ruler; a paper sum for ten billion (arithmetic, not run); where this sits in the textbooks; what this is not; a three-step task.
- **Short (7 lines, one scene):** the extra zero, the problem, the table, the ladder, the wrong ruler, the check, the question "fast against what?". A persistent strip (capacity | digits | cells) carries one object through every line and back to the first frame for the loop.

## Uniqueness (five axes, against every earlier film of ours, Weeks 15 to 32)
- **Claim:** the first algorithm-cost claim of ours; no earlier narration uses the words knapsack, pseudo-polynomial or exponential.
- **Teachable move:** "ask what the input is, value or length". Nearest neighbour is Week 32's "compute the limit from resistance, not charge" (use the right quantity); different variable on a different scale, and not the same hook form.
- **Shape:** a counted ladder of repeated measurements, not a sweep to a threshold (Week 32) and not precision from counting photons (Week 31).
- **Hook:** opens on a number with one more zero; the library's "one zero, ten times slower" line is not used as the hook.
- **Vocabulary:** table, cells, capacity, digit appear in earlier films as ordinary nouns, never as a thesis. The uniqueness lint over 694 earlier narration sources found only the series' standard spoken intro (name and channel) shared.
- **Fellow work:** no fellow file mentions knapsack, pseudo-polynomial, subset sum or NP-hard (two read-only scans, 2026-11-27 and 2026-11-29).

## Not claimed
Which real-world knapsack instances are hard; anything about approximation quality or shortcuts that trade accuracy for speed; any number of items other than 50; any machine other than ours; Karp's 1972 result (his "knapsack" is the subset-sum form); bin packing. No outside datasets, people, politics or third-party media.
