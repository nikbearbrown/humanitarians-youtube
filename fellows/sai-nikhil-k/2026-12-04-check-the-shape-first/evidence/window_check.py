#!/usr/bin/env python3
"""window_check.py — does the sliding window's precondition matter? Measured, not argued.

LeetCode 209 (Minimum Size Subarray Sum) promises "an array of positive integers".
LeetCode 862 (Shortest Subarray with Sum at Least K) asks the same question of any
integers, negatives included. Three solvers, one question — the length of the
shortest contiguous subarray whose sum is at least t (0 when there is none):

  brute   checks every subarray i <= j with a running sum: exactly n(n+1)/2 checks.
  window  the textbook 209 solution: grow on the right, shrink from the left while
          the sum still reaches t. Steps = right moves + left moves (at most 2n).
  deque   the 862 solution: prefix sums + a monotonic deque of indices.
          Steps = pushes + pops (at most 2n).

Part 1 counts the work on positive arrays (209's constraints). Part 2 asks whether the
window still agrees with brute force once negatives are allowed. Part 3 traces one
counterexample by hand. Seeded, so every number reproduces.

Run:  python3 window_check.py > window_check.out
"""
import platform
import random
import sys
from collections import deque

SEED = 20261204


def brute(nums, t):
    best, checks = 0, 0
    n = len(nums)
    for i in range(n):
        s = 0
        for j in range(i, n):
            s += nums[j]
            checks += 1
            if s >= t and (best == 0 or j - i + 1 < best):
                best = j - i + 1
    return best, checks


def window(nums, t):
    best, s, left, steps = 0, 0, 0, 0
    for right, x in enumerate(nums):
        s += x
        steps += 1                                  # right pointer moves
        while left <= right and s >= t:
            if best == 0 or right - left + 1 < best:
                best = right - left + 1
            s -= nums[left]
            left += 1
            steps += 1                              # left pointer moves
    return best, steps


def deque_862(nums, t):
    pre = [0]
    for x in nums:
        pre.append(pre[-1] + x)
    best, steps, q = 0, 0, deque()
    for j, pj in enumerate(pre):
        while q and pj - pre[q[0]] >= t:
            i = q.popleft()
            steps += 1
            if best == 0 or j - i < best:
                best = j - i
        while q and pre[q[-1]] >= pj:
            q.pop()
            steps += 1
        q.append(j)
        steps += 1
    return best, steps


def part1(rng):
    print("== part 1 · work on positive arrays (209's constraints: 1 <= nums[i] <= 10^4)")
    print(f"{'n':>6} {'target':>8} {'answer':>6} {'brute checks':>13} {'n(n+1)/2':>13} "
          f"{'window steps':>12} {'deque steps':>11}")
    rows = []
    for n in (1_000, 10_000):
        nums = [rng.randint(1, 10_000) for _ in range(n)]
        t = 100_000
        b, bc = brute(nums, t)
        w, ws = window(nums, t)
        d, ds = deque_862(nums, t)
        assert b == w == d, (n, b, w, d)
        assert bc == n * (n + 1) // 2
        assert ws <= 2 * n and ds <= 2 * (n + 1)
        print(f"{n:>6} {t:>8} {b:>6} {bc:>13} {n * (n + 1) // 2:>13} {ws:>12} {ds:>11}")
        rows.append((n, bc, ws))
    for n, bc, ws in rows:
        print(f"n = {n}: brute force does {bc / ws:.0f} times the window's work")
    print()


def part2(rng):
    trials = 1_000
    print(f"== part 2 · agreement with brute force, {trials} random arrays each "
          "(length 1-30, target 1-60)")
    for name, lo, hi in (("positive only (209)", 1, 20), ("negatives allowed (862)", -20, 20)):
        w_wrong = d_wrong = 0
        first = None
        for _ in range(trials):
            n = rng.randint(1, 30)
            nums = [rng.randint(lo, hi) for _ in range(n)]
            t = rng.randint(1, 60)
            b, _ = brute(nums, t)
            w, _ = window(nums, t)
            d, _ = deque_862(nums, t)
            if w != b:
                w_wrong += 1
                if first is None:
                    first = (nums, t, b, w)
            if d != b:
                d_wrong += 1
        print(f"{name:24} values {lo}..{hi}: window wrong {w_wrong:>4} / {trials} · "
              f"deque wrong {d_wrong} / {trials}")
        if first:
            nums, t, b, w = first
            print(f"  first window miss: nums={nums} t={t} brute={b} window={w}")
    print()


