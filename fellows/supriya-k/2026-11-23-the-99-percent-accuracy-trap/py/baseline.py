# A "model" that never says fraud:
# it ignores every input and gives
# the most common answer, legit.
from sklearn.dummy import (
    DummyClassifier)
from data import split
from score import score, show

Xtr, Xte, ytr, yte = split()
dumb = DummyClassifier(
    strategy="most_frequent")
dumb.fit(Xtr, ytr)
pred = dumb.predict(Xte)
s = score(yte, pred)

if __name__ == "__main__":
    show("always 'legitimate'", s)
