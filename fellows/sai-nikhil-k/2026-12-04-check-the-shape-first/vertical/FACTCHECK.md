# FACTCHECK — Check the Shape First

Every figure is read from `evidence/*.out` by `build_beats.py`, which asserts them before it writes the sheet.

| Claim | Where | How verified | Result |
|---|---|---|---|
| LeetCode tags problems by pattern | B00 | `leetcode_problems.out`: 209 tagged Sliding Window, 167 Two Pointers + Binary Search | ✓ (narrow; SOURCES #5) |
| Two pointers needs sorted input | B01 | 167: "already sorted in non-decreasing order"; part 4: pointers miss 3 + 4 = 7 in [3, 4, 1, 2], find it once sorted | ✓ |
| A sliding window on sums needs positives | B01, B02, B04 | 209: "array of positive integers"; parts 2–3 | ✓ |
| Binary search needs a monotone yes/no | B01 | part 4: bisect can't find 1 in [3, 1, 2]; finds it sorted | ✓ |
| BFS needs unweighted edges | B01 | part 4: BFS picks A→D (1 hop, cost 10); A→B→D costs 2 | ✓ |
| Dijkstra needs no negative edges | B01 | part 4: with B→A = −2, Dijkstra says 2; the best path costs 1 | ✓ |
| Prefix sums need an unchanging array | B01 | part 4: table built before a[1] = 40 says 6; the array says 42 | ✓ |
| 500,500 brute-force checks at n = 1,000 | B00, B02, B03, B05 | part 1: counted 500,500; equals 1000 × 1001 / 2 (asserted) | ✓ |
| 1,979 window steps at n = 1,000 | B00, B02, B03, B05 | part 1: counted 1,979 ≤ 2n = 2,000 (asserted); same answer (15) as brute force | ✓ |
| Never missed on 1,000 random positive arrays | B00, B02, B04 | part 2: values 1..20, window wrong 0 / 1,000 | ✓ |
| Missed 284 with negatives | B00, B02, B04, B05 | part 2: values −20..20, window wrong 284 / 1,000; deque wrong 0 / 1,000 | ✓ (SOURCES #1) |
| 84, −37, 32, 40, 95 → 167: window drops 84, falls to 130, stops | B04 | part 3: sum 214 → 130 < 167; window answers 5 | ✓ |
| Dropping −37 too reaches 167 with three numbers | B04 | 32 + 40 + 95 = 167 (asserted); brute force and deque answer 3 | ✓ |
| LeetCode 862 allows negatives; solved with prefix sums and a deque | B04 | 862: −10⁵ ≤ nums[i] ≤ 10⁵; `deque_862` in window_check.py agrees with brute force 1,000 / 1,000 | ✓ |

## Algebra (asserted in `build_beats.py --check`)
- Subarrays with i ≤ j in an array of n: Σ_{i=1}^{n} (n − i + 1) = n(n + 1)/2. At n = 1,000: 1000 × 1001 / 2 = 500,500 = the counted checks.
- Window: the right end moves n times and the left end at most n times, so at most n + n = 2n moves. At n = 1,000: 1,979 ≤ 2,000.
- With S(l, r) = x_l + … + x_r: S(l + 1, r) = S(l, r) − x_l. If x_l > 0 this is < S(l, r), so for a fixed right end the
  sum only falls as the left end advances; the shortest valid window ending at r is found by shrinking until the sum
  drops below the target, and the left end never needs to move back. With x_l < 0 (the −37), dropping it raises the sum,
  and the window has already stopped.

## Rendered-frame math review
<!-- filled after the renders are looked at -->
