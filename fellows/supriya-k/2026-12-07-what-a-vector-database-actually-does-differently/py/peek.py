# What an embedding actually is:
# a list of 384 numbers.
from pages import PAGES, embed

Q = ("What snacks does the furry "
     "pet enjoy?")
for t in [Q, PAGES[2], PAGES[1]]:
    v = embed(t)
    head = " ".join(
        f"{x:+.3f}" for x in v[:6])
    print(f"{t}\n  {len(v)} numbers:"
          f" {head} ...")

# Closeness: multiply the two lists
# number by number, add it all up.
q, n3 = embed(Q), embed(PAGES[2])
print("question x note 3:",
      f"{sum(q * n3):.3f}")
print("note 3 x itself:",
      f"{sum(n3 * n3):.3f}")
