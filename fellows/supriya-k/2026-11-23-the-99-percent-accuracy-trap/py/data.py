# The real dataset: 284,807 card
# transactions, 492 of them fraud
# (ULB / Worldline, via OpenML 1597).
# Same 70/30 split every run.
import hashlib
from pathlib import Path
from urllib.request import urlretrieve

import pandas as pd
from scipy.io import arff
from sklearn.model_selection import (
    train_test_split)

ARFF = Path(__file__).parent / (
    "creditcard.arff")
MD5 = "178bcf9bb1f31a3dfe12d0e577884add"
URL = ("https://api.openml.org/data/v1/"
       "download/1673544/creditcard.arff")


def load():
    if not ARFF.exists():  # 150 MB
        urlretrieve(URL, ARFF)
    raw = ARFF.read_bytes()
    assert hashlib.md5(raw).hexdigest() \
        == MD5, "not the OpenML file"
    rows, _ = arff.loadarff(ARFF)
    df = pd.DataFrame(rows)
    y = (df.pop("Class") == b"1")
    return df, y.astype(int).values


def split():
    X, y = load()
    return train_test_split(
        X, y, test_size=0.3,
        stratify=y, random_state=6)


if __name__ == "__main__":
    X, y = load()
    print("transactions:", len(y))
    print("fraud:", y.sum())
    print(f"fraud share: {y.mean():.3%}")
    Xtr, Xte, ytr, yte = split()
    print("test transactions:", len(yte))
    print("test fraud:", yte.sum())
