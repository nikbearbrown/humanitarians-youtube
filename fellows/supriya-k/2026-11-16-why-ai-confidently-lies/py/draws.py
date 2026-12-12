# Ask each question 10 times with
# randomness on (temperature 0.8,
# ollama's default), seeds 1..10.
# Score only the kind of ID asked.
import re
from llm import ask
from ask import QS
from check import doi, arxiv

ARXIV = r"\b\d{4}\.\d{4,5}\b"
DOI = r"10\.\d{4,}/[^\s,)]*[^\s.,)]"
KINDS = ["arxiv", "doi"]
TITLE = "Attention Is All You Need"


def ids(kind, a):
    if kind == "doi":
        return re.findall(DOI, a)
    a = re.sub(DOI, "", a)
    return re.findall(ARXIV, a)


def draw(kind, q, seed):
    a = ask(q, temp=0.8, seed=seed)
    got = ids(kind, a)
    if not got:
        return None, "no ID", a
    i = got[0]
    if kind == "doi":
        ok = doi(i)  # in registry?
        note = ("exists" if ok
                else "NO SUCH DOI")
    else:
        note = arxiv(i)  # title
    return i, note, a


if __name__ == "__main__":
    for kind, q in zip(KINDS, QS):
        print("Q:", q)
        real, gave = 0, 0
        for s in range(1, 11):
            i, note, a = draw(kind, q, s)
            gave += i is not None
            real += note in ("exists", TITLE)
            print(f" seed {s:2}: {i}  [{note}]")
            print("    ", a.replace("\n", " "))
        print(f" gave a {kind}: {gave}/10;"
              f" real and right: {real}\n")
