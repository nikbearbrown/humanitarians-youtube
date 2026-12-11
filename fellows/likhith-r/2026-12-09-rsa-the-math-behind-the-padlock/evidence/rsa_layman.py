"""rsa_layman.py — evidence for the layman cut's new on-screen numbers (claude-hai-rsa, 2026-12-09 rebuild).

Uses the same tiny key as rsa_toy.py (p=83, q=67, e=13, d=1249) and Python's built-in big integers:
  1. clock arithmetic: 10 + 5 on a 12-mark clock;
  2. locking R = 82: thirteen copies of 82 multiplied "around the 5,561 clock", every landing spot;
  3. unlocking 4647: 1,249 copies multiplied around the clock, landing spot sampled, final = 82;
  4. un-multiplying 5561 by trying primes in order: how many tries until 67 divides it;
  5. a real 2,048-bit RSA modulus (seeded Miller-Rabin search, e = 65537): its digit count and ends;
  6. RSA-250's size in bits and digits (the published modulus' digit count is 250 by definition).
Writes rsa_layman.json; stdout is saved as layman.log.
"""
import json, math, pathlib, random, sys, time
import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
P, Q, E, D, M = 83, 67, 13, 1249, ord("R") - 0  # 'R' = 82 in ASCII
N = P * Q
assert M == 82 and N == 5561 and (E * D) % ((P - 1) * (Q - 1)) == 1
out = {"python": sys.version.split()[0], "numpy": np.__version__}
print(f"rsa_layman.py  python {out['python']}  numpy {out['numpy']}")

out["clock12"] = {"start": 10, "add": 5, "lands": (10 + 5) % 12}
print("clock 12: 10 + 5 ->", out["clock12"]["lands"])

lock = [M % N]
for _ in range(E - 1):
    lock.append(lock[-1] * M % N)
assert lock[-1] == pow(M, E, N) == 4647
out["lock"] = {"copies": E, "landings": lock, "c": lock[-1]}
print("lock: thirteen 82s around 5561, landings:", lock)

x, samp, allu = 1, [], []
for i in range(1, D + 1):
    x = x * lock[-1] % N
    allu.append(x)
    if i <= 4 or i % 250 == 0 or i == D:
        samp.append([i, x])
assert x == pow(lock[-1], D, N) == M
out["unlock"] = {"copies": D, "samples": samp, "m": x, "landings": allu}
print("unlock: 1249 copies of 4647 around 5561, samples:", samp)

def primes_upto(k):
    s = np.ones(k + 1, bool); s[:2] = False
    for i in range(2, int(k ** 0.5) + 1):
        if s[i]: s[i * i::i] = False
    return np.flatnonzero(s).tolist()
tried = []
for p in primes_upto(N):
    tried.append(p)
    if N % p == 0:
        break
out["search"] = {"tried": tried, "tries": len(tried), "found": [tried[-1], N // tried[-1]]}
print(f"search: tried {len(tried)} primes {tried} -> {tried[-1]} x {N // tried[-1]}")

rng = random.Random(2048)
def mr(n, r=40):
    if n % 2 == 0: return n == 2
    d, s = n - 1, 0
    while d % 2 == 0: d //= 2; s += 1
    for _ in range(r):
        a = rng.randrange(2, n - 1); y = pow(a, d, n)
        if y in (1, n - 1): continue
        for _ in range(s - 1):
            y = y * y % n
            if y == n - 1: break
        else: return False
    return True
def prime(bits):
    while True:
        c = rng.getrandbits(bits) | (3 << (bits - 2)) | 1
        if mr(c): return c
t0 = time.perf_counter()
while True:
    p, q = prime(1024), prime(1024)
    if p != q and math.gcd(65537, (p - 1) * (q - 1)) == 1: break
dt = time.perf_counter() - t0
n = p * q
s = str(n)
out["key2048"] = {"bits": n.bit_length(), "digits": len(s), "head": s[:40], "tail": s[-12:], "n": s, "seconds": round(dt, 3)}
print(f"2048-bit modulus: {n.bit_length()} bits, {len(s)} digits, {s[:20]}…{s[-8:]}  (made in {dt:.2f} s)")
assert len(str(2 ** 2047)) == 617 and len(str(2 ** 2048 - 1)) == 617

out["rsa250"] = {"digits": 250, "bits_min": math.ceil(249 * math.log2(10)), "bits_max": math.ceil(250 * math.log2(10)), "bits_published": 829}
print("RSA-250: 250 digits lies in", out["rsa250"]["bits_min"], "to", out["rsa250"]["bits_max"], "bits; published 829")

(HERE / "rsa_layman.json").write_text(json.dumps(out, indent=1) + "\n")
print("wrote", HERE / "rsa_layman.json")
