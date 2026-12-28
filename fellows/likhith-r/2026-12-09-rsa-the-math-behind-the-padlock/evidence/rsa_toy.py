"""rsa_toy.py — the evidence run behind every number from OUR run shown in claude-hai-rsa.

Three parts, Python's built-in big integers for the arithmetic and numpy for the statistics:
  1. a tiny RSA key, generated from a seeded RNG, and one message encrypted and decrypted step by step;
  2. key generation, encryption and decryption timed for 512-, 1,024- and 2,048-bit moduli
     (our own Miller-Rabin prime search, e = 65537, d = e^-1 mod phi);
  3. naive factoring timed on balanced semiprimes n of 20 to 60 bits: Pollard's rho (Floyd cycle
     finding) at every size, trial division up to 48 bits for contrast.

This is TEXTBOOK RSA (no padding) — fine for teaching the arithmetic, insecure for real use (RFC 8017).
Times depend on this machine; the deterministic parts (key, ciphertext, rho iteration counts) do not.
Writes rsa_toy.json next to this file and prints a log (saved by the caller as run.log).
"""
import json
import math
import pathlib
import platform
import random
import sys
import time

import numpy as np

SEED = 1977
HERE = pathlib.Path(__file__).resolve().parent
rng = random.Random(SEED)


def is_probable_prime(n, rounds=40, r=rng):
    if n < 2:
        return False
    small = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37]
    for p in small:
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for _ in range(rounds):
        a = r.randrange(2, n - 1)
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = pow(x, 2, n)
            if x == n - 1:
                break
        else:
            return False
    return True


def random_prime(bits, r=rng):
    while True:
        c = r.getrandbits(bits) | (1 << (bits - 1)) | (1 << (bits - 2)) | 1  # top two bits set: p*q has 2*bits bits
        if is_probable_prime(c, r=r):
            return c


