# Disclosure only (FACTCHECK.md):
# every page wording tried, with
# and without the RULE.
import json
from urllib.request import urlopen
from rag import Q, RULE, SHORT

PAGES = {
    "A": "Claudia Sheinbaum is the "
         "President of Mexico. She "
         "took office on October 1, "
         "2024.",
    "B": "On October 1, 2024, Claudia "
         "Sheinbaum became President "
         "of Mexico.",
    "C": "Claudia Sheinbaum is the "
         "President of Mexico.",
    "D": "Andrés Manuel López Obrador "
         "is the President of Mexico.",
    "E": "Claudia Sheinbaum became "
         "President of Mexico on "
         "October 1, 2024, taking "
         "over from Andrés Manuel "
         "López Obrador.",
    "F": "Claudia Sheinbaum took "
         "office as President of "
         "Mexico on October 1, 2024.",
}


def raw(prompt):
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


for k, page in PAGES.items():
    for rule in (True, False):
        head = [RULE] if rule else []
        prompt = "\n".join(head + [
            "Notes:", page,
            "Question: " + Q])
        tag = "rule" if rule else "none"
        print(k, tag, "->", raw(prompt))
