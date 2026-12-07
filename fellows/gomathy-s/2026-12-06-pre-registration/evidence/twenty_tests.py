"""B03 evidence: chance that at least one of 20 tests passes at alpha = 0.05 when
there is no real effect, assuming the 20 tests are independent.
Exact value, plus a seeded simulation of p-values (uniform under the null)."""
import random
ALPHA, K = 0.05, 20
exact = 1 - (1 - ALPHA) ** K
print(f"0.95^20          = {(1 - ALPHA) ** K:.6f}")
print(f"1 - 0.95^20      = {exact:.6f}  (≈ {exact:.2f})")
SEED, N = 20261206, 100_000
rng = random.Random(SEED)
hits = sum(any(rng.random() < ALPHA for _ in range(K)) for _ in range(N))
print(f"simulation       = {hits / N:.4f}  ({hits:,} of {N:,} runs, seed {SEED})")
