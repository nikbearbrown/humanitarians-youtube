#!/usr/bin/env python3
"""Exact check for the 4x4 grid: enumerate all 65,536 spin states (periodic grid, J = 1, kB = 1, no field)
and print the Boltzmann averages of |m| and m^2 at the four temperatures used in the runs. Standard library only."""
import math
L = 4; N = L * L
def energy(s):
    e = 0
    for i in range(N):
        r, c = divmod(i, L)
        e -= s[i] * (s[r * L + (c + 1) % L] + s[((r + 1) % L) * L + c])
    return e
states = []
for bits in range(1 << N):
    s = [1 if (bits >> i) & 1 else -1 for i in range(N)]
    states.append((energy(s), sum(s) / N))
for T in (1.5, 2.0, 2.269, 2.6):
    w = [math.exp(-e / T) for e, _ in states]; z = sum(w)
    print(f"T {T}: mean |m| {sum(x * abs(m) for x, (_, m) in zip(w, states)) / z:.4f}  mean m^2 {sum(x * m * m for x, (_, m) in zip(w, states)) / z:.4f}")
