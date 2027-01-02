"""One request to the local llama3.2."""
import json, urllib.request

URL = "http://localhost:11434/api/chat"

def ask(question, settings, top=0):
  body = {
    "model": "llama3.2",
    "messages": [{"role": "user",
                  "content": question}],
    "stream": False,
    "options": settings,
  }
  if top:  # also return the odds
    body["logprobs"] = True
    body["top_logprobs"] = top
  req = urllib.request.Request(
    URL, json.dumps(body).encode(),
    {"Content-Type": "application/json"})
  return json.load(
    urllib.request.urlopen(req))
