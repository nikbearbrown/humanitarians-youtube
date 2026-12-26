# SOURCES — Check the Shape First

## Provenance (what Sai supplied)

- 2026-12-08: "lets also create another video for that week. how about a 1.5 minute video about leetcode patterns".
- Intake answers, same day: angle "Patterns have preconditions"; source "my own runs, LeetCode problems cited by
  number" (no reference URL); images "patterns only".

## Sources

| Source | What it gave | Where |
|---|---|---|
| LeetCode 209, Minimum Size Subarray Sum (Medium) | "an array of positive integers"; 1 ≤ nums[i] ≤ 10⁴; tagged Sliding Window | https://leetcode.com/problems/minimum-size-subarray-sum/ |
| LeetCode 862, Shortest Subarray with Sum at Least K (Hard) | same question for any integers, −10⁵ ≤ nums[i] ≤ 10⁵ | https://leetcode.com/problems/shortest-subarray-with-sum-at-least-k/ |
| LeetCode 167, Two Sum II – Input Array Is Sorted (Medium) | "already sorted in non-decreasing order"; tagged Two Pointers | https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/ |
| All three, as served | `evidence/leetcode_problems.out`: first sentence, constraints and tags only, from leetcode.com's public GraphQL endpoint (2026-12-08) | this reel |
| Re-measurement | `evidence/window_check.py` → `window_check.out` (Python 3.11.5, seed 20261204) | this reel |
| Textbook preconditions (B01) | BFS shortest paths need unweighted edges; Dijkstra needs non-negative weights; binary search needs a monotone predicate; prefix sums go stale on update | standard results; each one broken in `window_check.out` part 4 rather than cited |
| LeetCode mark | Simple Icons 16.40.0 `leetcode.svg` (CC0-1.0 path data; its source: leetcode.com/store), brand hex #FFA116 | `icons/logos/leetcode/` |

No LeetCode problem text is shown or kept beyond the first sentence and constraint lines quoted above.

## Honesty log

1. **284 of 1,000 is a property of our random arrays** (length 1–30, values −20..20, target 1–60), not of all inputs.
   The reel gives the count with its denominator and calls the arrays random.
2. **LeetCode also tags 862 "Sliding Window"** (next to Monotonic Queue). What fails is the plain 209 window; the 862
   solution is a window over prefix sums with a deque. The reel names the fix as "prefix sums and a deque".
3. **The counterexample is ours.** [84, −37, 32, 40, 95] with 167 was chosen to make the failure easy to follow; it is
   not claimed as one of LeetCode's tests.
4. **"Steps" are counted operations, not time.** Brute force counts subarrays checked (exactly n(n+1)/2, asserted);
   the window counts pointer moves (≤ 2n, asserted). No speed claim is made.
5. **"LeetCode tags its problems by pattern"** rests on the tags returned for 209 (Sliding Window) and 167 (Two
   Pointers, Binary Search), not on a count across the catalogue.
