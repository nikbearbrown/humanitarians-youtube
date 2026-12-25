# Count which word follows which.
# Text: Penn Treebank sample (WSJ)
from collections import Counter
from collections import defaultdict
from nltk.corpus import treebank

words = [w.lower() for w in
         treebank.words()
         if w[0] != "*"
         and w != "0"]
nxt = defaultdict(Counter)
for a, b in zip(words, words[1:]):
    nxt[a][b] += 1


def predict(w):
    return nxt[w].most_common(1)[0]


if __name__ == "__main__":
    print("words", len(words))
    w, n = predict("new")
    total = sum(nxt["new"].values())
    print("new ->", w, n, "of", total)
    for w, n in nxt["new"].most_common(4):
        print("  new", w, n)
    cut = int(len(words) * 0.9)
    seen = set(zip(words[:cut],
                   words[1:cut]))
    test = list(zip(words[cut:],
                    words[cut+1:]))
    miss = sum(p not in seen
               for p in test)
    pct = 100 * miss / len(test)
    print("unseen pairs %.1f%%" % pct)
    for a in ["stock", "shares"]:
        print(a, "fell", nxt[a]["fell"])
