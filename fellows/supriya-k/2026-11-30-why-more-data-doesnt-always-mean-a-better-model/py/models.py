# Three models, from rigid to fully
# flexible. score() gives each one's
# average miss (mean absolute error)
# on its own training patients, then
# on patients it never saw.
from sklearn.linear_model import (
    LinearRegression)
from sklearn.tree import (
    DecisionTreeRegressor)
from sklearn.metrics import (
    mean_absolute_error as miss)


def models():
    return {
        "straight line":
            LinearRegression(),
        "tree, 3 levels":
            DecisionTreeRegressor(
                max_depth=3,
                random_state=0),
        "tree, no limit":
            DecisionTreeRegressor(
                random_state=0)}


def score(m, Xtr, Xte, ytr, yte):
    p = m.fit(Xtr, ytr).predict
    return (miss(ytr, p(Xtr)),
            miss(yte, p(Xte)))
