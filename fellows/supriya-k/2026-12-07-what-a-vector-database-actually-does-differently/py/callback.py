# The question from the RAG reel,
# where counting shared words
# picked the bus page.
from vector_search import search

Q = "What does the hamster eat?"
qv, rows = search(Q)
print("Q:", Q)
for i, text, c in rows[:3]:
    print(f"{c:.3f} [{i}] {text}")
