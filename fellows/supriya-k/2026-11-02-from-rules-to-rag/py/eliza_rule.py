# One ELIZA-style rule, rebuilt
# from Weizenbaum (1966):
# (0 YOU 0 ME) ->
# (WHAT MAKES YOU THINK I 3 YOU)


def eliza(s):
    w = s.upper().strip(".?!")
    w = w.split()
    try:
        i = w.index("YOU")
        j = w.index("ME", i)
    except ValueError:
        return "(no rule matches)"
    part = " ".join(w[i+1:j])
    return ("WHAT MAKES YOU THINK"
            f" I {part} YOU")


TESTS = [
    "It seems that you hate me.",
    "You are not like me.",
    "I feel hated by you.",
]

if __name__ == "__main__":
    for s in TESTS:
        print(s, "->", eliza(s))
