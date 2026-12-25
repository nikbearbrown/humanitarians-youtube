# A real model: logistic regression.
# It gives each transaction a fraud
# probability; a cutoff turns that
# into yes/no. Move the cutoff,
# watch the trade-off.
import warnings
from sklearn.linear_model import (
    LogisticRegression)
from sklearn.pipeline import (
    make_pipeline)
from sklearn.preprocessing import (
    StandardScaler)
from data import split
from score import score, show

warnings.filterwarnings("ignore")
Xtr, Xte, ytr, yte = split()
lr = make_pipeline(
    StandardScaler(),
    LogisticRegression(
        max_iter=1000))
lr.fit(Xtr, ytr)
# fraud probability, each one
p = lr.predict_proba(Xte)[:, 1]

if __name__ == "__main__":
    for cut in (.9, .5, .1, .01):
        flag = (p >= cut) * 1
        s = score(yte, flag)
        show(f"cutoff {cut}", s)
