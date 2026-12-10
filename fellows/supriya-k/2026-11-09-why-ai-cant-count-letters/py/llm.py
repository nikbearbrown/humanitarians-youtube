# Ask llama3.2, running locally in
# ollama. Temperature 0 + fixed seed,
# so every run gives the same answer.
import json
from urllib.request import urlopen

URL = ("http://localhost:11434"
       "/api/generate")


def ask(prompt):
    body = json.dumps({
        "model": "llama3.2",
        "prompt": prompt,
        "stream": False,
        "options": {
            "temperature": 0,
            "seed": 6},
    }).encode()
    r = urlopen(URL, body)
    return json.load(r)["response"].strip()
