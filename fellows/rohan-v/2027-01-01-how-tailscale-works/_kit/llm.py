"""A small open model run locally for the week-18 films (llama.cpp server, Qwen2.5-1.5B-Instruct, 4-bit).

Every answer is saved in evidence/*.jsonl, so the numbers can be recomputed without the model:
  LLM_DIR=<folder with bin/ and model/q.gguf> python <program>.py     # asks the model for anything not saved yet
  python <program>.py                                                 # recomputes from the saved answers
"""
import atexit
import hashlib
import json
import os
import subprocess
import threading
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

PORT = 8391
TOOLS_HEAD = ("\n\n# Tools\n\nYou may call one or more functions to assist with the user query.\n\nYou are provided with "
              "function signatures within <tools></tools> XML tags:\n<tools>")
TOOLS_TAIL = ("\n</tools>\n\nFor each function call, return a json object with function name and arguments within "
              "<tool_call></tool_call> XML tags:\n<tool_call>\n{\"name\": <function-name>, \"arguments\": "
              "<args-json-object>}\n</tool_call>")


def tool(name, desc, **props):
    return {"type": "function", "function": {"name": name, "description": desc, "parameters": {
        "type": "object", "properties": {k: {"type": "string", "description": v} for k, v in props.items()},
        "required": list(props)}}}


def system(text, tools):
    return f"<|im_start|>system\n{text}{TOOLS_HEAD}" + "".join("\n" + json.dumps(t) for t in tools) + TOOLS_TAIL + "<|im_end|>\n"


def user(text):
    return f"<|im_start|>user\n{text}<|im_end|>\n"


def assistant(text):
    return f"<|im_start|>assistant\n{text}<|im_end|>\n"


def result(text):
    return f"<|im_start|>user\n<tool_response>\n{text}\n</tool_response><|im_end|>\n"


def call(name, **args):
    return f"<tool_call>\n{json.dumps({'name': name, 'arguments': args})}\n</tool_call>"


def calls(text):
    """The tool calls in one answer: [(name, args)]; a block that isn't valid JSON is returned as (None, raw)."""
    out = []
    for part in text.split("<tool_call>")[1:]:
        raw = part.split("</tool_call>")[0].strip()
        try:
            j = json.loads(raw)
            out.append((j.get("name"), j.get("arguments") if isinstance(j.get("arguments"), dict) else {}))
        except (json.JSONDecodeError, AttributeError):
            out.append((None, raw))
    return out


def _post(path, body):
    r = urllib.request.Request(f"http://127.0.0.1:{PORT}{path}", json.dumps(body).encode(), {"Content-Type": "application/json"})
    return json.loads(urllib.request.urlopen(r, timeout=600).read())


class Model:
    def __init__(self, store, parallel=6, ctx=2560):
        self.store, self.parallel, self.ctx, self.proc = Path(store), parallel, ctx, None
        self.saved, self.lock = {}, threading.Lock()
        if self.store.exists():
            for line in self.store.read_text(encoding="utf-8").splitlines():
                j = json.loads(line)
                self.saved[j["key"]] = j["text"]

    def _start(self):
        with self.lock:          # one server, however many threads ask first
            if not self.proc:
                self._launch()

    def _launch(self):
        d = os.environ.get("LLM_DIR")
        if not d:
            raise SystemExit("an answer is not saved and LLM_DIR is not set")
        exe = next(Path(d, "bin").rglob("llama-server.exe"))
        self.proc = subprocess.Popen([str(exe), "-m", str(Path(d, "model", "q.gguf")), "--host", "127.0.0.1", "--port", str(PORT),
                                      "-ngl", "99", "-np", str(self.parallel), "-c", str(self.ctx * self.parallel)],
                                     stdout=open(Path(d, "server.log"), "w"), stderr=subprocess.STDOUT,
                                     creationflags=0x08000000)     # no window
        atexit.register(self.proc.kill)
        for _ in range(240):
            try:
                urllib.request.urlopen(f"http://127.0.0.1:{PORT}/health", timeout=2)
                return
            except OSError:
                time.sleep(0.5)
        raise SystemExit("the model server did not start")

    @staticmethod
    def key(prompt, seed, temp, n):
        return hashlib.sha256(f"{seed}|{temp}|{n}|{prompt}".encode()).hexdigest()[:20]

    def ask(self, prompt, seed, temp=0.7, n=160, schema=None):
        k = self.key(prompt + (json.dumps(schema) if schema else ""), seed, temp, n)
        if k not in self.saved:
            self._start()
            r = _post("/completion", {"prompt": prompt + "<|im_start|>assistant\n", "seed": seed, "temperature": temp,
                                      "top_p": 0.95, "n_predict": n, "stop": ["<|im_end|>"], "cache_prompt": True, **({"json_schema": schema} if schema else {})})
            self.saved[k] = r["content"].strip()
            with self.lock, open(self.store, "a", encoding="utf-8") as f:
                f.write(json.dumps({"key": k, "text": self.saved[k]}, ensure_ascii=False) + "\n")
        return self.saved[k]

    def many(self, fn, items):
        with ThreadPoolExecutor(self.parallel) as ex:
            return list(ex.map(fn, items))

    def tokens(self, text, name):
        """Token pieces of a text from the model's own tokenizer (saved too)."""
        k = "tok-" + hashlib.sha256(text.encode()).hexdigest()[:16]
        if k not in self.saved:
            self._start()
            t = _post("/tokenize", {"content": text, "with_pieces": True, "parse_special": True})["tokens"]
            self.saved[k] = json.dumps([x["piece"] if isinstance(x["piece"], str) else "?" for x in t], ensure_ascii=False)
            with open(self.store, "a", encoding="utf-8") as f:
                f.write(json.dumps({"key": k, "text": self.saved[k], "what": name}, ensure_ascii=False) + "\n")
        return json.loads(self.saved[k])
