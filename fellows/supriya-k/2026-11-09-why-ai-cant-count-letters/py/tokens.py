# The chunks llama3.2 really reads,
# from the tokenizer inside its own
# model file (as ollama stores it).
import os
os.environ["USE_TF"] = "0"
from transformers import (
    AutoTokenizer)

BLOBS = os.path.expanduser(
    "~/.ollama/models/blobs")
FILE = ("sha256-dde5aa3fc5ffc171"
        "76b5e8bdc82f587b24b2678c"
        "6c66101bf7da77af9f7ccdff")
tok = (AutoTokenizer
       .from_pretrained(
           BLOBS, gguf_file=FILE))
name = tok.convert_ids_to_tokens


def chunks(text):
    kw = {"add_special_tokens": False}
    ids = tok.encode(text, **kw)
    out = []
    for i in ids:
        s = name(i)
        s = s.replace("Ġ", " ")  # space
        s = s.replace("Ċ", "\n")
        out.append((s, i))
    return out


if __name__ == "__main__":
    import json
    from urllib.request import urlopen
    from llm import URL
    from strawberry import Q, BARE, N
    print("vocabulary size:", len(tok))
    for t in ['"strawberry"',
              "a strawberry",
              "a STRAWBERRY",
              "s t r a w b e r r y"]:
        print(repr(t), chunks(t))
    for t in [Q + N, BARE + N]:
        print("in the question:", [
            c for c in chunks(t)
            if c[0].strip().lower() in
            ("str", "aw", "berry",
             "strawberry")])
    # Cross-check: ollama's own count of
    # the tokens in a raw prompt (it adds
    # one start marker, as tok does).
    for t in ["strawberry", Q]:
        body = json.dumps({
            "model": "llama3.2", "prompt": t,
            "raw": True, "stream": False,
            "options": {"num_predict": 1}}).encode()
        n = json.load(urlopen(URL, body))[
            "prompt_eval_count"]
        print("count check", repr(t),
              "ollama:", n, "tokenizer:",
              len(tok.encode(t)))
