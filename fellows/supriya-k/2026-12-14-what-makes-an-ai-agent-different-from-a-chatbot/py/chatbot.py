"""The plain chatbot: the same llama3.2, asked once. No tools, no loop."""
import sys
from llm import ask

question = sys.argv[1]
msgs = [{"role": "user",
         "content": question}]
reply = ask(msgs)
print("ANSWER:", reply["content"])
