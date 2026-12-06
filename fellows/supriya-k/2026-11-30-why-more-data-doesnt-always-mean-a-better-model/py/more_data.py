# All ten measurements. Give each
# model 30, 100, then 300 patients
# and test on everyone held back.
import numpy as np
from data import split, ALL
from models import models, score

SIZES = (30, 100, 300)


def medians(n, runs=50):
    # 50 different random splits,
    # so no lucky split decides it
    ms = models()
    res = {k: [] for k in ms}
    for s in range(runs):
        part = split(ALL, n, s)
        for k, m in ms.items():
            r = score(m, *part)
            res[k].append(r)
    out = {}
    for k, v in res.items():
        out[k] = np.median(v, 0)
    return out


if __name__ == "__main__":
    for n in SIZES:
        Xtr, Xte, ytr, yte = split(ALL, n)
        for name, m in models().items():
            tr, te = score(m, Xtr, Xte,
                           ytr, yte)
            print(f"{n} patients | {name}"
                  f": train {tr:.1f} | "
                  f"new {te:.1f}")
    for n in SIZES:
        for name, (tr, te) in medians(
                n).items():
            print(f"median of 50 | {n} | "
                  f"{name}: train {tr:.1f}"
                  f" | new {te:.1f}")
