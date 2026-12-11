"""merkle_run.py — the evidence run behind every on-screen number in claude-hai-merkle-trees.

hashlib (SHA-256, FIPS 180-4) + numpy. Deterministic: numpy seed 1979.
  1. avalanche: 1,000 random 64-byte inputs, flip one random bit each, count output bits that flip
  2. a Merkle tree over 8 sample blocks, every level printed
  3. flip one byte in one block: which of the 15 hashes change
  4. an inclusion proof for that block (sibling hashes), verified; the tampered block fails it
  5. a real 1,000,000-leaf tree: one 20-hash proof built and verified
  6. proof size for 1,000 / 1,000,000 / 1,000,000,000 leaves (hashes and bytes)

Hashing rule: leaf = SHA-256(block), parent = SHA-256(left || right); an odd node at the end of a
level is paired with itself (Bitcoin's rule). Bitcoin uses double SHA-256 and RFC 6962 adds 0x00/0x01
domain-separation prefixes; neither changes which hashes change or how many a proof needs.
Writes merkle.json next to this file; prints a log (saved as run.log).
"""
import hashlib
import json
import math
import pathlib
import platform
import time

import numpy as np

SEED = 1979
H = lambda b: hashlib.sha256(b).digest()
hx = lambda b: b.hex()
out = {"seed": SEED, "python": platform.python_version(), "numpy": np.__version__}
rng = np.random.default_rng(SEED)

