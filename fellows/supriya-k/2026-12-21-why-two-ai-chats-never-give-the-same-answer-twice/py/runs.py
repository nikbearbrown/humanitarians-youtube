"""Ask one question ten times."""
import sys
from llm import ask

SETTINGS = {}  # Ollama's defaults

question = sys.argv[1]
answers = []
for run in range(1, 11):
  reply = ask(question, SETTINGS)
  text = reply["message"]["content"]
  text = " ".join(text.split())
  answers.append(text)
  print(f"run {run:2}: {text}")

n = len(set(answers))
print(f"distinct answers: {n} of 10")
