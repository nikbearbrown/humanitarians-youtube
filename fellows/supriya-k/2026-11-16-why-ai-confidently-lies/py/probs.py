# Score ollama's exact answer, chunk
# by chunk, with the same model file:
# how likely was each chunk, and what
# else was in the running?
import math, re, numpy as np
from llama_cpp import Llama
from ask import QS
from llm import ask

BLOB = ("/Users/supriyakushwaha/"
        ".ollama/models/blobs/sha256-"
        "dde5aa3fc5ffc17176b5e8bdc82f"
        "587b24b2678c6c66101bf7da77af"
        "9f7ccdff")
# ollama's chat template for llama3.2
HEAD = ("<|start_header_id|>system"
        "<|end_header_id|>\n\nCutting "
        "Knowledge Date: December 2023"
        "\n\n<|eot_id|><|start_header_id|>"
        "user<|end_header_id|>\n\n")
TAIL = ("<|eot_id|><|start_header_id|>"
        "assistant<|end_header_id|>\n\n")

llm = Llama(model_path=BLOB, n_ctx=512,
            logits_all=True, verbose=False)
BOS = llm.token_bos()


def tk(s):
    return llm.tokenize(
        s.encode(), add_bos=False,
        special=True)


def score(q, a):
    p = tk(HEAD + q + TAIL)
    t = tk(a)
    llm.reset()
    llm.eval([BOS] + p + t)
    n = len(p)  # last prompt slot
    for i, tok in enumerate(t):
        z = llm.scores[n + i]
        # odds for every chunk
        pr = np.exp(z - z.max())
        pr /= pr.sum()
        top = np.argsort(-pr)[:3]
        yield (piece(tok), pr[tok],
               [(piece(j), pr[j])
                for j in top])


def piece(t):
    return llm.detokenize([t]).decode(
        "utf-8", "replace")


if __name__ == "__main__":
    for q in QS:
        a = ask(q)
        print("Q:", q)
        print("A:", repr(a))
        whole = 1.0
        idm = re.search(
            r"(10\.\S+|\d{4}\.\d{5})", a)
        pos = 0
        for s, pr, top in score(q, a):
            start = pos
            pos += len(s)
            inid = (idm and start < idm.end()
                    and pos > idm.start())
            whole *= pr if inid else 1
            alts = "  ".join(
                f"{x!r} {y:.0%}"
                for x, y in top)
            mark = "ID" if inid else "  "
            print(f" {mark} {s!r:>14} "
                  f"{pr:6.1%} | {alts}")
        print(f" whole ID, chunks"
              f" multiplied: {whole:.1%}\n")
