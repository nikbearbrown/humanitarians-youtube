# The step-by-step answer for
# strawberry, and the chunks the model
# wrote it in.
from count38 import steps
from llm import ask
from tokens import chunks

if __name__ == "__main__":
    a = ask(steps("strawberry", "r"))
    print(a)
    print("---- chunks of that answer ----")
    print(chunks(a))
