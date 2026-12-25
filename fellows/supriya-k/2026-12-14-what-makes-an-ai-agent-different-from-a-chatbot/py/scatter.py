"""The chatbot's final dollar figure on 10 default-sampling runs (seeds 0-9)."""
import json, re, sys, urllib.request
q = sys.argv[1]
for seed in range(10):
    body = {"model": "llama3.2", "messages": [{"role": "user", "content": q}], "stream": False, "options": {"seed": seed}}
    req = urllib.request.Request("http://localhost:11434/api/chat", json.dumps(body).encode(), {"Content-Type": "application/json"})
    a = json.load(urllib.request.urlopen(req))["message"]["content"]
    nums = re.findall(r"\$?([\d,]+\.\d\d)", a)
    print(f"seed {seed}: ${nums[-1] if nums else '?'}")
