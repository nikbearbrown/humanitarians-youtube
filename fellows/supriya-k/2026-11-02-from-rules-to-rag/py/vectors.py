# Real pretrained word vectors:
# GloVe (Pennington et al. 2014),
# 50 numbers per word, trained on
# 2B tweets. Stanford NLP, via
# gensim-data (glove-twitter-50).
import gzip
from pathlib import Path
import numpy as np

SRC = (Path.home() / "gensim-data"
       / "glove-twitter-50"
       / "glove-twitter-50.gz")
PAIRS = [("stock", "shares"),
         ("stock", "banana"),
         ("cat", "dog"),
         ("cat", "car")]
WANT = {w for p in PAIRS for w in p}


def load():
    vec = {}
    with gzip.open(SRC, "rt") as f:
        next(f)  # header line
        for line in f:
            w, *xs = line.split(" ")
            if w in WANT:
                vec[w] = np.array(
                    xs, dtype=float)
    return vec


def cos(a, b):
    return a @ b / (
        np.linalg.norm(a)
        * np.linalg.norm(b))


if __name__ == "__main__":
    v = load()
    for a, b in PAIRS:
        print(a, b,
              "%.3f" % cos(v[a], v[b]))
    print("stock", v["stock"][:5])
