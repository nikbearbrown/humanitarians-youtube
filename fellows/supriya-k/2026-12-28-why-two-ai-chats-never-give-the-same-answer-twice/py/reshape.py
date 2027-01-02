"""Reshape the real first-word odds of the
hot-dog answer at several temperatures:
p ** (1/T), renormalised (S2 / S3)."""
import math
from llm import ask

Q = ("Is a hot dog a sandwich? Answer yes "
     "or no, then give one reason.")
first = ask(Q, {"temperature": 0, "num_predict": 1},
            top=20)["logprobs"][0]["top_logprobs"]
for T in [0.2, 0.5, 0.8, 1.0, 1.5, 2.0]:
  w = {c["token"]: math.exp(c["logprob"] / T) for c in first}
  z = sum(w.values())
  top = sorted(w.items(), key=lambda kv: -kv[1])[:3]
  print(f"T={T}: " + "  ".join(f"{t!r} {100*v/z:.1f}%" for t, v in top))
print("raw:  " + "  ".join(f"{c['token']!r} {100*math.exp(c['logprob']):.1f}%" for c in first[:3]))
