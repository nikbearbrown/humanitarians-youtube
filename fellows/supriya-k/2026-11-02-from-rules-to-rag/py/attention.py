# Real attention weights from a real
# Transformer: BERT base, uncased
# (Devlin et al. 2018), 12 layers x
# 12 heads, run locally on CPU.
import os
os.environ["USE_TF"] = "0"  # TF hangs
import torch
from transformers import (
    AutoModel, AutoTokenizer)

NAME = "bert-base-uncased"
S = ("The animal didn't cross the "
     "street because it was too "
     "tired.")
# Disclosure run (FACTCHECK.md):
WIDE = S.replace("tired", "wide")


def rows(s=S, word="it"):
    tok = AutoTokenizer.from_pretrained(
        NAME, local_files_only=True)
    m = AutoModel.from_pretrained(
        NAME, local_files_only=True,
        attn_implementation="eager")
    enc = tok(s, return_tensors="pt")
    ids = enc["input_ids"][0]
    toks = tok.convert_ids_to_tokens(ids)
    with torch.no_grad():
        att = m(**enc, output_attentions=True
                ).attentions
    i = toks.index(word)
    # each layer: average of 12 heads
    per = [a[0].mean(0)[i] for a in att]
    return toks, per


if __name__ == "__main__":
    toks, per = rows()
    allavg = torch.stack(per).mean(0)
    for name, r in [("layer 10", per[9]),
                    ("all 12", allavg)]:
        print(name)
        for t, x in zip(toks, r):
            print("  %-8s %.3f" % (t, x))
    toks, per = rows(WIDE)
    print("disclosure: 'too wide', all 12")
    r = torch.stack(per).mean(0)
    for t, x in zip(toks, r):
        print("  %-8s %.3f" % (t, x))
