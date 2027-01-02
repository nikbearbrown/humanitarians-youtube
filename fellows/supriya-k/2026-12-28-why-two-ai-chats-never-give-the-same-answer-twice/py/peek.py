"""Show the model's top 3 choices,
with their odds, at every word."""
import sys, math
from llm import ask

question = sys.argv[1]
reply = ask(question,
            {"temperature": 0}, top=3)

for step in reply["logprobs"]:
  row = []
  for c in step["top_logprobs"]:
    word = c["token"]
    odds = 100*math.exp(c["logprob"])
    row.append(f"{word!r} {odds:.1f}%")
  print("  ".join(row))
