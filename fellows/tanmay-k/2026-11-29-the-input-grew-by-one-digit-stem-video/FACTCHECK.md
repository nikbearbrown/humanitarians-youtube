# Week 33 — FACTCHECK (final, 2026-11-30)

Status key: **SIGNED** = checked against a source that supports it as worded; **OURS** = comes from our own program, see `MEASUREMENTS.md`;
**HOLD** = not yet checked well enough to say aloud. Nothing below is signed against a primary text yet; the textbook claims rest on secondary sources
(search, 2026-11-27). Before narration is final, each textbook claim should be re-read in a primary source (an algorithms textbook or Garey and Johnson's book) and
the exact wording kept as written here or weaker.

## Textbook claims
| # | Claim as it may be said | Status | Source and note |
|---|---|---|---|
| T1 | The standard dynamic-programming solution to the 0-1 knapsack problem runs in time proportional to (number of items) x (capacity W). | SIGNED (secondary) | [Knapsack problem, Wikipedia](https://en.wikipedia.org/wiki/Knapsack_problem): "O(nW)"; [Duke lecture notes](https://courses.cs.duke.edu/fall15/cps232/scribe_notes/lec16.pdf). |
| T2 | A pseudo-polynomial algorithm is polynomial in the numeric *value* of the input but not in its *length*. | SIGNED (secondary) | [Pseudo-polynomial time, Wikipedia](https://en.wikipedia.org/wiki/Pseudo-polynomial_time); [MathWorld](https://mathworld.wolfram.com/PseudopolynomialTime.html). |
| T3 | Numbers are written in binary (or decimal), so a value W takes about log W digits; time proportional to W is therefore exponential in the digit count. | SIGNED (secondary) | Same sources; arithmetic is ours (a value W needs about log2(W) bits; 10^8 needs 27 bits, 9 decimal digits). |
| T4 | Equivalently, it is polynomial if the numbers are written in unary. | SIGNED (secondary) | Same sources. Optional: only say it if the film needs the unary contrast. |
| T5 | The knapsack problem is NP-hard, but only in the "weak" sense, because it has a pseudo-polynomial algorithm. | SIGNED (secondary) | [Strong NP-completeness, Wikipedia](https://wikipedia.com/wiki/Strongly_NP-hard); the Knapsack page above. |
| T6 | Strongly NP-hard problems (bin packing is the usual example) have no pseudo-polynomial algorithm unless P = NP. | SIGNED (secondary) | Strongly NP-hard page above. Say "unless P equals NP" every time. |
| T7 | Karp's 1972 list of 21 includes a problem he calls knapsack, in the subset-sum form. | SIGNED (primary; see re-read below) | Karp 1972, problem 18, p. 95. Not the optimisation form; say so. |
| T8 | An approximation scheme for knapsack exists. | HOLD (not used) | Belongs to candidate C, which we left out. Do not mention. |

## Primary-source re-read (2026-11-27)
Read in full text: **Erickson, *Algorithms* (free textbook, UIUC), Ch. 3 "Dynamic Programming" and Ch. 12 "NP-Hardness"**
(https://jeffe.cs.illinois.edu/teaching/algorithms/), and **Karp, "Reducibility Among Combinatorial Problems" (1972)**, read as scanned pages
(a copy of the paper hosted on a university course page; downloaded to a scratch folder, read, deleted). Result per claim:
- **T2 (pseudo-polynomial) and T3 (value vs bits): SIGNED, primary.** Erickson Ch. 12 (section on NP-hardness and numbers): an algorithm whose time is
  polynomial in the *values* of the input numbers, which can be exponentially larger than the number of input bits, "run[s] in pseudo-polynomial time".
- **T4 (unary): SIGNED, primary.** Same passage: a weakly NP-hard problem is solvable in polynomial time when numbers are written in unary, NP-hard in binary.
- **T5 (weakly NP-hard): SIGNED for SubsetSum and Partition, primary** (Erickson Ch. 12: "only weakly NP-hard"). **Erickson does not name the optimising 0/1 knapsack.** Say
  "knapsack is closely related to subset sum, which is weakly NP-hard", or keep T5 on the secondary sources only; do not attribute the knapsack wording to Erickson.
- **T6 (strong NP-hardness): SIGNED, primary, with different examples.** Erickson Ch. 12: a problem that stays NP-hard with numbers in unary is strongly NP-hard;
  examples given are **3-Partition** and **TravelingSalesman with edge weights 1 or 2**. **Bin packing is NOT in Erickson**; keep "bin packing" only if sourced elsewhere, else use 3-Partition.
  The "unless P = NP" qualifier is not in the passage read; keep it as general standing knowledge and cite the secondary source, or drop it.
- **T1 (DP time n x W): PARTLY.** Erickson Ch. 3 states the matching bound for **subset sum** (time proportional to n x target T) and footnote 16 says this does not imply P = NP because
  T is not bounded by a polynomial in the input size. Knapsack's n x W table is the same construction; a primary text naming knapsack itself is still to be cited (Garey and Johnson, or CLRS, not freely readable). The EPFL lecture PDF was image text and unreliable; not used.
- **T7 (Karp): RESOLVED, primary.** Karp's list has **21 problems** (numbered to 21). Problem 18 is named KNAPSACK, but Karp's definition is: input integers a_1 ... a_r and b; property: sum of a_j x_j = b has a 0-1 solution. **That is the subset-sum form, not the optimisation knapsack the film runs.** Safe wording: "Karp's 1972 list of 21 problems includes a problem he calls knapsack, in the subset-sum form (paper p. 95, Figure 1 on p. 96)." Do not say Karp proved our optimisation program's problem NP-hard.
- **T8: not used.**

## Second pass: sources that name knapsack, and the bin-packing gap (2026-11-27)
Three course-note PDFs were downloaded to a scratch folder (428 KB, 249 KB, 263 KB), read as text, and deleted:
- **UW CSE 417 (winter 2022) slides, "06dp-sched"** (https://courses.cs.washington.edu/courses/cse417/22wi/slides/06dp-sched.pdf), knapsack running-time slide:
  running time is Theta(n W); not polynomial in the input size because W takes only log2 W bits; "called pseudo-polynomial"; "Knapsack is NP-hard". **Supports T1, T2, T3 and the NP-hard half of T5 for knapsack by name.**
- **UIUC CS 583 (Chekuri), "Scheduling and Bin Packing" notes** (https://courses.grainger.illinois.edu/cs583/sp2018/Notes/scheduling-bin-packing.pdf), first page: knapsack is
  NP-hard but admits a pseudo-polynomial algorithm; a strongly NP-hard problem is NP-hard even when inputs are polynomially bounded; strongly NP-hard problems do not admit a pseudo-polynomial algorithm.
  **Supports T5 and T6 for knapsack by name.** The notes state T6 *without* "unless P = NP"; this source does not give that qualifier for T6 (it uses "unless P = NP" only for approximation results).
  Multiprocessor scheduling is called strongly NP-hard by reduction from 3-Partition. **Bin packing is NOT called strongly NP-hard here:** its section shows only that no (3/2 - epsilon)-approximation exists unless P = NP (from Partition).
- **MIT 6.890 (Demaine, 2014), Lecture 2 notes, 3-Partition** (https://courses.csail.mit.edu/6.890/fall14/scribe/lec2.pdf): strongly NP-hard means NP-hard even with numbers of polynomial value; 2-Partition and Subset Sum are weakly NP-hard (and not strongly NP-hard unless P != NP);
  3-Partition, Numerical 3-Dimensional Matching, 3DM and X3C are strongly NP-hard. **Supports T6 with the "unless P != NP" qualifier carried on the weak side, using 3-Partition.**

**Decisions:** (1) T1 and T5 now have a source that names knapsack (UW slides, UIUC notes). (2) **Bin packing is dropped from the film**; use **3-Partition** as the strongly NP-hard example (Erickson Ch. 12 and MIT 6.890 agree). (3) Keep "unless P = NP" attached to T6 wherever it is said, sourced to MIT 6.890.
These are course notes, not the textbooks themselves; Garey and Johnson (1979) remains the original cite for 3-Partition and is not freely readable, so cite it as "the standard reference" only if we mention it.

## Claims from our own program (all OURS, not textbook)
| # | Claim | Value | Source |
|---|---|---|---|
| M1 | Cells filled for W = 1,000 / 10^4 / 10^5 / 10^6 / 10^7 / 10^8 | 47,047 / 472,854 / 4,706,430 / 47,243,424 / 467,036,505 / 4,687,981,229 | `experiment/measurements.csv` |
| M2 | Each extra decimal digit multiplies the cells by ten, within 1.1% | ratios 10.05, 9.95, 10.04, 9.89, 10.04 | same |
| M3 | Time for the 10^8 case (median of 5) | 2.43 s first run, 2.22 s rerun: say "about two seconds" | `measurements.csv`, `measurements_rerun.csv`; this Mac, one thread |
| M4 | Time grows about 13x per digit at the last two steps (rerun 13.7x and 12.7x; first run 15.0x and 12.8x), 9.1x, 10.1x and 9.3x before (rerun; first run 9.1x, 10.0x, 9.2x) | as stated | both files; likely a cache effect, not isolated. Rerun done, M4 confirmed as "more than ten, about thirteen" |
| M5 | Three methods (1-D table, 2-D table, brute force) agree on 200 of 200 small cases | 200/200 | `knapsack.c` self-check |

## Words to avoid
- "Exponential" without saying "in the number of digits" (it is polynomial in the value; that is the whole point).
- "Ten times slower" for time (use it for cells; time is "about ten times, then more").
- "NP-complete" for the optimisation problem as such; say "NP-hard in the weak sense" (the decision version is the NP-complete one; only say this if read in a primary source).
- Any real-world use of knapsack, any company or person, any claim that real instances are hard or easy. Not in scope, not measured.

## Sign-off (2026-11-30)
- Every textbook claim the narration makes (T1 to T6) has at least one source that states it as worded; the primary sources (Erickson's free textbook, Karp's 1972 paper) were read in full text, the course notes (UW CSE 417, UIUC CS 583, MIT 6.890) were downloaded to a scratch folder, read and deleted.
- Used in the narration: T1 (B02, B07), T2 and T3 (B06, S04), T4 (B08, rows of ones against binary), T5 (B08), T6 with 3-Partition and "unless P equals NP" (B08). **Not used:** bin packing (not supported as strongly NP-hard by the sources read), Karp's 1972 list (T7; his "knapsack" is the subset-sum form, so it is not cited), approximation schemes (T8).
- Erickson's Chapter 12 states the weak/strong definitions for SubsetSum, Partition and 3-Partition and does not name the optimising knapsack; the film cites him for the definition only, and the on-screen card shows only his name and chapter.
- Our own figures (M1 to M5) trace to `experiment/measurements.csv` and `experiment/measurements_rerun.csv`; the time rerun was done (M4 confirmed as about thirteen, not exactly ten).
- Narration changes after this sign-off void it for the lines they touch.
