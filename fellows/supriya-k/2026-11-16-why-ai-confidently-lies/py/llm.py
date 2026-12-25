# Ask llama3.2, running locally in
# ollama. Default: temperature 0 +
# fixed seed, so every run gives the
# same answer.
import json
from urllib.request import urlopen

URL = ("http://localhost:11434"
       "/api/generate")


def ask(prompt, temp=0, seed=6):
    body = json.dumps({
        "model": "llama3.2",
        "prompt": prompt,
        "stream": False,
        "options": {
            "temperature": temp,
            "seed": seed},
    }).encode()
    r = urlopen(URL, body)
    return json.load(r)["response"].strip()