def keygen(nbits, e=65537, r=rng):
    while True:
        p, q = random_prime(nbits // 2, r), random_prime(nbits // 2, r)
        if p == q:
            continue
        phi = (p - 1) * (q - 1)
        if math.gcd(e, phi) == 1:
            return p, q, p * q, phi, e, pow(e, -1, phi)


def log(*a):
    print(*a)
    sys.stdout.flush()


out = {"seed": SEED, "python": sys.version.split()[0], "numpy": np.__version__,
       "machine": f"{platform.system()} {platform.machine()} {platform.processor()}"}
log(f"rsa_toy.py  python {out['python']}  numpy {out['numpy']}  seed {SEED}  {out['machine']}")

# ---------------------------------------------------------------- 1. tiny key, step by step
small_primes = [x for x in range(50, 100) if all(x % k for k in range(2, int(x ** 0.5) + 1))]
p, q = rng.sample(small_primes, 2)
p, q = max(p, q), min(p, q)
n, phi = p * q, (p - 1) * (q - 1)
e = next(c for c in (3, 5, 7, 11, 13, 17, 19, 23) if math.gcd(c, phi) == 1 and c > 10)
d = pow(e, -1, phi)
k = (e * d - 1) // phi
msg_char = "R"
m = ord(msg_char)
c = pow(m, e, n)
m2 = pow(c, d, n)
assert (e * d) % phi == 1 and m2 == m and m < n
# square-and-multiply trace for c = m^e mod n (the bits of e, MSB first)
trace, acc = [], 1
for bit in bin(e)[2:]:
    acc = acc * acc % n
    if bit == "1":
        acc = acc * m % n
    trace.append({"bit": int(bit), "acc": acc})
assert acc == c
out["tiny"] = {"p": p, "q": q, "n": n, "phi": phi, "e": e, "d": d, "ed": e * d, "k": k,
               "msg_char": msg_char, "m": m, "c": c, "m_back": m2, "square_multiply": trace,
               "n_bits": n.bit_length(), "primes_pool": f"primes 50-99 ({len(small_primes)})"}
log("\n[1] tiny key")
log(f"  p = {p}, q = {q}  (drawn from {len(small_primes)} primes between 50 and 99)")
log(f"  n = p*q = {n}   ({n.bit_length()} bits)")
log(f"  phi = (p-1)(q-1) = {p-1}*{q-1} = {phi}")
log(f"  e = {e}   (smallest of 11..23 coprime with phi)")
log(f"  d = e^-1 mod phi = {d}    check: e*d = {e*d} = {k}*{phi} + 1")
log(f"  message '{msg_char}' -> m = {m}")
log(f"  encrypt c = m^e mod n = {m}^{e} mod {n} = {c}")
log(f"  decrypt m = c^d mod n = {c}^{d} mod {n} = {m2}   -> '{chr(m2)}'")
log(f"  square-and-multiply for {m}^{e} mod {n}: " + " ".join(f"[{t['bit']}]{t['acc']}" for t in trace))

# ---------------------------------------------------------------- 2. real-size timings
log("\n[2] key generation / encryption / decryption timings (median of reps, seconds)")
REPS = {512: 9, 1024: 7, 2048: 5}
timing = []
for bits, reps in REPS.items():
    kg = []
    for _ in range(reps):
        t0 = time.perf_counter()
        P, Q, N, PHI, E, D = keygen(bits)
        kg.append(time.perf_counter() - t0)
    assert N.bit_length() == bits
    msg = rng.randrange(2, N)
    enc = []
    for _ in range(200):
        t0 = time.perf_counter(); C = pow(msg, E, N); enc.append(time.perf_counter() - t0)
    dec = []
    for _ in range(30):
        t0 = time.perf_counter(); M = pow(C, D, N); dec.append(time.perf_counter() - t0)
    assert M == msg
    row = {"bits": bits, "keygen_reps": reps, "keygen_median_s": float(np.median(kg)),
           "keygen_min_s": float(np.min(kg)), "keygen_max_s": float(np.max(kg)),
           "encrypt_median_s": float(np.median(enc)), "decrypt_median_s": float(np.median(dec)),
           "n_digits": len(str(N))}
    timing.append(row)
    log(f"  {bits:5d}-bit n ({row['n_digits']} digits): keygen median {row['keygen_median_s']:.4f} s "
        f"(min {row['keygen_min_s']:.4f}, max {row['keygen_max_s']:.4f}, {reps} keys) | "
        f"encrypt {row['encrypt_median_s']*1e6:.1f} us | decrypt {row['decrypt_median_s']*1e3:.3f} ms")
out["timing"] = timing


# ---------------------------------------------------------------- 3. naive factoring
def pollard_rho(n, c=1):
    if n % 2 == 0:
        return 2, 0
    x = y = 2
    g, it = 1, 0
    while g == 1:
        x = (x * x + c) % n
        y = (y * y + c) % n
        y = (y * y + c) % n
        g = math.gcd(abs(x - y), n)
        it += 1
    if g == n:
        return pollard_rho(n, c + 1)
    return g, it


def trial_division(n):
    if n % 2 == 0:
        return 2
    f, lim = 3, math.isqrt(n)
    while f <= lim:
        if n % f == 0:
            return f
        f += 2
    return n


log("\n[3] naive factoring of balanced semiprimes n = p*q (median of 5 n per size)")
SIZES = list(range(20, 61, 4))
TD_MAX = 48
fac = []
frng = random.Random(SEED + 1)
for bits in SIZES:
    ns = []
    while len(ns) < 5:
        a, b = random_prime(bits // 2, frng), random_prime(bits // 2, frng)
        if a != b and (a * b).bit_length() == bits:
            ns.append((a * b, min(a, b)))
    rho_t, rho_it, td_t = [], [], []
    for N, small in ns:
        t0 = time.perf_counter(); f, it = pollard_rho(N); rho_t.append(time.perf_counter() - t0)
        assert N % f == 0 and 1 < f < N
        rho_it.append(it)
        if bits <= TD_MAX:
            t0 = time.perf_counter(); f2 = trial_division(N); td_t.append(time.perf_counter() - t0)
            assert f2 == small
    row = {"bits": bits, "example_n": ns[0][0], "rho_median_s": float(np.median(rho_t)),
           "rho_median_iters": float(np.median(rho_it)),
           "td_median_s": float(np.median(td_t)) if td_t else None}
    fac.append(row)
    td = f"{row['td_median_s']:.5f} s" if td_t else "   (skipped)"
    log(f"  {bits:2d} bits (e.g. n = {ns[0][0]}): rho {row['rho_median_s']*1e3:9.3f} ms, "
        f"{row['rho_median_iters']:8.0f} iters | trial division {td}")
out["factoring"] = fac
x = np.array([r["bits"] for r in fac], float)
y = np.log2(np.array([r["rho_median_s"] for r in fac]))
slope = float(np.polyfit(x, y, 1)[0])
yi = np.log2(np.array([r["rho_median_iters"] for r in fac]))
slope_it = float(np.polyfit(x, yi, 1)[0])
out["rho_fit"] = {"log2_time_per_bit": slope, "time_x_per_8_bits": 2 ** (8 * slope),
                  "log2_iters_per_bit": slope_it, "iters_x_per_8_bits": 2 ** (8 * slope_it)}
ratio = fac[-1]["rho_median_s"] / fac[0]["rho_median_s"]
out["rho_ratio_60_vs_20"] = ratio
log(f"  rho fit: time x{2**(8*slope):.2f} per +8 bits, iterations x{2**(8*slope_it):.2f} per +8 bits "
    f"(theory ~ n^(1/4): x4 per +8 bits); 60-bit / 20-bit time = x{ratio:.0f}")
tdr = [r for r in fac if r["td_median_s"]]
out["td_ratio_last_vs_first"] = tdr[-1]["td_median_s"] / tdr[0]["td_median_s"]
log(f"  trial division {tdr[0]['bits']} -> {tdr[-1]['bits']} bits: x{out['td_ratio_last_vs_first']:.0f}")
# multiplying the same 60-bit example takes:
N60 = fac[-1]["example_n"]
P60 = pollard_rho(N60)[0]
Q60 = N60 // P60
mul = []
for _ in range(1000):
    t0 = time.perf_counter(); _ = P60 * Q60; mul.append(time.perf_counter() - t0)
out["multiply_60bit_median_s"] = float(np.median(mul))
log(f"  multiplying p*q for the 60-bit example: median {np.median(mul)*1e9:.0f} ns")

(HERE / "rsa_toy.json").write_text(json.dumps(out, indent=2) + "\n")
log("\nwrote", HERE / "rsa_toy.json")
