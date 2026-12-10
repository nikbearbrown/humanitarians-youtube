# The failure, asked several ways, plus
# the same count done by a program.
from llm import ask

N = " Answer with just the number."
Q = ('How many times does the letter '
     '"r" appear in the word '
     '"strawberry"?')
# Same question, no quote marks.
BARE = ('How many times does the letter '
        'r appear in the word '
        'strawberry?')
SPELL = ('Spell "strawberry" one '
         'letter at a time.')

if __name__ == "__main__":
    print("Q:", Q + N)
    print("A:", ask(Q + N))
    print("Q:", Q)
    print("A:", ask(Q))
    print("Q:", BARE + N)
    print("A:", ask(BARE + N))
    print("Q:", SPELL)
    print("A:", ask(SPELL))
    print('Python "strawberry".count("r"):',
          "strawberry".count("r"))
