# Toy RAG. The pages are made up.
# Answers: llama3.2, run locally.
import json
from urllib.request import urlopen

PAGES = [
    "Our class hamster is named "
    "Pickles.",
    "The bus leaves the school at "
    "the end of the day.",
    "Our hamster likes to eat "
    "broccoli and popcorn.",
    "The library is open on "
    "Tuesdays.",
]
RULE = ("Use only these notes. If "
        "they don't say, answer: "
        "I don't know.")
SHORT = "\nOne short sentence."


def words(text):
    text = text.lower()
    for ch in ".,?!":
        text = text.replace(ch, "")
    return text.split()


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
