"""Short for What?  Model: 20 facts, a summary keeps K, the question arrives afterwards.
Every number is a property of this model, not of any real agent. Seeded, stdlib only."""
import json, random
from math import comb

M, K, DOCS, TRIALS = 20, 4, 5, 200_000
PER_DOC = M // DOCS

def closed_blind(k, need):           # all `need` facts are among k kept of M
    return comb(k, need) / comb(M, need) if need <= k else 0.0

def sim_blind(rng, k, need):
    hit = 0
    for _ in range(TRIALS):
        kept = set(rng.sample(range(M), k))
        hit += all(f in kept for f in rng.sample(range(M), need))
    return hit / TRIALS

def skewed(s):                       # some questions far likelier; writer knows the odds
    w = [1 / (i + 1) ** s for i in range(M)]
    t = sum(w)
    return [x / t for x in w]

def sim_skewed(rng, s, k):
    p = skewed(s)
    q = rng.choices(range(M), weights=p, k=TRIALS)
    return sum(x < k for x in q) / TRIALS      # best blind summary keeps the k likeliest

def follow_up(rng, related):
    """Summary tailored to question 1: its fact, its document-mates, then random fill.
    Question 2 is about the same document with probability `related`, else any other one."""
    tailored = blind = 0
    for _ in range(TRIALS):
        d = rng.randrange(DOCS)
        mates = list(range(d * PER_DOC, (d + 1) * PER_DOC))
        rest = [f for f in range(M) if f not in mates]
        kept = set((mates + rng.sample(rest, max(0, K - len(mates))))[:K])
        q2 = rng.choice(mates) if rng.random() < related else rng.choice(rest)
        tailored += q2 in kept
        blind += q2 in set(rng.sample(range(M), K))
    return tailored / TRIALS, blind / TRIALS

def pointers(rng, misfiled):
    """Summary carries one label per document. Main agent opens the labelled one first;
    with probability `misfiled` the fact is in another document and it keeps opening."""
    opened = 0
    for _ in range(TRIALS):
        if rng.random() < misfiled:
            opened += 1 + rng.randrange(1, DOCS)   # labelled one, then others in random order
        else:
            opened += 1
    return opened / TRIALS

out = {"params": dict(M=M, K=K, DOCS=DOCS, TRIALS=TRIALS)}
rng = random.Random(37)
out["E1_blind"] = [dict(k=k, need=n, sim=sim_blind(rng, k, n), closed=closed_blind(k, n))
                   for k in (4, 8, 12, 16, 20) for n in (1, 2, 3)]
out["E2_skewed"] = [dict(s=s, sim=sim_skewed(rng, s, K), closed=sum(skewed(s)[:K])) for s in (0, 0.5, 1, 2)]
out["E3_followup"] = [dict(related=r, **dict(zip(("tailored", "blind"), follow_up(rng, r)))) for r in (0, .1, .2, .5, 1)]
out["E4_pointers"] = [dict(misfiled=m, docs_opened=pointers(rng, m), closed=1 + m * DOCS / 2) for m in (0, .1, .3)]

for key in ("E1_blind", "E2_skewed", "E4_pointers"):
    for r in out[key]:
        a = r.get("sim", r.get("docs_opened"))
        assert abs(a - r["closed"]) < 0.02, (key, r)
assert all(abs(r["blind"] - K / M) < 0.01 for r in out["E3_followup"])
for seed in (1, 2, 3):
    assert abs(sim_blind(random.Random(seed), 4, 2) - closed_blind(4, 2)) < 0.003
json.dump(out, open("results.json", "w"), indent=1)
for k, v in out.items():
    print(k); [print("  ", {a: round(b, 4) if isinstance(b, float) else b for a, b in r.items()}) for r in (v if isinstance(v, list) else [v])]
print("ALL CHECKS PASS")
