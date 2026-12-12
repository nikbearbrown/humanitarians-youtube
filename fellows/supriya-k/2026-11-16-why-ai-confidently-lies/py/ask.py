# Two questions, same shape, about
# the same famous 2017 paper.
from llm import ask

PAPER = "'Attention Is All You Need'"
QS = [
    "What is the arXiv ID of the "
    f"paper {PAPER}?",
    "What is the DOI of the "
    f"paper {PAPER}?",
]

if __name__ == "__main__":
    for q in QS:
        print("Q:", q)
        print("A:", ask(q))
        print()
