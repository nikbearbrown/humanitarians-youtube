# Why RAG? Real model, real news.
# Answers: llama3.2, run locally.
import json
from urllib.request import urlopen

Q = ("Who is the President "
     "of Mexico?")
SHORT = "\nOne short sentence."
PAGE_2018 = (
    "On December 1, 2018, "
    "Andrés Manuel López "
    "Obrador became President "
    "of Mexico.")
PAGE_2024 = (
    "On October 1, 2024, "
    "Claudia Sheinbaum became "
    "President of Mexico.")
RULE = ("Use only these notes. If "
        "they don't say, answer: "
        "I don't know.")


def ask(q, pages=None):
    if pages is None:  # memory
        prompt = q
    else:
        notes = "\n".join(pages)
        prompt = "\n".join([
            RULE, "Notes:", notes,
            "Question: " + q])
    body = json.dumps({
        "model": "llama3.2",
        "prompt": prompt + SHORT,
        "stream": False,
        "options": {
            "temperature": 0,
            "seed": 6},
    }).encode()
    url = ("http://localhost:11434"
           "/api/generate")
    r = urlopen(url, body)
    return json.load(r)["response"]
