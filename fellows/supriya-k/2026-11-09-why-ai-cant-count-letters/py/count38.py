# One letter, three ways to ask, on
# 38 common words, repeat letters.
from collections import Counter
import re
from llm import ask

N = " Answer with just the number."


def plain(w, l):
    return ('How many times does '
            f'the letter "{l}" '
            'appear in the word '
            f'"{w}"?' + N)


def spaced(w, l):
    s = " ".join(w)  # s t r a w ...
    return ('How many times does '
            f'the letter "{l}" '
            f'appear in "{s}"?' + N)


def steps(w, l):
    return (f'Count the letter "{l}" '
            f'in "{w}". Go through '
            'the word one letter at a '
            'time, keeping a running '
            'count. End with: Total: '
            '<number>')


WORDS = """strawberry raspberry cranberry
blueberry banana mississippi bookkeeper
committee tomorrow occurrence necessary
assessment parallel hello apple coffee
balloon letter summer address success
pepper cheese grammar referee banner
bubble giraffe butterfly broccoli
spaghetti tennessee massachusetts
embarrass millennium possession
accommodate questionnaire""".split()


def first_number(a):  # plain, spaced
    g = re.findall(r"\d+", a)
    return int(g[0]) if g else None


def last_number(a):  # steps: last line
    g = (re.findall(r"\d+", a.splitlines()[-1])
         or re.findall(r"\d+", a))
    return int(g[-1]) if g else None


if __name__ == "__main__":
    right = Counter()
    said2 = 0
    three_up = three_up_right = 0
    for w in WORDS:
        # the word's most repeated letter
        l, n = Counter(w).most_common(1)[0]
        a = first_number(ask(plain(w, l)))
        b = first_number(ask(spaced(w, l)))
        c = last_number(ask(steps(w, l)))
        right["plain"] += a == n
        right["spaced"] += b == n
        right["steps"] += c == n
        said2 += a == 2
        if n >= 3:
            three_up += 1
            three_up_right += a == n
        print(f"{w:14} {l} true={n} "
              f"plain={a} spaced={b} steps={c}")
    print("words:", len(WORDS))
    for k in ("plain", "spaced", "steps"):
        print(f"{k} correct: {right[k]}/{len(WORDS)}")
    print(f"plain answered 2: {said2}/{len(WORDS)}")
    print(f"plain, letter 3+ times: "
          f"{three_up_right}/{three_up}")
