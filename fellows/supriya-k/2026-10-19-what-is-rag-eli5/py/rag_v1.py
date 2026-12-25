from rag import PAGES, words, ask

q = "What does the hamster eat?"


def score(page):
    qw = words(q)
    pw = words(page)
    return sum(w in qw for w in pw)


if __name__ == "__main__":
    for p in PAGES:
        print(score(p), p)
    best = max(PAGES, key=score)
    print("->", ask(q, [best]))
