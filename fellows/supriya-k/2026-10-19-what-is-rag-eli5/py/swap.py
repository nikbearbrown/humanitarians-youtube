from rag import PAGES, ask
from rag_v2 import q, score

PAGES[2] = ("Our hamster likes to "
            "eat peas.")
for p in PAGES:
    print(score(p), p)
best = max(PAGES, key=score)
print("->", ask(q, [best]))
