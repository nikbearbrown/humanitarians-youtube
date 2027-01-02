"""Ask the hot-dog question 300 times
per setting; tally only the first word."""
import collections
from llm import ask

Q = ("Is a hot dog a sandwich? Answer yes "
     "or no, then give one reason.")

for label, settings in [
    ("temperature 0", {"temperature": 0}),
    ("default", {})]:
  settings["num_predict"] = 2  # 1st word
  tally = collections.Counter()
  for _ in range(300):
    text = ask(Q, settings)["message"]["content"]
    tally[text.split()[0].strip(".,")] += 1
  print(f"{label:>13}: {dict(tally)}")
