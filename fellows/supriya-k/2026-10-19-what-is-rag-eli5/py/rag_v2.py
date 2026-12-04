from rag import PAGES, words, ask

q = "What does the hamster eat?"
LITTLE = {"the", "a", "is", "of",
          "what", "does", "at",
          "on", "and", "to"}


def score(page):
    qw = set(words(q)) - LITTLE
    pw = words(page)
    return sum(w in qw for w in pw)


if __name__ == "__main__":
    for p in PAGES:
        print(score(p), p)
    best = max(PAGES, key=score)
    print("->", ask(q, [best]))
