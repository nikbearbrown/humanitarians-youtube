"""One request to the local llama3.2, through Ollama's chat API."""
import json, urllib.request

URL = "http://localhost:11434/api/chat"
SETTINGS = {"temperature": 0, "seed": 42}

def post(body):
  data = json.dumps(body).encode()
  req = urllib.request.Request(URL, data, {"Content-Type": "application/json"})
  return json.load(urllib.request.urlopen(req))

def ask(msgs, tools=None):
  body = {"model": "llama3.2",
          "messages": msgs,
          "stream": False,
          "options": SETTINGS}
  if tools:
    body["tools"] = tools
  return post(body)["message"]