# ---------------------------------------------------------------- 1. avalanche
N, LEN = 1000, 64
flips = np.empty(N, dtype=np.int64)
for i in range(N):
    msg = bytearray(rng.integers(0, 256, LEN, dtype=np.uint8).tobytes())
    bit = int(rng.integers(0, LEN * 8))
    a = np.frombuffer(H(bytes(msg)), dtype=np.uint8)
    msg[bit // 8] ^= 1 << (bit % 8)
    b = np.frombuffer(H(bytes(msg)), dtype=np.uint8)
    flips[i] = int(np.unpackbits(a ^ b).sum())
ex_in = b"Merkle"
ex_flip = bytearray(ex_in); ex_flip[-1] ^= 1   # 'e' -> 'd': one bit
out["avalanche"] = {
    "trials": N, "input_bytes": LEN, "output_bits": 256,
    "mean": round(float(flips.mean()), 2), "std": round(float(flips.std()), 2),
    "min": int(flips.min()), "max": int(flips.max()),
    "mean_pct": round(float(flips.mean()) / 256 * 100, 1),
    "example": {"a": ex_in.decode(), "b": bytes(ex_flip).decode(), "ha": hx(H(ex_in)), "hb": hx(H(bytes(ex_flip))),
                "bits": int(np.unpackbits(np.frombuffer(H(ex_in), np.uint8) ^ np.frombuffer(H(bytes(ex_flip)), np.uint8)).sum())},
}
print("1. AVALANCHE", json.dumps(out["avalanche"], indent=1))


# ---------------------------------------------------------------- tree helpers
def build(leaves):
    levels = [list(leaves)]
    while len(levels[-1]) > 1:
        cur = levels[-1]
        if len(cur) % 2:
            cur = cur + [cur[-1]]
        levels.append([H(cur[i] + cur[i + 1]) for i in range(0, len(cur), 2)])
    return levels


def proof(levels, idx):
    path = []
    for lv in levels[:-1]:
        sib = idx ^ 1
        path.append((lv[sib] if sib < len(lv) else lv[idx], "L" if sib < idx else "R"))
        idx //= 2
    return path


def verify(leaf, path, root):
    h = leaf
    for sib, side in path:
        h = H(sib + h) if side == "L" else H(h + sib)
    return h == root


# ---------------------------------------------------------------- 2. the 8-block tree
blocks = [f"block {i}: {t}".encode() for i, t in enumerate(
    ["Ana pays Ben 5", "Ben pays Cy 2", "Cy pays Dee 7", "Dee pays Eli 1",
     "Eli pays Fay 4", "Fay pays Gus 3", "Gus pays Hal 6", "Hal pays Ana 9"])]
lv = build([H(b) for b in blocks])
out["tree"] = {"blocks": [b.decode() for b in blocks], "levels": [[hx(x) for x in L] for L in lv],
               "root": hx(lv[-1][0]), "n_hashes": sum(len(L) for L in lv)}
print("\n2. TREE over 8 blocks (hashes shown as first 12 hex chars)")
for k, L in enumerate(lv):
    print(f"   level {k} ({len(L)}):", " ".join(hx(x)[:12] for x in L))

# ---------------------------------------------------------------- 3. tamper: one byte in block 5
T = 5
bad = bytearray(blocks[T]); pos = bad.index(b"3"); bad[pos] = ord("8")   # "Fay pays Gus 3" -> "... 8"
blocks2 = list(blocks); blocks2[T] = bytes(bad)
lv2 = build([H(b) for b in blocks2])
changed = [[k, i] for k, (A, B) in enumerate(zip(lv, lv2)) for i, (x, y) in enumerate(zip(A, B)) if x != y]
out["tamper"] = {"block": T, "before": blocks[T].decode(), "after": bytes(bad).decode(), "byte_index": pos,
                 "changed": changed, "n_changed": len(changed), "of": out["tree"]["n_hashes"],
                 "levels2": [[hx(x) for x in L] for L in lv2], "root2": hx(lv2[-1][0])}
print(f"\n3. TAMPER block {T}: {blocks[T]!r} -> {bytes(bad)!r}")
print(f"   changed hashes (level, index): {changed}  = {len(changed)} of {out['tree']['n_hashes']}")
print(f"   root {hx(lv[-1][0])[:16]}… -> {hx(lv2[-1][0])[:16]}…")
# walking down: compare children of each changed node
walk, idx = [], 0
for k in range(len(lv) - 1, 0, -1):
    l, r = 2 * idx, 2 * idx + 1
    lc, rc = lv[k - 1][l] != lv2[k - 1][l], lv[k - 1][r] != lv2[k - 1][r]
    walk.append({"level": k - 1, "left_changed": lc, "right_changed": rc})
    idx = l if lc else r
out["tamper"]["walk"] = walk; out["tamper"]["found"] = idx
print("   walk down from the root:", walk, "-> block", idx)

# ---------------------------------------------------------------- 4. inclusion proof for block 5
pf = proof(lv, T)
ok = verify(H(blocks[T]), pf, lv[-1][0])
ok_bad = verify(H(bytes(bad)), pf, lv[-1][0])
out["proof8"] = {"block": T, "siblings": [{"hash": hx(s), "side": side} for s, side in pf],
                 "sibling_pos": [[k, (T >> k) ^ 1] for k in range(len(pf))],
                 "n": len(pf), "verifies": ok, "tampered_verifies": ok_bad}
print(f"\n4. PROOF for block {T}: {len(pf)} sibling hashes", [(hx(s)[:12], side) for s, side in pf])
print("   genuine block verifies:", ok, "| tampered block verifies:", ok_bad)

# ---------------------------------------------------------------- 5. a real 1,000,000-leaf tree
M = 1_000_000
t0 = time.perf_counter()
leaves = [H(i.to_bytes(8, "big")) for i in range(M)]
big = build(leaves)
t_build = time.perf_counter() - t0
j = 765_432
pf_big = proof(big, j)
t0 = time.perf_counter(); okb = verify(leaves[j], pf_big, big[-1][0]); t_ver = time.perf_counter() - t0
out["million"] = {"leaves": M, "levels": len(big), "item": j, "proof_hashes": len(pf_big), "proof_bytes": 32 * len(pf_big),
                  "verifies": okb, "build_s": round(t_build, 2), "verify_us": round(t_ver * 1e6, 1),
                  "all_leaf_hashes_bytes": 32 * M}
print(f"\n5. 1,000,000 leaves: built in {t_build:.2f} s, {len(big)} levels; proof for item {j}: "
      f"{len(pf_big)} hashes = {32 * len(pf_big)} bytes; verifies: {okb} in {t_ver * 1e6:.0f} µs")

# ---------------------------------------------------------------- 6. proof-size table
rows = []
for n in (1_000, 1_000_000, 1_000_000_000):
    k = int(np.ceil(np.log2(n)))
    assert k == math.ceil(math.log2(n)) and 2 ** (k - 1) < n <= 2 ** k
    rows.append({"leaves": n, "hashes": k, "bytes": 32 * k, "dataset_hash_bytes": 32 * n})
out["sizes"] = rows
assert rows[1]["hashes"] == out["million"]["proof_hashes"]
print("\n6. PROOF SIZE (SHA-256 = 32 bytes per hash)")
for r in rows:
    print(f"   {r['leaves']:>13,} leaves -> {r['hashes']:>2} hashes = {r['bytes']:>4} bytes   (all leaf hashes: {r['dataset_hash_bytes']:,} bytes)")

(pathlib.Path(__file__).parent / "merkle.json").write_text(json.dumps(out, indent=1) + "\n")
print("\nwrote merkle.json")