def part3():
    nums, t = [84, -37, 32, 40, 95], 167
    print(f"== part 3 · one counterexample: nums = {nums}, t = {t}")
    print(f"brute = {brute(nums, t)[0]} · window = {window(nums, t)[0]} · deque = {deque_862(nums, t)[0]}")
    s = sum(nums)
    print(f"the window grows to all five: sum {s} >= {t}, length 5")
    print(f"drop 84  -> sum {s - 84} < {t}: the window stops shrinking here")
    print(f"drop -37 too -> sum {s - 84 + 37} >= {t}: [32, 40, 95], length 3, never visited")
    print()


def part4():
    """One smallest-possible break for each other chip in B01: the pattern run on an
    input that violates its assumption, against an exhaustive answer."""
    import heapq
    from bisect import bisect_left
    print("== part 4 · the other chips: each pattern on an input that breaks its assumption")

    def two_pointers(a, t):                         # LeetCode 167's move; assumes sorted
        i, j = 0, len(a) - 1
        while i < j:
            s = a[i] + a[j]
            if s == t:
                return True
            i, j = (i + 1, j) if s < t else (i, j - 1)
        return False
    a, t = [3, 4, 1, 2], 7
    exact = any(a[i] + a[j] == t for i in range(len(a)) for j in range(i + 1, len(a)))
    print(f"two pointers   {a} sum {t}: pointers say {two_pointers(a, t)}, every pair says {exact}"
          f"  (sorted {sorted(a)}: {two_pointers(sorted(a), t)})")

    a, x = [3, 1, 2], 1
    i = bisect_left(a, x)
    print(f"binary search  {a} find {x}: bisect says {i < len(a) and a[i] == x}, scan says {x in a}"
          f"  (sorted: {bisect_left(sorted(a), x) < 3 and sorted(a)[bisect_left(sorted(a), x)] == x})")

    g = {"A": {"D": 10, "B": 1}, "B": {"D": 1}, "D": {}}
    from collections import deque as dq
    hops, q = {"A": ["A"]}, dq(["A"])
    while q:
        u = q.popleft()
        for v in g[u]:
            if v not in hops:
                hops[v] = hops[u] + [v]
                q.append(v)
    route = hops["D"]
    cost = sum(g[a][b] for a, b in zip(route, route[1:]))
    cheapest = min(g["A"]["D"], g["A"]["B"] + g["B"]["D"])
    print(f"BFS            weighted A→D: BFS picks {'→'.join(route)} ({len(route) - 1} hop, cost {cost}); "
          f"A→B→D costs {cheapest}")

    def dijkstra(g, s):
        dist, done, pq = {s: 0}, set(), [(0, s)]
        while pq:
            d, u = heapq.heappop(pq)
            if u in done:
                continue
            done.add(u)
            for v, w in g[u].items():
                if v not in done and d + w < dist.get(v, float("inf")):
                    dist[v] = d + w
                    heapq.heappush(pq, (dist[v], v))
        return dist
    g = {"S": {"A": 1, "B": 2}, "A": {"T": 1}, "B": {"A": -2}, "T": {}}
    best = min(1 + 1, 2 - 2 + 1)                    # S→A→T or S→B→A→T, the only two paths
    print(f"Dijkstra       S→T with edge B→A = −2: Dijkstra says {dijkstra(g, 'S')['T']}, "
          f"the two paths cost 2 and 1, so the best is {best}")

    a = [2, 4, 6, 8]
    pre = [0]
    for v in a:
        pre.append(pre[-1] + v)
    a[1] = 40                                       # one update after the prefix sums were built
    print(f"prefix sums    sum of first two after a[1] = 40: stale table says {pre[2]}, "
          f"the array says {a[0] + a[1]}")
    print()


def main():
    print(f"window_check.py · Python {platform.python_version()} · {platform.platform()} · seed {SEED}")
    print()
    rng = random.Random(SEED)
    part1(rng)
    part2(rng)
    part3()
    part4()


if __name__ == "__main__":
    sys.exit(main())
